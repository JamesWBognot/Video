import io
import json
import re
import tempfile
import zipfile
from pathlib import Path
from typing import Annotated, Literal

from fastapi import APIRouter, HTTPException, UploadFile
from fastapi.responses import FileResponse
from pydantic import BaseModel, Field
from sqlalchemy import func, select, update
from starlette.background import BackgroundTask

from .. import queue
from ..config import get_settings
from ..models import Asset, Event, Export, Job, Project, Scene
from ..pipeline import director, shooting_script
from ..pipeline.context import STAGES, event, save_asset
from ..pipeline.schemas import (
    Aspect,
    Camera,
    EditSettings,
    ProjectSettings,
    Resolution,
    ScriptBeat,
    Template,
    Transition,
)
from ..providers.base import Cost, MediaResult
from ..providers.registry import Toolbox
from ..render import timeline
from ..render.ffmpeg import RenderError, probe
from ..render.inspect import check_image
from ..services import credits, projects
from ..storage import storage
from .deps import DB, WS, Proj

router = APIRouter(prefix="/api", tags=["projects"])


class NewProject(BaseModel):
    title: str = Field("", max_length=200)
    prompt: str = Field("", max_length=4000)
    script: str | None = Field(None, max_length=40000)
    settings: ProjectSettings
    budget_usd: float | None = Field(None, gt=0, le=1000)


class Batch(BaseModel):
    prompts: list[Annotated[str, Field(min_length=3, max_length=1000)]] = Field(min_length=1, max_length=25)
    settings: ProjectSettings
    budget_usd: float | None = Field(None, gt=0, le=1000)


def card(p: Project, poster: str | None = None, scenes: int = 0, export: Export | None = None) -> dict:
    return {"id": p.id, "title": p.title, "status": p.status, "stage": p.stage, "error": p.error, "created_at": p.created_at, "updated_at": p.updated_at,
            "aspect": p.settings["aspect"], "seconds": export.seconds if export and export.seconds else p.settings["seconds"], "platform": p.settings["platform"],
            "style": p.settings["style"], "spent_usd": float(p.spent_usd), "credits_spent": p.credits_spent, "poster_asset_id": poster, "scenes": scenes,
            "channel_id": p.channel_id, "video_asset_id": export.video_asset_id if export and export.status == "ready" else None,
            "progress": (STAGES.index(p.stage) + (1 if p.status == "complete" else 0)) / len(STAGES)}


def cards(db, rows: list[Project]) -> list[dict]:
    ids = [p.id for p in rows]
    ex = {e.project_id: e for e in db.scalars(select(Export).where(Export.project_id.in_(ids), Export.is_master))}
    counts = dict(db.execute(select(Scene.project_id, func.count()).where(Scene.project_id.in_(ids)).group_by(Scene.project_id)).all())
    return [card(p, ex[p.id].poster_asset_id if p.id in ex else None, counts.get(p.id, 0), ex.get(p.id)) for p in rows]


def _limit(db, ws) -> None:
    running = db.scalar(select(func.count()).select_from(Project).where(Project.workspace_id == ws.id, Project.status == "running"))
    cap = credits.PLANS[ws.plan].concurrent if get_settings().billing_enabled else 25
    if running >= cap:
        raise HTTPException(409, f"{running} video(s) are already in production, which is this workspace's limit. Wait for one to finish.")


@router.post("/estimate")
def estimate(body: ProjectSettings, ws: WS, db: DB):
    tools = Toolbox.load(db, ws.id)
    return {**projects.estimate(tools, body), "problems": projects.problems(tools, body), "balance": ws.credits}


@router.post("/script/check")
def check_script(body: dict, ws: WS):
    parsed = shooting_script.parse(str(body.get("script", ""))[:40000])
    n = sum(len(x["narration"].split()) for x in parsed["scenes"])
    return {"title": parsed["title"], "scenes": [{"narration": x["narration"], "kind": x["visual_kind"], "template": (x.get("motion") or {}).get("template")} for x in parsed["scenes"]],
            "words": n, "seconds": round(n / 2.45 + len(parsed["scenes"]) * 0.42)}


