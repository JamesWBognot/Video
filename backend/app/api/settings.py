from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field
from sqlalchemy import select

from ..config import get_settings
from ..models import ProviderCredential, ProviderHealth
from ..pipeline.context import note_health
from ..pipeline.schemas import ProjectSettings
from ..providers import local_voice
from ..providers.base import ProviderError
from ..providers.registry import INFO, ORDER, Toolbox
from ..security import encrypt
from .deps import DB, WS

router = APIRouter(prefix="/api", tags=["settings"])


@router.get("/integrations")
def integrations(ws: WS, db: DB):
    creds = {c.provider: c for c in db.scalars(select(ProviderCredential).where(ProviderCredential.workspace_id == ws.id))}
    health = {h.provider: h for h in db.scalars(select(ProviderHealth).where(ProviderHealth.workspace_id == ws.id))}
    tools, out = Toolbox.load(db, ws.id), []
    for i in INFO.values():
        h, ready = health.get(i.id), tools.available(i.id) and (i.id != "builtin" or local_voice.installed())
        ok = h and h.last_ok_at and (not h.last_error_at or h.last_ok_at > h.last_error_at)
        state = "off" if not ready else "working" if ok else "error" if h and h.last_error_at else "unverified"
        out.append({"id": i.id, "name": i.name, "capabilities": i.capabilities, "summary": i.summary, "needs_key": i.needs_key, "key_url": i.key_url, "pricing": i.pricing,
                    "commercial": i.commercial, "evidence": i.evidence, "state": state, "source": "own" if i.id in creds else "platform" if ready and i.needs_key else None,
                    "hint": creds[i.id].hint if i.id in creds else None, "last_ok_at": h.last_ok_at if h else None, "last_error": h.last_error if h and not ok else None})
    return {"items": out, "order": {c: tools.order(c) for c in ORDER}}


class Key(BaseModel):
    key: str = Field(min_length=8, max_length=500)


def _known(provider: str) -> None:
    if provider not in INFO:
        raise HTTPException(404, "Unknown provider")


@router.put("/integrations/{provider}")
def set_key(provider: str, body: Key, ws: WS, db: DB):
    """Stored encrypted, never returned."""
    _known(provider)
    if not INFO[provider].needs_key:
        raise HTTPException(409, "This provider needs no key")
    key = body.key.strip()
    c = db.scalar(select(ProviderCredential).where(ProviderCredential.workspace_id == ws.id, ProviderCredential.provider == provider)) or ProviderCredential(workspace_id=ws.id, provider=provider)
    c.secret, c.hint = encrypt(key), f"…{key[-4:]}"
    db.add(c)
    if h := db.get(ProviderHealth, (ws.id, provider)):
        db.delete(h)
    return {"ok": True}


@router.delete("/integrations/{provider}")
def clear_key(provider: str, ws: WS, db: DB):
    if c := db.scalar(select(ProviderCredential).where(ProviderCredential.workspace_id == ws.id, ProviderCredential.provider == provider)):
        db.delete(c)
    if h := db.get(ProviderHealth, (ws.id, provider)):
        db.delete(h)
    return {"ok": True}


@router.post("/integrations/{provider}/verify")
def verify(provider: str, ws: WS, db: DB):
    """A real call to the provider that costs nothing."""
    _known(provider)
    tools = Toolbox.load(db, ws.id)
    if not tools.available(provider):
        raise HTTPException(409, "Add a key first")
    if provider == "builtin":
        if not local_voice.installed():
            raise HTTPException(409, "The voice model is not installed. Run: python -m app.cli setup-voice")
        note_health(ws.id, provider, None)
        return {"ok": True, "message": "Voice model installed."}
    try:
        message = tools.client(provider).verify()
    except (ProviderError, ValueError) as e:
        note_health(ws.id, provider, str(e))
        return {"ok": False, "message": str(e)}
    note_health(ws.id, provider, None)
    return {"ok": True, "message": message}


class WorkspaceEdit(BaseModel):
    name: str | None = Field(None, min_length=1, max_length=120)
    monthly_budget_usd: float | None = Field(None, ge=0, le=100000)
    defaults: ProjectSettings | None = None


@router.patch("/workspace")
def edit(body: WorkspaceEdit, ws: WS):
    if body.name:
        ws.name = body.name
    if body.monthly_budget_usd is not None:
        ws.monthly_budget_usd = body.monthly_budget_usd
    if body.defaults:
        ws.defaults = body.defaults.model_dump(exclude={"source"})
    return {"ok": True}


@router.get("/health", include_in_schema=False)
def health(db: DB):
    db.execute(select(1))
    return {"ok": True, "env": get_settings().env}
