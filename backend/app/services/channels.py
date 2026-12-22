"""Autonomous channels: topic planning, scheduled production and publishing."""
import json
import logging
from datetime import datetime, timedelta
from zoneinfo import ZoneInfo

from sqlalchemy import func, or_, select
from sqlalchemy.orm import Session

from .. import queue
from ..db import session_scope
from ..models import Asset, Channel, ChannelTopic, Export, Job, Publication, PublishConnection, Workspace, now
from ..pipeline import prompts
from ..pipeline.context import event
from ..pipeline.schemas import ProjectSettings, TopicIdeas
from ..providers.base import ProviderError
from ..providers.registry import Toolbox
from ..publish import youtube
from ..security import decrypt, encrypt
from ..storage import storage
from . import credits, projects

log = logging.getLogger("reelforge.channels")


def next_slot(ch: Channel, after: datetime) -> datetime | None:
    """The first scheduled publish time strictly after `after`, in the channel's own time zone (DST-safe)."""
    if not ch.weekdays:
        return None
    tz = ZoneInfo(ch.timezone)
    hh, mm = map(int, ch.publish_time.split(":"))
    day = after.astimezone(tz).date()
    for i in range(9):
        d = day + timedelta(days=i)
        slot = datetime(d.year, d.month, d.day, hh, mm, tzinfo=tz)
        if d.weekday() in ch.weekdays and slot > after:
            return slot.astimezone(ZoneInfo("UTC"))
    return None


def reschedule(ch: Channel) -> None:
    ch.next_slot_at = next_slot(ch, now()) if ch.active else None


def tick(db: Session) -> None:
    """Called every few seconds by each worker; row locks make sure each slot is produced once."""
    for ch in db.scalars(select(Channel).where(Channel.active, Channel.next_slot_at.isnot(None),
                                               Channel.next_slot_at <= func.now() + func.make_interval(0, 0, 0, 0, Channel.lead_hours))
                         .with_for_update(skip_locked=True)):
        slot = ch.next_slot_at
        ch.next_slot_at = next_slot(ch, max(slot, now()))
        if slot < now() - timedelta(hours=1):
            continue  # the worker was down past this slot; do not produce a backlog
        queue.enqueue(db, "channel.produce", key=f"{ch.id}:{slot.isoformat()}", payload={"channel_id": ch.id, "slot": slot.isoformat()})
    due = select(Publication).where(Publication.status == "approved", Publication.connection_id.isnot(None),
                                    or_(Publication.scheduled_for.is_(None), Publication.scheduled_for <= now())).with_for_update(skip_locked=True)
    for pub in db.scalars(due):
        pub.status = "publishing"
        queue.enqueue(db, "publish", key=pub.id, project_id=pub.project_id, payload={"publication_id": pub.id}, max_attempts=6)


def plan_topics(channel_id: str, count: int, job_id: str) -> int:
    with session_scope() as db:
        ch = db.get(Channel, channel_id)
        if ch is None:
            return 0
        tools = Toolbox.load(db, ch.workspace_id)
        used = [t for (t,) in db.execute(select(ChannelTopic.title).where(ChannelTopic.channel_id == ch.id))]
        info = {"name": ch.name, "niche": ch.niche, "guidelines": ch.guidelines}
        last = db.scalar(select(func.coalesce(func.max(ChannelTopic.position), 0)).where(ChannelTopic.channel_id == ch.id))
        if credits.month_spend(db, ch.workspace_id) >= db.get(Workspace, ch.workspace_id).monthly_budget_usd:
            raise credits.LimitReached("The workspace's monthly limit is reached")
    ids = tools.order("reasoning")
    if not ids:
        raise ProviderError("Finding topics needs Claude. Connect it, or add topics yourself.")
    r = tools.client(ids[0]).structured(system=prompts.WRITER_SYSTEM, prompt=prompts.topics(info, used, count), schema=TopicIdeas)
    with session_scope() as db:
        credits.record(db, key=f"topics:{job_id}", workspace_id=ch.workspace_id, project_id=None, provider=ids[0], model=r.model, operation="topic ideas",
                       cost=r.cost, own_key=tools.uses_own_key(ids[0]))
        for i, t in enumerate(r.value.topics[:count], 1):
            db.add(ChannelTopic(channel_id=channel_id, title=t.title[:200], angle=t.angle, source="ai", position=last + i))
    return len(r.value.topics)


