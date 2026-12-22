import json
import re
from datetime import datetime
from typing import Annotated, Literal
from zoneinfo import ZoneInfo, available_timezones

from fastapi import APIRouter, HTTPException
from fastapi.responses import RedirectResponse
from pydantic import BaseModel, Field, field_validator
from sqlalchemy import func, select

from .. import queue
from ..config import get_settings
from ..models import Channel, ChannelTopic, Export, Job, Project, Publication, PublishConnection, now
from ..pipeline import shooting_script
from ..pipeline.director import describe
from ..pipeline.schemas import ProjectSettings
from ..providers.base import ProviderError
from ..providers.registry import Toolbox
from ..publish import youtube
from ..security import encrypt, read_state, sign_state
from ..services import channels as svc
from ..services import credits
from .deps import DB, WS, Me, Proj

router = APIRouter(prefix="/api", tags=["channels"])


class ChannelBody(BaseModel):
    name: str = Field(min_length=1, max_length=120)
    niche: str = Field(min_length=3, max_length=1000)
    guidelines: str = Field("", max_length=4000)
    settings: ProjectSettings = Field(default_factory=ProjectSettings)
    weekdays: list[Annotated[int, Field(ge=0, le=6)]] = Field(default_factory=list, max_length=7)
    publish_time: str = Field("17:00", pattern=r"^([01]\d|2[0-3]):[0-5]\d$")
    timezone: str = "UTC"
    lead_hours: int = Field(24, ge=1, le=168)
    active: bool = False
    require_approval: bool = True
    connection_id: str | None = None
    privacy: Literal["private", "unlisted", "public"] = "private"

    @field_validator("timezone")
    @classmethod
    def _tz(cls, v):
        if v not in available_timezones():
            raise ValueError("Unknown time zone")
        return v

    @field_validator("weekdays")
    @classmethod
    def _days(cls, v):
        return sorted(set(v))


def _json(db, c: Channel) -> dict:
    topics = db.scalar(select(func.count()).select_from(ChannelTopic).where(ChannelTopic.channel_id == c.id, ChannelTopic.used_project_id.is_(None)))
    made = db.scalar(select(func.count()).select_from(Project).where(Project.channel_id == c.id))
    return {"id": c.id, "name": c.name, "niche": c.niche, "guidelines": c.guidelines, "settings": c.settings, "weekdays": c.weekdays, "publish_time": c.publish_time,
            "timezone": c.timezone, "lead_hours": c.lead_hours, "active": c.active, "require_approval": c.require_approval, "connection_id": c.connection_id,
            "privacy": c.privacy, "next_slot_at": c.next_slot_at, "last_error": c.last_error, "topics_left": topics, "videos": made}


def _own(db, ws, channel_id: str) -> Channel:
    c = db.get(Channel, channel_id)
    if c is None or c.workspace_id != ws.id:
        raise HTTPException(404, "Channel not found")
    return c


def _apply(db, ws, c: Channel, body: ChannelBody) -> None:
    if body.connection_id:
        conn = db.get(PublishConnection, body.connection_id)
        if conn is None or conn.workspace_id != ws.id:
            raise HTTPException(404, "Connected account not found")
    if body.active and not body.weekdays:
        raise HTTPException(422, "Pick at least one publishing day")
    for k, v in body.model_dump().items():
        setattr(c, k, v)
    c.last_error = None
    svc.reschedule(c)


@router.get("/channels")
def index(ws: WS, db: DB):
    return {"items": [_json(db, c) for c in db.scalars(select(Channel).where(Channel.workspace_id == ws.id).order_by(Channel.created_at))]}


@router.post("/channels", status_code=201)
def create(body: ChannelBody, ws: WS, db: DB):
    n = db.scalar(select(func.count()).select_from(Channel).where(Channel.workspace_id == ws.id))
    if get_settings().billing_enabled and n >= credits.PLANS[ws.plan].channels:
        raise HTTPException(409, f"The {credits.PLANS[ws.plan].name} plan includes {credits.PLANS[ws.plan].channels} channel(s)")
    c = Channel(workspace_id=ws.id, name=body.name, niche=body.niche)
    _apply(db, ws, c, body)
    db.add(c)
    db.flush()
    return _json(db, c)


@router.get("/channels/{channel_id}")
def show(channel_id: str, ws: WS, db: DB):
    c = _own(db, ws, channel_id)
    topics = db.scalars(select(ChannelTopic).where(ChannelTopic.channel_id == c.id).order_by(ChannelTopic.used_project_id.isnot(None), ChannelTopic.position, ChannelTopic.created_at))
    slots, at = [], now()
    for _ in range(5):
        at = svc.next_slot(c, at)
        if at is None:
            break
        slots.append(at)
    return {**_json(db, c), "upcoming": slots, "planning": bool(_jobs(db, c.id)), "topics": [
        {"id": t.id, "title": t.title, "angle": t.angle, "source": t.source, "has_script": bool(t.script), "project_id": t.used_project_id} for t in topics]}