@router.post("/projects", status_code=201)
def create(body: NewProject, ws: WS, db: DB):
    script = body.script if body.settings.source == "script" else None
    opening = ""
    if script is not None:
        opening = " ".join(shooting_script.parse(script)["scenes"][0]["narration"].split()[:8]).rstrip(".,;:")
    elif len(body.prompt.strip()) < 3:
        raise HTTPException(422, "Describe the video you want")
    _limit(db, ws)
    title = body.title.strip() or re.sub(r"\s+", " ", body.prompt or opening or "Untitled video")[:80]
    p = projects.create(db, ws, title=title, prompt=body.prompt.strip(), source_script=script, settings=body.settings, budget_usd=body.budget_usd)
    projects.start(db, ws, p)
    return {"id": p.id}


@router.post("/projects/batch", status_code=201)
def batch(body: Batch, ws: WS, db: DB):
    """Start several videos with the same settings. All start or none do."""
    ids = []
    for text in body.prompts:
        _limit(db, ws)
        p = projects.create(db, ws, title=text[:80], prompt=text, source_script=None, settings=body.settings.model_copy(update={"source": "idea"}), budget_usd=body.budget_usd)
        projects.start(db, ws, p)
        ids.append(p.id)
    return {"ids": ids}


@router.get("/projects")
def index(ws: WS, db: DB, q: str = "", status: str = "", limit: int = 60, offset: int = 0):
    stmt = select(Project).where(Project.workspace_id == ws.id)
    if q:
        stmt = stmt.where(Project.title.icontains(q, autoescape=True))
    if status:
        stmt = stmt.where(Project.status == status)
    total = db.scalar(select(func.count()).select_from(stmt.subquery()))
    rows = list(db.scalars(stmt.order_by(Project.created_at.desc()).limit(min(limit, 100)).offset(offset)))
    return {"items": cards(db, rows), "total": total}


def asset_json(a: Asset) -> dict:
    return {"id": a.id, "kind": a.kind, "provider": a.provider, "model": a.model, "mime": a.mime, "width": a.width, "height": a.height, "seconds": a.seconds,
            "size_bytes": a.size_bytes, "cost_usd": float(a.cost_usd), "prompt": a.prompt, "license": a.license, "rejected": a.rejected, "scene_id": a.scene_id,
            "project_id": a.project_id, "created_at": a.created_at}


def export_json(e: Export) -> dict:
    return {"id": e.id, "aspect": e.aspect, "resolution": e.resolution, "status": e.status, "progress": e.progress, "error": e.error, "is_master": e.is_master,
            "video_asset_id": e.video_asset_id, "poster_asset_id": e.poster_asset_id, "srt_asset_id": e.srt_asset_id, "seconds": e.seconds, "updated_at": e.updated_at}


@router.get("/projects/{project_id}")
def show(p: Proj, db: DB):
    scenes = list(db.scalars(select(Scene).where(Scene.project_id == p.id).order_by(Scene.idx)))
    assets = list(db.scalars(select(Asset).where(Asset.project_id == p.id).order_by(Asset.created_at.desc())))
    exports = list(db.scalars(select(Export).where(Export.project_id == p.id).order_by(Export.is_master.desc(), Export.created_at)))
    log = list(db.scalars(select(Event).where(Event.project_id == p.id).order_by(Event.id.desc()).limit(120)))
    cut = timeline.build(scenes) if scenes else None
    at = {s.scene_id: s for s in cut.shots} if cut else {}
    master = next((e for e in exports if e.is_master), None)
    made = {a.id: a.created_at for a in assets}
    newest = made.get(master.video_asset_id) if master else None

    def outdated(e: Export) -> bool:  # an extra version rendered before the main one was last re-rendered
        return bool(not e.is_master and newest and e.video_asset_id in made and made[e.video_asset_id] < newest)

    jobs = dict(db.execute(select(Job.kind, func.count()).where(Job.project_id == p.id, Job.status.in_(("queued", "running"))).group_by(Job.kind)).all())
    return {
        **card(p, master.poster_asset_id if master else None, len(scenes), master),
        "prompt": p.prompt, "source_script": p.source_script, "settings": p.settings, "budget_usd": float(p.budget_usd), "research": p.research, "script": p.script, "style": p.style,
        "edit": p.edit, "qa": p.qa, "needs_render": p.needs_render, "music_asset_id": p.music_asset_id, "total_seconds": cut.total if cut else 0, "active_jobs": jobs,
        "scenes": [{
            "id": s.id, "idx": s.idx, "narration": s.narration, "visual_kind": s.visual_kind, "visual_prompt": s.visual_prompt, "camera": s.camera, "motion": s.motion,
            "overlay": s.overlay, "sfx": s.sfx, "transition": s.transition, "pause_after": s.pause_after, "clip_in": s.clip_in, "status": s.status, "error": s.error,
            "voice_asset_id": s.voice_asset_id, "visual_asset_id": s.visual_asset_id, "sfx_asset_id": s.sfx_asset_id, "voice_seconds": s.voice_seconds,
            "start": at[s.id].start, "seconds": at[s.id].seconds, "review": s.review} for s in scenes],
        "assets": [asset_json(a) for a in assets], "exports": [{**export_json(e), "outdated": outdated(e)} for e in exports],
        "events": [{"id": e.id, "stage": e.stage, "level": e.level, "message": e.message, "at": e.created_at} for e in log],
    }


