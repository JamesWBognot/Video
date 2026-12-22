"""Database schema. Money is stored in USD (numeric); credits are integers."""
import uuid
from datetime import UTC, datetime
from decimal import Decimal

from sqlalchemy import (
    BigInteger,
    Boolean,
    DateTime,
    Float,
    ForeignKey,
    Index,
    Integer,
    Numeric,
    String,
    Text,
    text,
)
from sqlalchemy.dialects.postgresql import JSONB
from sqlalchemy.orm import Mapped, mapped_column, relationship

from .db import Base


def new_id() -> str:
    return uuid.uuid4().hex


def now() -> datetime:
    return datetime.now(UTC)


Money = Numeric(12, 6)
TS = DateTime(timezone=True)


class Stamped:
    created_at: Mapped[datetime] = mapped_column(TS, default=now)
    updated_at: Mapped[datetime] = mapped_column(TS, default=now, onupdate=now)


class User(Stamped, Base):
    __tablename__ = "users"
    id: Mapped[str] = mapped_column(String(32), primary_key=True, default=new_id)
    email: Mapped[str] = mapped_column(String(320), unique=True)
    name: Mapped[str] = mapped_column(String(120), default="")
    password_hash: Mapped[str] = mapped_column(String(255))
    workspace_id: Mapped[str] = mapped_column(ForeignKey("workspaces.id", ondelete="CASCADE"), index=True)
    workspace: Mapped["Workspace"] = relationship()


class AuthSession(Base):
    __tablename__ = "auth_sessions"
    token_hash: Mapped[str] = mapped_column(String(64), primary_key=True)
    user_id: Mapped[str] = mapped_column(ForeignKey("users.id", ondelete="CASCADE"), index=True)
    expires_at: Mapped[datetime] = mapped_column(TS)
    created_at: Mapped[datetime] = mapped_column(TS, default=now)


class LoginAttempt(Base):
    __tablename__ = "login_attempts"
    id: Mapped[int] = mapped_column(BigInteger, primary_key=True, autoincrement=True)
    key: Mapped[str] = mapped_column(String(320), index=True)
    at: Mapped[datetime] = mapped_column(TS, default=now)


class Workspace(Stamped, Base):
    __tablename__ = "workspaces"
    id: Mapped[str] = mapped_column(String(32), primary_key=True, default=new_id)
    name: Mapped[str] = mapped_column(String(120))
    plan: Mapped[str] = mapped_column(String(20), default="trial")
    plan_status: Mapped[str] = mapped_column(String(20), default="active")
    credits: Mapped[int] = mapped_column(Integer, default=0)
    stripe_customer_id: Mapped[str | None] = mapped_column(String(80), index=True)
    stripe_subscription_id: Mapped[str | None] = mapped_column(String(80))
    monthly_budget_usd: Mapped[Decimal] = mapped_column(Numeric(10, 2), default=200)
    # Default production preferences, merged under each new project's settings.
    defaults: Mapped[dict] = mapped_column(JSONB, default=dict)


class ProviderCredential(Stamped, Base):
    __tablename__ = "provider_credentials"
    __table_args__ = (Index("uq_credential", "workspace_id", "provider", unique=True),)
    id: Mapped[str] = mapped_column(String(32), primary_key=True, default=new_id)
    workspace_id: Mapped[str] = mapped_column(ForeignKey("workspaces.id", ondelete="CASCADE"))
    provider: Mapped[str] = mapped_column(String(40))
    secret: Mapped[str] = mapped_column(Text)  # encrypted
    hint: Mapped[str] = mapped_column(String(12), default="")


class ProviderHealth(Base):
    """Last real outcome per provider and workspace, so the UI never claims an untested integration works."""

    __tablename__ = "provider_health"
    workspace_id: Mapped[str] = mapped_column(ForeignKey("workspaces.id", ondelete="CASCADE"), primary_key=True)
    provider: Mapped[str] = mapped_column(String(40), primary_key=True)
    last_ok_at: Mapped[datetime | None] = mapped_column(TS)
    last_error_at: Mapped[datetime | None] = mapped_column(TS)
    last_error: Mapped[str | None] = mapped_column(Text)


