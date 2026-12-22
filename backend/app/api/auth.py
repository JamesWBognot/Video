from datetime import timedelta

from fastapi import APIRouter, HTTPException, Request, Response
from pydantic import BaseModel, EmailStr, Field
from sqlalchemy import func, select

from ..config import get_settings
from ..db import session_scope
from ..models import AuthSession, LoginAttempt, User, Workspace, new_id, now
from ..security import hash_password, hash_token, new_token, verify_password
from ..services import credits
from .deps import COOKIE, DB, WS, Me, throttle

router = APIRouter(prefix="/api/auth", tags=["auth"])


class Signup(BaseModel):
    email: EmailStr
    password: str = Field(min_length=10, max_length=200)
    name: str = Field("", max_length=120)


class Login(BaseModel):
    email: EmailStr
    password: str = Field(max_length=200)


def _open(db, user: User, response: Response) -> None:
    token, digest = new_token()
    s = get_settings()
    db.add(AuthSession(token_hash=digest, user_id=user.id, expires_at=now() + timedelta(days=s.session_days)))
    response.set_cookie(COOKIE, token, max_age=s.session_days * 86400, httponly=True, samesite="lax", secure=s.public_url.startswith("https"), path="/")


def create_account(db, email: str, password: str, name: str = "") -> User:
    s = get_settings()
    ws = Workspace(id=new_id(), name=name or email.split("@")[0], monthly_budget_usd=s.default_monthly_budget_usd)
    db.add(ws)
    db.flush()
    credits.move(db, ws.id, credits.PLANS["trial"].credits, "grant", "Free trial")
    user = User(id=new_id(), email=email.lower(), name=name, password_hash=hash_password(password), workspace_id=ws.id)
    db.add(user)
    db.flush()
    return user


@router.post("/signup")
def signup(body: Signup, request: Request, response: Response, db: DB):
    if not get_settings().allow_signup and db.scalar(select(func.count()).select_from(User)):
        raise HTTPException(403, "Sign-up is closed on this installation")
    ip = f"signup:{request.client.host if request.client else ''}"
    throttle(db, ip, limit=20, minutes=60)
    db.add(LoginAttempt(key=ip))
    if db.scalar(select(User).where(User.email == body.email.lower())):
        raise HTTPException(409, "An account with this email already exists")
    _open(db, create_account(db, body.email, body.password, body.name), response)
    return {"ok": True}


@router.post("/login")
def login(body: Login, response: Response, db: DB):
    key = f"login:{body.email.lower()}"
    throttle(db, key)
    user = db.scalar(select(User).where(User.email == body.email.lower()))
    if not verify_password(user.password_hash if user else None, body.password):
        with session_scope() as own:  # must survive the rollback the error causes
            own.add(LoginAttempt(key=key))
        raise HTTPException(401, "Wrong email or password")
    _open(db, user, response)
    return {"ok": True}


@router.post("/logout")
def logout(request: Request, response: Response, db: DB):
    if (token := request.cookies.get(COOKIE)) and (s := db.get(AuthSession, hash_token(token))):
        db.delete(s)
    response.delete_cookie(COOKIE, path="/")
    return {"ok": True}


@router.get("/me")
def me(user: Me, ws: WS):
    return {"email": user.email, "name": user.name, "workspace": {"id": ws.id, "name": ws.name, "plan": ws.plan, "credits": ws.credits,
            "monthly_budget_usd": float(ws.monthly_budget_usd), "defaults": ws.defaults}, "billing_enabled": get_settings().billing_enabled}