@router.delete("/projects/{project_id}")
def remove(p: Proj, db: DB):
    queue.cancel_project(db, p.id)
    credits.settle(db, p)
    keys = list(db.scalars(select(Asset.storage_key).where(Asset.project_id == p.id)))
    db.delete(p)
    db.commit()
    for k in keys:
        storage().delete(k)
    return {"ok": True}


# ---- production controls ------------------------------------------------------------------------------------------
@router.post("/projects/{project_id}/resume")
def resume(p: Proj, ws: WS, db: DB, body: dict | None = None):
    if p.status not in ("review", "paused", "failed", "cancelled", "draft"):
        raise HTTPException(409, "This project is not waiting for anything")
    if body and body.get("budget_usd"):
        p.budget_usd = max(float(p.budget_usd), min(1000.0, float(body["budget_usd"])))
    _limit(db, ws)
    director.resume(db, p)
    return {"ok": True}


@router.post("/projects/{project_id}/cancel")
def cancel(p: Proj, db: DB):
    if p.status not in ("running", "review", "paused"):
        raise HTTPException(409, "Nothing is running")
    director.cancel(db, p)
    return {"ok": True}


def _editable(p: Project) -> None:
    if p.status == "running":
        raise HTTPException(409, "Production is running. Wait for it to finish, or stop it first.")


class Rerun(BaseModel):
    stage: Literal["script", "storyboard", "visuals", "edit"]
    note: str | None = Field(None, max_length=1000)


@router.post("/projects/{project_id}/rerun")
def rerun(body: Rerun, p: Proj, ws: WS, db: DB):
    """Redo a stage and everything after it, with optional direction."""
    _editable(p)
    _limit(db, ws)
    if STAGES.index(body.stage) > STAGES.index("storyboard") and not db.scalar(select(func.count()).select_from(Scene).where(Scene.project_id == p.id)):
        raise HTTPException(409, "There is no storyboard yet")
    if body.stage == "storyboard" and not p.script:
        raise HTTPException(409, "There is no script yet")
    if body.stage in ("script", "storyboard"):
        p.qa_round, p.music_asset_id = 0, None
    event(db, p.id, body.stage, f"Redoing the {body.stage}" + (f": {body.note}" if body.note else ""))
    director.start_stage(db, p, "audio" if body.stage == "visuals" else body.stage, {"note": body.note} if body.note else None)
    return {"ok": True}


class ScriptEdit(BaseModel):
    title: str = Field(min_length=1, max_length=200)
    description: str = Field("", max_length=4000)
    tags: list[Annotated[str, Field(max_length=60)]] = Field(default_factory=list, max_length=30)
    beats: list[ScriptBeat] = Field(min_length=1, max_length=120)


@router.put("/projects/{project_id}/script")
def edit_script(body: ScriptEdit, p: Proj):
    _editable(p)
    if p.settings["source"] == "script":
        raise HTTPException(409, "This video was made from your own script. Edit the scenes instead.")
    p.script, p.title = body.model_dump(), body.title
    return {"ok": True}


