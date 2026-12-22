"""Moves projects through the stages. The only place that decides what happens next."""
import logging

from sqlalchemy import func, select, update
from sqlalchemy.orm import Session

from .. import queue
from ..db import session_scope
from ..models import Asset, Channel, Export, Job, Project, Publication, Scene, now
from ..providers.base import ProviderError, TransientError
from ..render.ffmpeg import RenderError
from ..services import credits
from . import audio, finishing, visuals, writing
from .context import STAGES, Run, Stop, event
from .shooting_script import ScriptError

log = logging.getLogger("reelforge.director")
RENDER_STAGES = {"edit", "audio"}  # CPU-bound work goes to the render lane


def start_stage(db: Session, project: Project, stage: str, payload: dict | None = None) -> None:
    project.stage, project.status, project.error = stage, "running", None
    kind = f"stage.{stage}"
    queue.enqueue(db, kind, project_id=project.id, payload=payload, lane="render" if stage in RENDER_STAGES else "generate")


def advance(db: Session, project_id: str, done: str) -> None:
    """Called in the transaction that completes a stage."""
    p = db.scalar(select(Project).where(Project.id == project_id).with_for_update())
    if p is None or p.status != "running" or p.stage != done:
        return
    if done == "script" and p.settings.get("review_script") or done == "storyboard" and p.settings.get("review_storyboard"):
        p.status = "review"
        event(db, p.id, done, f"Waiting for you to review the {done}")
        credits.settle(db, p)
        return
    if done == STAGES[-1]:
        _complete(db, p)
        return
    start_stage(db, p, STAGES[STAGES.index(done) + 1])


def _complete(db: Session, p: Project) -> None:
    p.status, p.completed_at = "complete", now()
    credits.settle(db, p)
    if not p.channel_id or db.scalar(select(Publication).where(Publication.project_id == p.id)):
        return
    ch = db.get(Channel, p.channel_id)
    ex = db.scalar(select(Export).where(Export.project_id == p.id, Export.is_master))
    script = p.script or {}
    passed = bool((p.qa or {}).get("passed"))
    # Nothing goes out without a person unless the channel owner switched approval off, and never after a failed check.
    auto = not ch.require_approval and passed and ch.connection_id
    slot = p.settings.get("publish_at")
    db.add(Publication(
        workspace_id=p.workspace_id, project_id=p.id, channel_id=ch.id, connection_id=ch.connection_id, export_id=ex.id,
        title=p.title[:100], description=describe(db, p), tags=(script.get("tags") or [])[:15], privacy=ch.privacy,
        status="approved" if auto else "awaiting_approval", scheduled_for=slot, approved_at=now() if auto else None))
    event(db, p.id, "export", "Approved automatically for publishing" if auto else "Waiting for your approval to publish")


def describe(db: Session, p: Project) -> str:
    parts = [(p.script or {}).get("description", "")]
    if src := (p.research or {}).get("sources"):
        parts.append("Sources:\n" + "\n".join(s["url"] for s in src[:8]))
    used = [i for (i,) in db.execute(select(Scene.visual_asset_id).where(Scene.project_id == p.id, Scene.visual_asset_id.isnot(None)))]
    if text := finishing.credits_text(list(db.scalars(select(Asset).where(Asset.id.in_(used))))):
        parts.append("Picture credits:\n" + text)
    return "\n\n".join(x for x in parts if x)[:4900]


# ---- job handlers -------------------------------------------------------------------------------------------------
def _simple(stage: str, fn):
    def handler(job: Job) -> None:
        run = Run(job.project_id, job.id)
        if run.project.stage != stage or run.project.status != "running":
            return
        fn(run, job.payload)
        with session_scope() as db:
            advance(db, run.id, stage)
    return handler


def _visuals(job: Job) -> None:
    """Fan out: one job per scene that still needs a picture."""
    run = Run(job.project_id, job.id)
    if run.project.stage != "visuals" or run.project.status != "running":
        return
    visuals.cast_references(run)
    with session_scope() as db:
        todo = list(db.scalars(select(Scene).where(Scene.project_id == run.id, Scene.status != "ready").order_by(Scene.idx)))
        for s in todo:
            queue.enqueue(db, "scene.visual", project_id=run.id, key=s.id, payload={"scene_id": s.id})
        if not todo:
            advance(db, run.id, "visuals")


def _scene_visual(job: Job) -> None:
    run = Run(job.project_id, job.id)
    visuals.scene_visual(run, job.payload)
    with session_scope() as db:
        p = db.scalar(select(Project).where(Project.id == run.id).with_for_update())  # serialises the last-scene check
        left = db.scalar(select(func.count()).select_from(Scene).where(Scene.project_id == run.id, Scene.status != "ready"))
        if p and p.status == "running" and p.stage == "visuals" and left == 0:
            advance(db, run.id, "visuals")
        elif p and p.status == "complete":
            p.needs_render = True
            if left == 0 and not queue.active(db, p.id, "stage.visuals"):
                credits.settle(db, p)


