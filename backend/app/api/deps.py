from datetime import timedelta
from typing import Annotated
from urllib.parse import urlparse

from fastapi import Cookie, Depends, HTTPException, Request
from sqlalchemy import delete, func, select
from sqlalchemy.orm import Session

from ..config import get_settings
from ..db import get_db
from ..models import AuthSession, LoginAttempt, Project, User, Workspace, now
from ..security import hash_token

COOKIE = "rf_session"
DB = Annotated[Session, Depends(get_db)]


def current_user(db: DB, rf_session: Annotated[str | None, Cookie()] = None) -> User:
    s = db.get(AuthSession, hash_token(rf_session)) if rf_session else None
    if s is None or s.expires_at < now():
        raise HTTPException(401, "Please sign in")
    return db.get(User, s.user_id)


def current_workspace(user: Annotated[User, Depends(current_user)], db: DB) -> Workspace:
    return db.get(Workspace, user.workspace_id)


Me = Annotated[User, Depends(current_user)]
WS = Annotated[Workspace, Depends(current_workspace)]


def own_project(project_id: str, ws: WS, db: DB) -> Project:
    p = db.get(Project, project_id)
    if p is None or p.workspace_id != ws.id:
        raise HTTPException(404, "Project not found")
    return p


Proj = Annotated[Project, Depends(own_project)]


async def same_origin(request: Request) -> None:
    """Reject state-changing requests that a browser sent from another site."""
    if request.method in ("GET", "HEAD", "OPTIONS") or request.url.path == "/api/billing/webhook":
        return
    origin = request.headers.get("origin")
    if origin and urlparse(origin).netloc not in (urlparse(get_settings().public_url).netloc, request.headers.get("host")):
        raise HTTPException(403, "Cross-site request refused")


def throttle(db: Session, key: str, limit: int = 10, minutes: int = 15) -> None:
    since = now() - timedelta(minutes=minutes)
    db.execute(delete(LoginAttempt).where(LoginAttempt.at < since))
    n = db.scalar(select(func.count()).select_from(LoginAttempt).where(LoginAttempt.key == key, LoginAttempt.at >= since))
    if n >= limit:
        raise HTTPException(429, "Too many attempts. Try again in a few minutes.")