def _jobs(db, channel_id: str) -> int:
    return db.scalar(select(func.count()).select_from(Job).where(Job.kind.like("channel.%"), Job.status.in_(("queued", "running")), Job.payload["channel_id"].astext == channel_id))


@router.put("/channels/{channel_id}")
def edit(channel_id: str, body: ChannelBody, ws: WS, db: DB):
    c = _own(db, ws, channel_id)
    _apply(db, ws, c, body)
    return _json(db, c)


@router.delete("/channels/{channel_id}")
def remove(channel_id: str, ws: WS, db: DB):
    db.delete(_own(db, ws, channel_id))
    return {"ok": True}


class TopicBody(BaseModel):
    title: str = Field(min_length=3, max_length=200)
    angle: str = Field("", max_length=1000)
    script: str | None = Field(None, max_length=40000)


@router.post("/channels/{channel_id}/topics", status_code=201)
def add_topic(channel_id: str, body: TopicBody, ws: WS, db: DB):
    c = _own(db, ws, channel_id)
    if body.script:
        shooting_script.parse(body.script)
    last = db.scalar(select(func.coalesce(func.max(ChannelTopic.position), 0)).where(ChannelTopic.channel_id == c.id))
    db.add(ChannelTopic(channel_id=c.id, title=body.title, angle=body.angle, script=body.script or None, position=last + 1))
    return {"ok": True}


@router.delete("/channels/{channel_id}/topics/{topic_id}")
def remove_topic(channel_id: str, topic_id: str, ws: WS, db: DB):
    c = _own(db, ws, channel_id)
    t = db.get(ChannelTopic, topic_id)
    if t is None or t.channel_id != c.id:
        raise HTTPException(404, "Topic not found")
    db.delete(t)
    return {"ok": True}


@router.post("/channels/{channel_id}/topics/suggest")
def suggest(channel_id: str, ws: WS, db: DB):
    c = _own(db, ws, channel_id)
    if not Toolbox.load(db, ws.id).has("reasoning"):
        raise HTTPException(409, "Suggesting topics needs Claude. Connect it in Settings, or add topics yourself.")
    queue.enqueue(db, "channel.topics", key=c.id, payload={"channel_id": c.id, "count": 8}, max_attempts=2)
    return {"ok": True}


@router.post("/channels/{channel_id}/produce")
def produce_now(channel_id: str, ws: WS, db: DB):
    c = _own(db, ws, channel_id)
    has_topic = db.scalar(select(func.count()).select_from(ChannelTopic).where(ChannelTopic.channel_id == c.id, ChannelTopic.used_project_id.is_(None)))
    if not has_topic and not Toolbox.load(db, ws.id).has("reasoning"):
        raise HTTPException(409, "Add a topic first, or connect Claude to find topics automatically")
    queue.enqueue(db, "channel.produce", key=f"{c.id}:now", payload={"channel_id": c.id}, max_attempts=2)
    return {"ok": True}


# ---- publications ---------------------------------------------------------------------------------------------------
def pub_json(p: Publication, title: str, ex: Export | None) -> dict:
    return {"id": p.id, "project_id": p.project_id, "project_title": title, "channel_id": p.channel_id, "connection_id": p.connection_id, "title": p.title,
            "description": p.description, "tags": p.tags, "privacy": p.privacy, "status": p.status, "scheduled_for": p.scheduled_for, "approved_at": p.approved_at,
            "external_url": p.external_url, "error": p.error, "video_asset_id": ex.video_asset_id if ex else None, "poster_asset_id": ex.poster_asset_id if ex else None,
            "aspect": ex.aspect if ex else None, "seconds": ex.seconds if ex else None}


@router.get("/publications")
def publications(ws: WS, db: DB):
    rows = db.execute(select(Publication, Project, Export).join(Project, Project.id == Publication.project_id).join(Export, Export.id == Publication.export_id, isouter=True)
                      .where(Publication.workspace_id == ws.id).order_by(Publication.created_at.desc()).limit(100)).all()
    return {"items": [{**pub_json(p, pr.title, e), "qa_passed": (pr.qa or {}).get("passed"), "stale": pr.needs_render} for p, pr, e in rows]}


@router.post("/projects/{project_id}/publications", status_code=201)
def prepare(p: Proj, db: DB):
    """Prepare a finished video for publishing. It still needs approval."""
    ex = db.scalar(select(Export).where(Export.project_id == p.id, Export.is_master, Export.status == "ready"))
    if p.status != "complete" or ex is None:
        raise HTTPException(409, "Finish the video first")
    conn = db.scalar(select(PublishConnection).where(PublishConnection.workspace_id == p.workspace_id).limit(1))
    pub = Publication(workspace_id=p.workspace_id, project_id=p.id, channel_id=p.channel_id, export_id=ex.id, title=p.title[:100], description=describe(db, p),
                      tags=((p.script or {}).get("tags") or [])[:15], connection_id=conn.id if conn else None)
    db.add(pub)
    db.flush()
    return {"id": pub.id}