class Project(Stamped, Base):
    __tablename__ = "projects"
    __table_args__ = (Index("ix_projects_ws_created", "workspace_id", "created_at"),)
    id: Mapped[str] = mapped_column(String(32), primary_key=True, default=new_id)
    workspace_id: Mapped[str] = mapped_column(ForeignKey("workspaces.id", ondelete="CASCADE"))
    channel_id: Mapped[str | None] = mapped_column(ForeignKey("channels.id", ondelete="SET NULL"), index=True)
    title: Mapped[str] = mapped_column(String(200))
    prompt: Mapped[str] = mapped_column(Text, default="")
    source_script: Mapped[str | None] = mapped_column(Text)
    settings: Mapped[dict] = mapped_column(JSONB, default=dict)
    # draft | running | review | paused | complete | failed | cancelled
    status: Mapped[str] = mapped_column(String(20), default="draft", index=True)
    stage: Mapped[str] = mapped_column(String(20), default="research")
    error: Mapped[str | None] = mapped_column(Text)
    research: Mapped[dict | None] = mapped_column(JSONB)
    script: Mapped[dict | None] = mapped_column(JSONB)
    style: Mapped[dict | None] = mapped_column(JSONB)
    edit: Mapped[dict] = mapped_column(JSONB, default=dict)
    qa: Mapped[dict | None] = mapped_column(JSONB)
    qa_round: Mapped[int] = mapped_column(Integer, default=0)
    budget_usd: Mapped[Decimal] = mapped_column(Numeric(10, 2), default=15)
    spent_usd: Mapped[Decimal] = mapped_column(Money, default=0)
    reserved_usd: Mapped[Decimal] = mapped_column(Money, default=0)  # cost of calls in flight
    credits_held: Mapped[int] = mapped_column(Integer, default=0)  # taken from the balance, not yet spent
    credits_spent: Mapped[int] = mapped_column(Integer, default=0)
    needs_render: Mapped[bool] = mapped_column(Boolean, default=False)  # edited since the last render
    music_asset_id: Mapped[str | None] = mapped_column(String(32))
    completed_at: Mapped[datetime | None] = mapped_column(TS)
    scenes: Mapped[list["Scene"]] = relationship(order_by="Scene.idx", cascade="all, delete-orphan", passive_deletes=True)


class Scene(Stamped, Base):
    __tablename__ = "scenes"
    __table_args__ = (Index("ix_scenes_project", "project_id", "idx"),)
    id: Mapped[str] = mapped_column(String(32), primary_key=True, default=new_id)
    project_id: Mapped[str] = mapped_column(ForeignKey("projects.id", ondelete="CASCADE"))
    idx: Mapped[int] = mapped_column(Integer)
    narration: Mapped[str] = mapped_column(Text, default="")
    visual_kind: Mapped[str] = mapped_column(String(12), default="motion")  # video | image | stock | motion | upload
    visual_prompt: Mapped[str] = mapped_column(Text, default="")
    camera: Mapped[str] = mapped_column(String(40), default="push_in")
    motion: Mapped[dict | None] = mapped_column(JSONB)  # motion-graphics spec: {template, ...}
    overlay: Mapped[str | None] = mapped_column(String(120))
    sfx: Mapped[str | None] = mapped_column(String(200))
    transition: Mapped[str] = mapped_column(String(20), default="cut")  # into the next scene
    lead: Mapped[float] = mapped_column(Float, default=0.12)
    pause_after: Mapped[float] = mapped_column(Float, default=0.3)
    clip_in: Mapped[float] = mapped_column(Float, default=0.0)
    status: Mapped[str] = mapped_column(String(20), default="planned")  # planned | working | ready | failed
    error: Mapped[str | None] = mapped_column(Text)
    note: Mapped[str | None] = mapped_column(Text)  # extra direction for the next generation
    voice_asset_id: Mapped[str | None] = mapped_column(String(32))
    visual_asset_id: Mapped[str | None] = mapped_column(String(32))
    sfx_asset_id: Mapped[str | None] = mapped_column(String(32))
    voice_key: Mapped[str | None] = mapped_column(String(64))  # hash of what the narration was made from
    voice_seconds: Mapped[float | None] = mapped_column(Float)
    words: Mapped[list | None] = mapped_column(JSONB)  # [{w, s, e}]
    review: Mapped[dict | None] = mapped_column(JSONB)