def _take_topic(db: Session, ch: Channel) -> ChannelTopic | None:
    return db.scalar(select(ChannelTopic).where(ChannelTopic.channel_id == ch.id, ChannelTopic.used_project_id.is_(None))
                     .order_by(ChannelTopic.position, ChannelTopic.created_at).limit(1).with_for_update(skip_locked=True))


def produce(channel_id: str, slot: str | None, job_id: str) -> str | None:
    """Make the next video for a channel."""
    with session_scope() as db:
        ch = db.get(Channel, channel_id)
        if ch is None or (slot and not ch.active):
            return None
        empty = _take_topic(db, ch) is None
    if empty:
        plan_topics(channel_id, 6, job_id)
    with session_scope() as db:
        ch = db.get(Channel, channel_id)
        topic = _take_topic(db, ch)
        if topic is None:
            raise ProviderError(f"Channel “{ch.name}” has no topics left")
        ws = db.get(Workspace, ch.workspace_id)
        cfg = ProjectSettings(**{**ws.defaults, **ch.settings, "source": "script" if topic.script else "idea"})
        p = projects.create(db, ws, title=topic.title, prompt=f"{topic.title}. {topic.angle}".strip(), source_script=topic.script, settings=cfg,
                            channel_id=ch.id, extra={"publish_at": slot} if slot else None)
        topic.used_project_id, ch.last_error = p.id, None
        event(db, p.id, "research", f"Started by channel “{ch.name}”" + (f" for {slot}" if slot else ""))
        try:
            with db.begin_nested():
                projects.start(db, ws, p)
        except (projects.NotReady, credits.LimitReached) as e:
            p.status, p.error = "paused", str(e)
            event(db, p.id, "research", str(e), "error")
        return p.id


def publish(publication_id: str) -> None:
    with session_scope() as db:
        pub = db.get(Publication, publication_id)
        if pub is None or pub.status != "publishing":
            return
        conn = db.get(PublishConnection, pub.connection_id) if pub.connection_id else None
        ex = db.get(Export, pub.export_id) if pub.export_id else None
        if conn is None or ex is None or not ex.video_asset_id:
            raise ProviderError("There is no finished video or connected account for this publication")
        film = storage().local(db.get(Asset, ex.video_asset_id).storage_key)
        bundle = json.loads(decrypt(conn.secret))
    bundle = youtube.fresh(bundle)

    def save(state: dict) -> None:
        with session_scope() as db:
            db.get(Publication, publication_id).upload_state = state

    with session_scope() as db:
        db.get(PublishConnection, conn.id).secret = encrypt(json.dumps(bundle))
    vid = youtube.upload(bundle, film, title=pub.title, description=pub.description, tags=pub.tags, privacy=pub.privacy, state=pub.upload_state, save=save)
    with session_scope() as db:
        row = db.get(Publication, publication_id)
        row.status, row.external_id, row.external_url, row.error, row.upload_state = "published", vid, f"https://youtu.be/{vid}", None, None
        event(db, row.project_id, "export", f"Published to YouTube as {pub.privacy}")


def handle(job: Job) -> None:
    if job.kind == "channel.produce":
        produce(job.payload["channel_id"], job.payload.get("slot"), job.id)
    elif job.kind == "channel.topics":
        plan_topics(job.payload["channel_id"], job.payload.get("count", 8), job.id)
    else:
        publish(job.payload["publication_id"])


def failed(db: Session, job: Job, message: str) -> None:
    if (cid := job.payload.get("channel_id")) and (ch := db.get(Channel, cid)):
        ch.last_error = message
    if job.kind == "publish" and (pub := db.get(Publication, job.payload["publication_id"])):
        pub.status, pub.error = "failed", message
        event(db, pub.project_id, "export", f"Publishing failed: {message}", "error")