@router.patch("/projects/{project_id}/edit")
def edit_settings(body: dict, p: Proj):
    _editable(p)
    p.edit = EditSettings(**{**(p.edit or {}), **body}).model_dump()
    p.needs_render = True
    return p.edit


class TitleEdit(BaseModel):
    title: str = Field(min_length=1, max_length=200)


@router.patch("/projects/{project_id}")
def rename(body: TitleEdit, p: Proj):
    p.title = body.title
    return {"ok": True}


@router.post("/projects/{project_id}/music")
def new_music(p: Proj, db: DB):
    _editable(p)
    queue.enqueue(db, "scene.voice", project_id=p.id, lane="render", payload={"music": True})
    return {"ok": True}


# ---- scenes ---------------------------------------------------------------------------------------------------------
class MotionEdit(BaseModel):
    template: Template
    headline: str = Field("", max_length=300)
    kicker: str = Field("", max_length=80)
    sub: str = Field("", max_length=200)
    emphasis: str = Field("", max_length=80)
    value: str = Field("", max_length=40)
    unit: str = Field("", max_length=40)
    label: str = Field("", max_length=200)
    backdrop: Literal["", "speed", "grid", "particles", "rays", "waves"] = ""
    items: list[dict[Literal["value", "label"], Annotated[str, Field(max_length=120)]]] = Field(default_factory=list, max_length=5)


class SceneEdit(BaseModel):
    narration: str | None = Field(None, max_length=2000)
    visual_kind: Literal["video", "image", "stock", "motion", "upload"] | None = None
    visual_prompt: str | None = Field(None, max_length=3000)
    camera: Camera | None = None
    motion: MotionEdit | None = None
    overlay: str | None = Field(None, max_length=120)
    sfx: str | None = Field(None, max_length=200)
    transition: Transition | None = None
    pause_after: float | None = Field(None, ge=0, le=5)
    clip_in: float | None = Field(None, ge=0, le=600)


def _scene(db, p: Project, scene_id: str) -> Scene:
    s = db.get(Scene, scene_id)
    if s is None or s.project_id != p.id:
        raise HTTPException(404, "Scene not found")
    return s


def _voice_job(db, p: Project) -> None:
    queue.enqueue(db, "scene.voice", project_id=p.id, lane="render", priority=50)


@router.patch("/projects/{project_id}/scenes/{scene_id}")
def edit_scene(scene_id: str, body: SceneEdit, p: Proj, db: DB):
    """Save changes. New words are re-narrated right away; a new picture waits for Regenerate."""
    _editable(p)
    s = _scene(db, p, scene_id)
    data = body.model_dump(exclude_unset=True)
    if data.get("motion"):
        data["motion"] = {k: v for k, v in data["motion"].items() if v not in ("", [])}
    revoice = "narration" in data and data["narration"] != s.narration or "sfx" in data and data["sfx"] != s.sfx
    if "sfx" in data and data["sfx"] != s.sfx:
        s.sfx_asset_id = None
    if data.get("visual_kind") == "motion" and s.visual_kind != "motion":
        s.visual_asset_id, s.status = None, "ready"
        data.setdefault("motion", s.motion or shooting_script.auto_motion(data.get("narration") or s.narration, s.idx == 0))
    for k, v in data.items():
        setattr(s, k, (v or None) if k in ("sfx", "overlay") else v)
    p.needs_render = True
    if revoice and p.stage not in ("research", "script", "storyboard"):
        _voice_job(db, p)
    return {"ok": True}


class Regenerate(BaseModel):
    note: str | None = Field(None, max_length=500)


@router.post("/projects/{project_id}/scenes/{scene_id}/regenerate")
def regenerate(scene_id: str, body: Regenerate, p: Proj, ws: WS, db: DB):
    _editable(p)
    s = _scene(db, p, scene_id)
    if s.visual_kind not in ("video", "image", "stock"):
        raise HTTPException(409, "Only generated or stock pictures can be regenerated")
    tools = Toolbox.load(db, ws.id)
    if not tools.has("image") and not (s.visual_kind == "stock" and (tools.has("stock_image") or tools.has("stock_video"))):
        raise HTTPException(409, "Connect an image provider (Gemini or fal.ai) in Settings to generate pictures")
    s.status, s.note, s.error = "planned", body.note, None
    queue.enqueue(db, "scene.visual", project_id=p.id, key=s.id, payload={"scene_id": s.id}, priority=50)
    return {"ok": True}