class Asset(Base):
    __tablename__ = "assets"
    __table_args__ = (Index("ix_assets_ws_created", "workspace_id", "created_at"),)
    id: Mapped[str] = mapped_column(String(32), primary_key=True, default=new_id)
    workspace_id: Mapped[str] = mapped_column(ForeignKey("workspaces.id", ondelete="CASCADE"))
    project_id: Mapped[str | None] = mapped_column(ForeignKey("projects.id", ondelete="CASCADE"), index=True)
    scene_id: Mapped[str | None] = mapped_column(String(32), index=True)
    kind: Mapped[str] = mapped_column(String(16))  # video | image | voice | music | sfx | render | poster | captions | bundle
    provider: Mapped[str] = mapped_column(String(40))
    model: Mapped[str] = mapped_column(String(80), default="")
    storage_key: Mapped[str] = mapped_column(String(300))
    mime: Mapped[str] = mapped_column(String(80))
    size_bytes: Mapped[int] = mapped_column(BigInteger, default=0)
    width: Mapped[int | None] = mapped_column(Integer)
    height: Mapped[int | None] = mapped_column(Integer)
    seconds: Mapped[float | None] = mapped_column(Float)
    cost_usd: Mapped[Decimal] = mapped_column(Money, default=0)
    prompt: Mapped[str | None] = mapped_column(Text)
    license: Mapped[dict | None] = mapped_column(JSONB)
    rejected: Mapped[str | None] = mapped_column(Text)  # reason, when automatic checks refused it
    created_at: Mapped[datetime] = mapped_column(TS, default=now)


class Export(Stamped, Base):
    __tablename__ = "exports"
    id: Mapped[str] = mapped_column(String(32), primary_key=True, default=new_id)
    project_id: Mapped[str] = mapped_column(ForeignKey("projects.id", ondelete="CASCADE"), index=True)
    aspect: Mapped[str] = mapped_column(String(8))
    resolution: Mapped[str] = mapped_column(String(8))
    status: Mapped[str] = mapped_column(String(12), default="queued")  # queued | rendering | ready | failed
    is_master: Mapped[bool] = mapped_column(Boolean, default=False)
    progress: Mapped[float] = mapped_column(Float, default=0)
    error: Mapped[str | None] = mapped_column(Text)
    video_asset_id: Mapped[str | None] = mapped_column(String(32))
    poster_asset_id: Mapped[str | None] = mapped_column(String(32))
    srt_asset_id: Mapped[str | None] = mapped_column(String(32))
    seconds: Mapped[float | None] = mapped_column(Float)


class Job(Stamped, Base):
    __tablename__ = "jobs"
    __table_args__ = (
        Index("ix_jobs_claim", "lane", "status", "run_at"),
        Index("uq_jobs_active", "dedupe_key", unique=True, postgresql_where=text("status in ('queued','running')")),
    )
    id: Mapped[str] = mapped_column(String(32), primary_key=True, default=new_id)
    kind: Mapped[str] = mapped_column(String(40))
    lane: Mapped[str] = mapped_column(String(12), default="generate")  # generate (network) | render (CPU)
    dedupe_key: Mapped[str] = mapped_column(String(160))
    project_id: Mapped[str | None] = mapped_column(ForeignKey("projects.id", ondelete="CASCADE"), index=True)
    payload: Mapped[dict] = mapped_column(JSONB, default=dict)
    status: Mapped[str] = mapped_column(String(12), default="queued")  # queued | running | done | failed | cancelled
    priority: Mapped[int] = mapped_column(Integer, default=100)
    attempts: Mapped[int] = mapped_column(Integer, default=0)
    max_attempts: Mapped[int] = mapped_column(Integer, default=4)
    run_at: Mapped[datetime] = mapped_column(TS, default=now)
    lease_until: Mapped[datetime | None] = mapped_column(TS)
    worker: Mapped[str | None] = mapped_column(String(80))
    error: Mapped[str | None] = mapped_column(Text)