def _qa(job: Job) -> None:
    run = Run(job.project_id, job.id)
    if run.project.stage != "qa" or run.project.status != "running":
        return
    again = finishing.qa(run)
    with session_scope() as db:
        if again:
            p = db.scalar(select(Project).where(Project.id == run.id).with_for_update())
            if p.status == "running":
                start_stage(db, p, "visuals")
        else:
            advance(db, run.id, "qa")


def _render_export(job: Job) -> None:
    run = Run(job.project_id, job.id)
    finishing.render_export(run, job.payload["export_id"])
    with session_scope() as db:
        p = db.get(Project, run.id)
        if p.status != "running":
            credits.settle(db, p)


def _voice(job: Job) -> None:
    """Re-narrate edited scenes of a finished project."""
    run = Run(job.project_id, job.id)
    audio.narrate(run)
    audio.effects(run)
    if job.payload.get("music"):
        audio.score(run, force=True)
    with session_scope() as db:
        p = db.get(Project, run.id)
        p.needs_render = True
        if p.status != "running":
            credits.settle(db, p)


def _channel(job: Job) -> None:
    from ..services import channels  # imported late: channels creates projects, which start stages here

    channels.handle(job)


HANDLERS = {
    "channel.produce": _channel,
    "channel.topics": _channel,
    "publish": _channel,
    "stage.research": _simple("research", lambda r, p: writing.research(r)),
    "stage.script": _simple("script", lambda r, p: writing.script(r, p.get("note"))),
    "stage.storyboard": _simple("storyboard", lambda r, p: writing.storyboard(r, p.get("note"))),
    "stage.audio": _simple("audio", lambda r, p: audio.audio(r)),
    "stage.visuals": _visuals,
    "scene.visual": _scene_visual,
    "stage.edit": _simple("edit", lambda r, p: finishing.edit(r)),
    "stage.qa": _qa,
    "stage.export": _simple("export", lambda r, p: finishing.export(r)),
    "export.render": _render_export,
    "scene.voice": _voice,
}


def execute(job: Job) -> None:
    """Run one claimed job and record how it ended."""
    try:
        HANDLERS[job.kind](job)
    except queue.Defer as d:
        with session_scope() as db:
            queue.defer(db, job, d)
        return
    except Stop:
        pass
    except credits.LimitReached as e:
        with session_scope() as db:
            queue.fail(db, job, str(e), retry=False)
            _halt(db, job, str(e), "paused")
        return
    except Exception as e:
        known = isinstance(e, (ProviderError, ScriptError, RenderError, ValueError))
        if known:
            log.warning("job %s %s: %s", job.kind, job.id, e)
        else:
            log.exception("job %s %s crashed", job.kind, job.id)
        retry = isinstance(e, TransientError) or not known
        text = str(e) if known else f"Unexpected error: {type(e).__name__}. It has been logged."
        with session_scope() as db:
            if not queue.fail(db, job, text, retry=retry, wait=getattr(e, "retry_after", None)):
                _halt(db, job, text, "failed")
        return
    with session_scope() as db:
        queue.finish(db, job)


def _halt(db: Session, job: Job, message: str, status: str) -> None:
    if job.kind in ("publish", "channel.topics", "channel.produce"):
        from ..services import channels

        channels.failed(db, job, message)
        return
    if job.kind == "export.render":
        db.execute(update(Export).where(Export.id == job.payload["export_id"]).values(status="failed", error=message))
    if not job.project_id:
        return
    p = db.scalar(select(Project).where(Project.id == job.project_id).with_for_update())
    if p is None:
        return
    if job.kind == "scene.visual":
        db.execute(update(Scene).where(Scene.id == job.payload["scene_id"]).values(status="failed", error=message))
    event(db, p.id, p.stage, message, "error")
    if p.status == "running":
        p.status, p.error = status, message
        db.execute(update(Export).where(Export.project_id == p.id, Export.status == "rendering").values(status="failed", error=message))
        credits.settle(db, p)
    elif p.status == "complete":
        credits.settle(db, p)


def resume(db: Session, p: Project) -> None:
    """Continue from the stage that stopped. Finished work is kept, so nothing is paid for twice."""
    db.execute(update(Scene).where(Scene.project_id == p.id, Scene.status.in_(("failed", "working"))).values(status="planned", error=None))
    if p.status == "review":
        event(db, p.id, p.stage, "Approved")
        start_stage(db, p, STAGES[STAGES.index(p.stage) + 1])
    else:
        event(db, p.id, p.stage, "Resumed")
        start_stage(db, p, p.stage)


def cancel(db: Session, p: Project) -> None:
    queue.cancel_project(db, p.id)
    p.status = "cancelled"
    event(db, p.id, p.stage, "Cancelled")
    credits.settle(db, p)