class PubEdit(BaseModel):
    title: str | None = Field(None, min_length=1, max_length=100)
    description: str | None = Field(None, max_length=5000)
    tags: list[Annotated[str, Field(max_length=60)]] | None = Field(None, max_length=30)
    privacy: Literal["private", "unlisted", "public"] | None = None
    connection_id: str | None = None
    scheduled_for: datetime | None = None


def _pub(db, ws, pub_id: str) -> Publication:
    p = db.get(Publication, pub_id, with_for_update=True)
    if p is None or p.workspace_id != ws.id:
        raise HTTPException(404, "Publication not found")
    return p


@router.patch("/publications/{pub_id}")
def edit_pub(pub_id: str, body: PubEdit, ws: WS, db: DB):
    p = _pub(db, ws, pub_id)
    if p.status in ("publishing", "published"):
        raise HTTPException(409, "This video is already on its way")
    data = body.model_dump(exclude_unset=True)
    if cid := data.get("connection_id"):
        conn = db.get(PublishConnection, cid)
        if conn is None or conn.workspace_id != ws.id:
            raise HTTPException(404, "Connected account not found")
    if (at := data.get("scheduled_for")) and at.tzinfo is None:
        data["scheduled_for"] = at.replace(tzinfo=ZoneInfo("UTC"))
    for k, v in data.items():
        setattr(p, k, v)
    if p.status in ("approved", "failed", "rejected"):  # what was approved has changed, so it needs approving again
        p.status, p.approved_at, p.approved_by, p.error = "awaiting_approval", None, None, None
    return {"ok": True}


@router.post("/publications/{pub_id}/approve")
def approve(pub_id: str, user: Me, ws: WS, db: DB):
    p = _pub(db, ws, pub_id)
    if p.status not in ("awaiting_approval", "failed", "rejected"):
        raise HTTPException(409, "This video has already been handled")
    if p.connection_id is None:
        raise HTTPException(409, "Choose a connected account first, or download the video and publish it yourself")
    if db.get(Project, p.project_id).needs_render:
        raise HTTPException(409, "The video was edited after its last render. Render it again first.")
    p.status, p.approved_by, p.approved_at, p.error = "approved", user.id, now(), None
    return {"ok": True}


@router.post("/publications/{pub_id}/reject")
def reject(pub_id: str, ws: WS, db: DB):
    p = _pub(db, ws, pub_id)
    if p.status in ("publishing", "published"):
        raise HTTPException(409, "This video is already on its way")
    p.status = "rejected"
    return {"ok": True}


# ---- connected accounts ----------------------------------------------------------------------------------------------
@router.get("/publishing/connections")
def connections(ws: WS, db: DB):
    rows = db.scalars(select(PublishConnection).where(PublishConnection.workspace_id == ws.id))
    return {"youtube_configured": youtube.configured(), "items": [{"id": c.id, "platform": c.platform, "name": c.account_name} for c in rows]}


@router.get("/publishing/youtube/connect")
def yt_connect(user: Me):
    if not youtube.configured():
        raise HTTPException(409, "YouTube is not set up on this installation. Add RF_YOUTUBE_CLIENT_ID and RF_YOUTUBE_CLIENT_SECRET.")
    return RedirectResponse(youtube.auth_url(sign_state({"u": user.id})), 302)


@router.get("/publishing/youtube/callback")
def yt_callback(user: Me, ws: WS, db: DB, code: str = "", state: str = "", error: str = ""):
    back = f"{get_settings().public_url}/settings?tab=publishing"
    data = read_state(state) if re.fullmatch(r"[\w\-=]+\.[0-9a-f]{64}", state) else None
    if error or not code or not data or data["u"] != user.id:
        return RedirectResponse(back + "&error=declined", 302)
    try:
        bundle = youtube.exchange(code)
        cid, name = youtube.my_channel(bundle)
    except ProviderError:
        return RedirectResponse(back + "&error=failed", 302)
    c = db.scalar(select(PublishConnection).where(PublishConnection.workspace_id == ws.id, PublishConnection.account_id == cid)) or PublishConnection(workspace_id=ws.id, platform="youtube", account_id=cid)
    c.account_name, c.secret = name, encrypt(json.dumps(bundle))
    db.add(c)
    return RedirectResponse(back + "&connected=1", 302)


@router.delete("/publishing/connections/{conn_id}")
def disconnect(conn_id: str, ws: WS, db: DB):
    c = db.get(PublishConnection, conn_id)
    if c is None or c.workspace_id != ws.id:
        raise HTTPException(404, "Connected account not found")
    db.delete(c)
    return {"ok": True}