class Event(Base):
    __tablename__ = "events"
    id: Mapped[int] = mapped_column(BigInteger, primary_key=True, autoincrement=True)
    project_id: Mapped[str] = mapped_column(ForeignKey("projects.id", ondelete="CASCADE"), index=True)
    stage: Mapped[str] = mapped_column(String(20))
    level: Mapped[str] = mapped_column(String(8), default="info")  # info | warn | error
    message: Mapped[str] = mapped_column(Text)
    created_at: Mapped[datetime] = mapped_column(TS, default=now)


class Usage(Base):
    """One billable provider call. `key` makes recording idempotent across retries."""

    __tablename__ = "usage"
    __table_args__ = (Index("ix_usage_ws_created", "workspace_id", "created_at"),)
    id: Mapped[int] = mapped_column(BigInteger, primary_key=True, autoincrement=True)
    key: Mapped[str] = mapped_column(String(160), unique=True)
    workspace_id: Mapped[str] = mapped_column(ForeignKey("workspaces.id", ondelete="CASCADE"))
    project_id: Mapped[str | None] = mapped_column(ForeignKey("projects.id", ondelete="SET NULL"), index=True)
    provider: Mapped[str] = mapped_column(String(40))
    model: Mapped[str] = mapped_column(String(80), default="")
    operation: Mapped[str] = mapped_column(String(40))
    quantity: Mapped[float] = mapped_column(Float, default=0)
    unit: Mapped[str] = mapped_column(String(20), default="")
    cost_usd: Mapped[Decimal] = mapped_column(Money, default=0)
    credits: Mapped[int] = mapped_column(Integer, default=0)
    own_key: Mapped[bool] = mapped_column(Boolean, default=False)  # paid directly by the customer's own account
    created_at: Mapped[datetime] = mapped_column(TS, default=now)


class CreditEntry(Base):
    __tablename__ = "credit_ledger"
    id: Mapped[int] = mapped_column(BigInteger, primary_key=True, autoincrement=True)
    workspace_id: Mapped[str] = mapped_column(ForeignKey("workspaces.id", ondelete="CASCADE"), index=True)
    project_id: Mapped[str | None] = mapped_column(ForeignKey("projects.id", ondelete="SET NULL"))
    kind: Mapped[str] = mapped_column(String(16))  # grant | purchase | hold | release
    amount: Mapped[int] = mapped_column(Integer)
    balance_after: Mapped[int] = mapped_column(Integer)
    note: Mapped[str] = mapped_column(String(200), default="")
    created_at: Mapped[datetime] = mapped_column(TS, default=now)


class StripeEvent(Base):
    __tablename__ = "stripe_events"
    id: Mapped[str] = mapped_column(String(80), primary_key=True)
    type: Mapped[str] = mapped_column(String(80))
    created_at: Mapped[datetime] = mapped_column(TS, default=now)


