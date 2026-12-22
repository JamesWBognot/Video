import re
import tempfile
from datetime import timedelta
from pathlib import Path

from fastapi import APIRouter, HTTPException
from fastapi.responses import FileResponse, RedirectResponse
from pydantic import BaseModel, Field
from sqlalchemy import func, select

from ..config import get_settings
from ..models import Asset, Export, Project, Publication, Usage, now
from ..providers.registry import Toolbox
from ..services import credits
from ..storage import storage
from .deps import DB, WS
from .projects import asset_json, cards, export_json

router = APIRouter(prefix="/api", tags=["library"])


@router.get("/dashboard")
def dashboard(ws: WS, db: DB):
    mine = select(Project).where(Project.workspace_id == ws.id)
    recent = list(db.scalars(mine.order_by(Project.updated_at.desc()).limit(8)))
    active = list(db.scalars(mine.where(Project.status.in_(("running", "review", "paused"))).order_by(Project.updated_at.desc()).limit(10)))
    counts = dict(db.execute(select(Project.status, func.count()).where(Project.workspace_id == ws.id).group_by(Project.status)).all())
    seconds = db.scalar(select(func.coalesce(func.sum(Export.seconds), 0)).join(Project, Project.id == Export.project_id)
                        .where(Project.workspace_id == ws.id, Export.is_master, Export.status == "ready"))
    waiting = db.scalar(select(func.count()).select_from(Publication).where(Publication.workspace_id == ws.id, Publication.status == "awaiting_approval"))
    tools = Toolbox.load(db, ws.id)
    return {"recent": cards(db, recent), "active": cards(db, active), "counts": counts, "finished_seconds": seconds, "awaiting_approval": waiting,
            "month_usd": float(credits.month_spend(db, ws.id)), "monthly_budget_usd": float(ws.monthly_budget_usd), "credits": ws.credits, "plan": ws.plan,
            "plan_credits": credits.PLANS[ws.plan].credits, "billing_enabled": get_settings().billing_enabled,
            "ready": {c: tools.has(c) for c in ("reasoning", "video", "image", "voice")}}


@router.get("/usage")
def usage(ws: WS, db: DB, days: int = 30):
    days = max(1, min(days, 365))
    since = now() - timedelta(days=days)
    base = (Usage.workspace_id == ws.id, Usage.created_at >= since)
    day = func.date(Usage.created_at)
    by_day = db.execute(select(day, func.sum(Usage.cost_usd), func.sum(Usage.credits)).where(*base).group_by(day).order_by(day)).all()
    by_provider = db.execute(select(Usage.provider, Usage.operation, func.count(), func.sum(Usage.quantity), func.max(Usage.unit), func.sum(Usage.cost_usd), func.sum(Usage.credits))
                             .where(*base).group_by(Usage.provider, Usage.operation).order_by(func.sum(Usage.cost_usd).desc())).all()
    by_project = db.execute(select(Project.id, Project.title, func.sum(Usage.cost_usd), func.sum(Usage.credits)).join(Project, Project.id == Usage.project_id)
                            .where(*base).group_by(Project.id, Project.title).order_by(func.sum(Usage.cost_usd).desc()).limit(12)).all()
    return {"days": [{"date": str(d), "usd": float(u), "credits": c} for d, u, c in by_day],
            "providers": [{"provider": p, "operation": o, "calls": n, "quantity": float(q or 0), "unit": u, "usd": float(c), "credits": cr} for p, o, n, q, u, c, cr in by_provider],
            "projects": [{"id": i, "title": t, "usd": float(u), "credits": c} for i, t, u, c in by_project],
            "month_usd": float(credits.month_spend(db, ws.id)), "monthly_budget_usd": float(ws.monthly_budget_usd)}


@router.get("/assets")
def assets(ws: WS, db: DB, kind: str = "", limit: int = 60, offset: int = 0):
    stmt = select(Asset, Project.title).join(Project, Project.id == Asset.project_id, isouter=True).where(Asset.workspace_id == ws.id, Asset.rejected.is_(None))
    stmt = stmt.where(Asset.kind == kind) if kind else stmt.where(Asset.kind.in_(("video", "image", "music", "voice", "sfx")))
    total = db.scalar(select(func.count()).select_from(stmt.subquery()))
    rows = db.execute(stmt.order_by(Asset.created_at.desc()).limit(min(limit, 100)).offset(offset)).all()
    return {"items": [{**asset_json(a), "project_title": t} for a, t in rows], "total": total}


@router.get("/exports")
def exports(ws: WS, db: DB):
    rows = db.execute(select(Export, Project.title, Asset.size_bytes).join(Project, Project.id == Export.project_id).join(Asset, Asset.id == Export.video_asset_id, isouter=True)
                      .where(Project.workspace_id == ws.id).order_by(Export.updated_at.desc()).limit(200)).all()
    return {"items": [{**export_json(e), "project_id": e.project_id, "project_title": t, "size_bytes": n} for e, t, n in rows]}


@router.get("/assets/{asset_id}/file")
def asset_file(asset_id: str, ws: WS, db: DB, download: bool = False):
    a = db.get(Asset, asset_id)
    if a is None or a.workspace_id != ws.id:
        raise HTTPException(404, "File not found")
    title = "video"
    if a.project_id:
        title = re.sub(r"[^a-z0-9]+", "-", db.get(Project, a.project_id).title.lower()).strip("-")[:60] or "video"
    name = f"{title}-{a.kind}{Path(a.storage_key).suffix}" if a.kind != "render" else f"{title}-{a.height}p.mp4"
    if url := storage().url(a.storage_key, name if download else None):
        return RedirectResponse(url, 302)
    path = storage().local(a.storage_key)
    if not path.exists():
        raise HTTPException(404, "File not found")
    return FileResponse(path, media_type=a.mime, filename=name, content_disposition_type="attachment" if download else "inline",
                        headers={"Cache-Control": "private, max-age=31536000, immutable", "X-Content-Type-Options": "nosniff"})


@router.get("/voices")
def voices(ws: WS, db: DB):
    tools = Toolbox.load(db, ws.id)
    out, errors = [], []
    for pid in tools.order("voice"):
        try:
            out += [{"provider": pid, "id": v.id, "name": v.name, "description": v.description, "gender": v.gender, "accent": v.accent} for v in tools.client(pid).voices()]
        except Exception as e:
            errors.append(f"{pid}: {e}")
    return {"voices": out, "errors": errors}


class Preview(BaseModel):
    provider: str = Field(max_length=40)
    voice_id: str = Field(max_length=80)
    speed: float = Field(1.0, ge=0.7, le=1.3)


SAMPLE = "Some stories begin with a whisper. This one starts at full speed."


@router.post("/voices/preview")
def preview(body: Preview, ws: WS, db: DB):
    """A short sample. Only the built-in voice is previewed here, because it costs nothing."""
    if body.provider != "builtin":
        raise HTTPException(409, "Preview ElevenLabs voices on their site; samples there are free")
    from ..providers.local_voice import VOICES, BuiltinVoice

    if body.voice_id not in {v.id for v in VOICES}:
        raise HTTPException(404, "Voice not found")
    path = get_settings().data_dir / "previews" / f"{body.voice_id}-{body.speed:.2f}.wav"
    if not path.exists():
        path.parent.mkdir(parents=True, exist_ok=True)
        with tempfile.TemporaryDirectory(dir=path.parent) as d:
            BuiltinVoice().speak(text=SAMPLE, voice=body.voice_id, speed=body.speed, before="", after="", workdir=Path(d)).path.replace(path)
    return FileResponse(path, media_type="audio/wav")