class NewScene(BaseModel):
    after: int = Field(ge=-1)
    narration: str = Field(min_length=1, max_length=2000)


@router.post("/projects/{project_id}/scenes", status_code=201)
def add_scene(body: NewScene, p: Proj, db: DB):
    _editable(p)
    db.execute(update(Scene).where(Scene.project_id == p.id, Scene.idx > body.after).values(idx=Scene.idx + 1))
    s = Scene(project_id=p.id, idx=body.after + 1, narration=body.narration, visual_kind="motion", status="ready", motion=shooting_script.auto_motion(body.narration, False))
    db.add(s)
    db.flush()
    p.needs_render = True
    _voice_job(db, p)
    return {"id": s.id}


@router.delete("/projects/{project_id}/scenes/{scene_id}")
def delete_scene(scene_id: str, p: Proj, db: DB):
    _editable(p)
    s = _scene(db, p, scene_id)
    if db.scalar(select(func.count()).select_from(Scene).where(Scene.project_id == p.id)) == 1:
        raise HTTPException(409, "A video needs at least one scene")
    db.delete(s)
    db.flush()
    db.execute(update(Scene).where(Scene.project_id == p.id, Scene.idx > s.idx).values(idx=Scene.idx - 1))
    p.needs_render = True
    return {"ok": True}


class Order(BaseModel):
    ids: list[str]


@router.put("/projects/{project_id}/scenes/order")
def reorder(body: Order, p: Proj, db: DB):
    _editable(p)
    rows = {s.id: s for s in db.scalars(select(Scene).where(Scene.project_id == p.id))}
    if sorted(rows) != sorted(body.ids):
        raise HTTPException(409, "The scene list changed. Reload and try again.")
    for i, sid in enumerate(body.ids):
        rows[sid].idx = i
    p.needs_render = True
    return {"ok": True}


class UseAsset(BaseModel):
    asset_id: str


@router.post("/projects/{project_id}/scenes/{scene_id}/use")
def use_asset(scene_id: str, body: UseAsset, p: Proj, db: DB):
    """Put any picture from the workspace on a scene, including an earlier or rejected take."""
    _editable(p)
    s, a = _scene(db, p, scene_id), db.get(Asset, body.asset_id)
    if a is None or a.workspace_id != p.workspace_id or a.kind not in ("video", "image") or a.width is None:
        raise HTTPException(404, "Picture not found")
    s.visual_asset_id, s.status, s.error, s.clip_in = a.id, "ready", None, 0
    s.visual_kind = "upload" if a.provider == "upload" else a.kind if s.visual_kind != "stock" else "stock"
    p.needs_render = True
    return {"ok": True}


UPLOADS = {".mp4": "video/mp4", ".mov": "video/quicktime", ".webm": "video/webm", ".jpg": "image/jpeg", ".jpeg": "image/jpeg", ".png": "image/png", ".webp": "image/webp"}
FORMATS = {".mp4": "mp4", ".mov": "mov", ".webm": "webm"}


@router.post("/projects/{project_id}/scenes/{scene_id}/upload", status_code=201)
def upload(scene_id: str, file: UploadFile, p: Proj, db: DB):
    _editable(p)
    s = _scene(db, p, scene_id)
    ext = Path(file.filename or "").suffix.lower()
    if ext not in UPLOADS:
        raise HTTPException(415, "Upload an MP4, MOV, WebM, JPEG, PNG or WebP file")
    limit = get_settings().max_upload_mb << 20
    with tempfile.TemporaryDirectory(prefix="reelforge-up-") as d:
        path, size = Path(d) / f"upload{ext}", 0
        with path.open("wb") as f:
            while chunk := file.file.read(1 << 20):
                size += len(chunk)
                if size > limit:
                    raise HTTPException(413, f"Files can be up to {get_settings().max_upload_mb} MB")
                f.write(chunk)
        kind = "video" if ext in FORMATS else "image"
        try:
            # The content decides, not the name: playlists and mislabelled files are refused.
            if kind == "image" and (why := check_image(path)):
                raise HTTPException(422, why)
            info = probe(path)
        except RenderError as e:
            raise HTTPException(422, "This file could not be read") from e
        if not info.width or kind == "video" and (FORMATS[ext] not in info.format or info.seconds < 0.5):
            raise HTTPException(422, "This file has no usable picture")
        res = MediaResult(path, UPLOADS[ext], Cost(0, 1, "items"), "", {"source": "Uploaded by you"})
        a = save_asset(db, p.workspace_id, p.id, res, kind, "upload", scene_id=s.id, size=(info.width, info.height), seconds=info.seconds if kind == "video" else None)
    s.visual_asset_id, s.visual_kind, s.status, s.error, s.clip_in = a.id, "upload", "ready", None, 0
    p.needs_render = True
    db.flush()
    return asset_json(a)