class Channel(Stamped, Base):
    __tablename__ = "channels"
    id: Mapped[str] = mapped_column(String(32), primary_key=True, default=new_id)
    workspace_id: Mapped[str] = mapped_column(ForeignKey("workspaces.id", ondelete="CASCADE"), index=True)
    name: Mapped[str] = mapped_column(String(120))
    niche: Mapped[str] = mapped_column(Text)
    guidelines: Mapped[str] = mapped_column(Text, default="")
    settings: Mapped[dict] = mapped_column(JSONB, default=dict)
    # Weekdays (0 = Monday) and local publish time; production starts lead_hours earlier.
    weekdays: Mapped[list] = mapped_column(JSONB, default=list)
    publish_time: Mapped[str] = mapped_column(String(5), default="17:00")
    timezone: Mapped[str] = mapped_column(String(64), default="UTC")
    lead_hours: Mapped[int] = mapped_column(Integer, default=24)
    active: Mapped[bool] = mapped_column(Boolean, default=False)
    require_approval: Mapped[bool] = mapped_column(Boolean, default=True)
    connection_id: Mapped[str | None] = mapped_column(ForeignKey("publish_connections.id", ondelete="SET NULL"))
    privacy: Mapped[str] = mapped_column(String(12), default="private")
    next_slot_at: Mapped[datetime | None] = mapped_column(TS)
    last_error: Mapped[str | None] = mapped_column(Text)


class ChannelTopic(Base):
    __tablename__ = "channel_topics"
    id: Mapped[str] = mapped_column(String(32), primary_key=True, default=new_id)
    channel_id: Mapped[str] = mapped_column(ForeignKey("channels.id", ondelete="CASCADE"), index=True)
    title: Mapped[str] = mapped_column(String(200))
    angle: Mapped[str] = mapped_column(Text, default="")
    script: Mapped[str | None] = mapped_column(Text)
    source: Mapped[str] = mapped_column(String(10), default="user")  # user | ai
    position: Mapped[int] = mapped_column(Integer, default=0)
    used_project_id: Mapped[str | None] = mapped_column(String(32))
    created_at: Mapped[datetime] = mapped_column(TS, default=now)


class PublishConnection(Stamped, Base):
    __tablename__ = "publish_connections"
    id: Mapped[str] = mapped_column(String(32), primary_key=True, default=new_id)
    workspace_id: Mapped[str] = mapped_column(ForeignKey("workspaces.id", ondelete="CASCADE"), index=True)
    platform: Mapped[str] = mapped_column(String(20))
    account_id: Mapped[str] = mapped_column(String(120))
    account_name: Mapped[str] = mapped_column(String(200))
    secret: Mapped[str] = mapped_column(Text)  # encrypted token bundle


class Publication(Stamped, Base):
    __tablename__ = "publications"
    id: Mapped[str] = mapped_column(String(32), primary_key=True, default=new_id)
    workspace_id: Mapped[str] = mapped_column(ForeignKey("workspaces.id", ondelete="CASCADE"), index=True)
    project_id: Mapped[str] = mapped_column(ForeignKey("projects.id", ondelete="CASCADE"), index=True)
    channel_id: Mapped[str | None] = mapped_column(ForeignKey("channels.id", ondelete="SET NULL"))
    connection_id: Mapped[str | None] = mapped_column(ForeignKey("publish_connections.id", ondelete="SET NULL"))
    export_id: Mapped[str | None] = mapped_column(String(32))
    title: Mapped[str] = mapped_column(String(100))
    description: Mapped[str] = mapped_column(Text, default="")
    tags: Mapped[list] = mapped_column(JSONB, default=list)
    privacy: Mapped[str] = mapped_column(String(12), default="private")
    # awaiting_approval | approved | publishing | published | rejected | failed
    status: Mapped[str] = mapped_column(String(20), default="awaiting_approval", index=True)
    scheduled_for: Mapped[datetime | None] = mapped_column(TS)
    approved_by: Mapped[str | None] = mapped_column(String(32))
    approved_at: Mapped[datetime | None] = mapped_column(TS)
    external_id: Mapped[str | None] = mapped_column(String(120))
    external_url: Mapped[str | None] = mapped_column(String(300))
    upload_state: Mapped[dict | None] = mapped_column(JSONB)
    error: Mapped[str | None] = mapped_column(Text)