# ---- exports --------------------------------------------------------------------------------------------------------
class NewExport(BaseModel):
    aspect: Aspect
    resolution: Resolution


@router.post("/projects/{project_id}/exports", status_code=201)
def new_export(body: NewExport, p: Proj, ws: WS, db: DB):
    _editable(p)
    if p.status != "complete":
        raise HTTPException(409, "Finish the video first")
    projects.check_plan(ws, ProjectSettings(**{k: v for k, v in p.settings.items() if k in ProjectSettings.model_fields} | {"resolution": body.resolution}))
    e = db.scalar(select(Export).where(Export.project_id == p.id, Export.aspect == body.aspect, Export.resolution == body.resolution))
    if e and e.is_master:
        raise HTTPException(409, "That is the main version. Use Render to update it.")
    if e and e.status in ("queued", "rendering"):
        raise HTTPException(409, "This version is already rendering")
    if e is None:
        e = Export(project_id=p.id, aspect=body.aspect, resolution=body.resolution)
        db.add(e)
        db.flush()
    e.status, e.progress, e.error = "queued", 0, None
    credits.hold(db, p, credits.RENDER_CREDITS_PER_MINUTE[body.resolution] * max(1, -(-int(e.seconds or p.settings["seconds"]) // 60)))
    queue.enqueue(db, "export.render", project_id=p.id, key=e.id, lane="render", payload={"export_id": e.id}, max_attempts=2)
    return export_json(e)


@router.get("/projects/{project_id}/bundle")
def bundle(p: Proj, db: DB):
    """Everything in one zip: finished files of the current edit, subtitles, every asset used, and the project as JSON."""
    data = show(p, db)
    slug = re.sub(r"[^a-z0-9]+", "-", p.title.lower()).strip("-")[:60] or "video"
    f = tempfile.NamedTemporaryFile(suffix=".zip", delete=False)  # noqa: SIM115
    with zipfile.ZipFile(f, "w", zipfile.ZIP_STORED) as z:
        used = {i for s in data["scenes"] for i in (s["voice_asset_id"], s["visual_asset_id"], s["sfx_asset_id"]) if i} | {p.music_asset_id}
        for e in (e for e in data["exports"] if not e["outdated"]):
            for i, name in ((e["video_asset_id"], "mp4"), (e["srt_asset_id"], "srt"), (e["poster_asset_id"], "jpg")):
                if i:
                    z.write(storage().local(db.get(Asset, i).storage_key), f"{slug}/{slug}-{e['aspect'].replace(':', 'x')}-{e['resolution']}.{name}")
        order = {s["id"]: s["idx"] + 1 for s in data["scenes"]}
        for a in db.scalars(select(Asset).where(Asset.id.in_([i for i in used if i]))):
            name = f"scene-{order[a.scene_id]:02d}-{a.kind}" if a.scene_id in order else a.kind
            z.write(storage().local(a.storage_key), f"{slug}/assets/{name}{Path(a.storage_key).suffix}")
        buf = io.StringIO()
        json.dump({k: v for k, v in data.items() if k not in ("events", "active_jobs")}, buf, default=str, indent=2, ensure_ascii=False)
        z.writestr(f"{slug}/project.json", buf.getvalue())
        z.writestr(f"{slug}/description.txt", director.describe(db, p))
    f.close()
    return FileResponse(f.name, filename=f"{slug}.zip", media_type="application/zip", background=BackgroundTask(Path(f.name).unlink, missing_ok=True))
