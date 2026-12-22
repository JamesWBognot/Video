"""Helpers every stage uses: provider calls with budget checks, fallbacks, bookkeeping and an audit trail."""
import logging
import tempfile
from collections.abc import Callable
from contextlib import contextmanager
from pathlib import Path

from sqlalchemy import select
from sqlalchemy.dialects.postgresql import insert
from sqlalchemy.orm import Session

from ..db import session_scope
from ..models import Asset, Channel, Event, Project, ProviderHealth, Scene, new_id, now
from ..providers.base import Capability, ContentRejected, Cost, MediaResult, ProviderError, TransientError
from ..providers.registry import INFO, Toolbox
from ..services import credits
from ..storage import storage

log = logging.getLogger("reelforge.pipeline")
STAGES = ("research", "script", "storyboard", "audio", "visuals", "edit", "qa", "export")


class Stop(Exception):
    """The project was cancelled or deleted while this job ran."""


def event(db: Session, project_id: str, stage: str, message: str, level: str = "info") -> None:
    db.add(Event(project_id=project_id, stage=stage, level=level, message=message[:1000]))


def say(project_id: str, stage: str, message: str, level: str = "info") -> None:
    with session_scope() as db:
        event(db, project_id, stage, message, level)


def note_health(workspace_id: str, provider: str, error: str | None) -> None:
    vals = {"last_error_at": now(), "last_error": error[:500]} if error else {"last_ok_at": now()}
    with session_scope() as db:
        db.execute(insert(ProviderHealth).values(workspace_id=workspace_id, provider=provider, **vals)
                   .on_conflict_do_update(index_elements=["workspace_id", "provider"], set_=vals))


class Run:
    """One stage's view of a project. Holds plain data, not an open transaction."""

    def __init__(self, project_id: str, job_id: str = ""):
        self.job_id = job_id
        with session_scope() as db:
            p = db.get(Project, project_id)
            if p is None or p.status == "cancelled":
                raise Stop
            self.project = p
            self.id, self.ws, self.settings = p.id, p.workspace_id, p.settings
            self.tools = Toolbox.load(db, p.workspace_id)
            ch = db.get(Channel, p.channel_id) if p.channel_id else None
            self.channel = {"name": ch.name, "niche": ch.niche, "guidelines": ch.guidelines} if ch else None

    def scenes(self) -> list[Scene]:
        with session_scope() as db:
            return list(db.scalars(select(Scene).where(Scene.project_id == self.id).order_by(Scene.idx)))

    def say(self, stage: str, message: str, level: str = "info") -> None:
        say(self.id, stage, message, level)

    @contextmanager
    def paid(self, provider: str, estimate: Cost):
        """Reserve the expected cost first; give the reservation back whatever happens."""
        with session_scope() as db:
            credits.reserve(db, self.id, estimate.usd, self.tools.uses_own_key(provider))
        try:
            yield
        finally:
            with session_scope() as db:
                credits.unreserve(db, self.id, estimate.usd)

    def book(self, provider: str, model: str, operation: str, cost: Cost, key: str | None = None) -> None:
        with session_scope() as db:
            credits.record(db, key=key or f"{self.job_id}:{new_id()}", workspace_id=self.ws, project_id=self.id, provider=provider, model=model,
                           operation=operation, cost=cost, own_key=self.tools.uses_own_key(provider))

    def call[T](self, stage: str, cap: Capability, operation: str, estimate: Callable[[object], Cost], fn: Callable[[object], T],
                cost_of: Callable[[T], tuple[Cost, str]], prefer: str | None = None, only: list[str] | None = None) -> tuple[str, T]:
        """Try providers in order. Bad keys and refusals move on to the next one; outages do too, once others exist."""
        ids = only if only is not None else self.tools.order(cap, prefer)
        if not ids:
            raise ProviderError(f"No provider is connected for {cap.replace('_', ' ')}. Add one in Settings > Integrations.")
        last: ProviderError | None = None
        transient: TransientError | None = None
        for pid in ids:
            client = self.tools.client(pid)
            try:
                with self.paid(pid, estimate(client)):
                    result = fn(client)
                    cost, model = cost_of(result)
                    self.book(pid, model, operation, cost)
            except ProviderError as e:
                last = e
                if isinstance(e, TransientError):
                    transient = e
                if not isinstance(e, ContentRejected):
                    note_health(self.ws, pid, str(e))
                more = pid != ids[-1]
                self.say(stage, f"{INFO[pid].name}: {e}{' Trying the next provider.' if more else ''}", "warn")
                continue
            note_health(self.ws, pid, None)
            return pid, result
        raise transient or last

    def think(self, stage: str, operation: str, fn, guess: float = 0.12):
        """A call to the reasoning model."""
        _, r = self.call(stage, "reasoning", operation, lambda c: Cost(guess, 0, "tokens"), fn, lambda r: (r.cost, r.model))
        return r

    def save(self, db: Session, res: MediaResult, kind: str, provider: str, *, scene_id: str | None = None, prompt: str | None = None,
             size: tuple[int | None, int | None] = (None, None), seconds: float | None = None, rejected: str | None = None) -> Asset:
        return save_asset(db, self.ws, self.id, res, kind, provider, scene_id=scene_id, prompt=prompt, size=size, seconds=seconds, rejected=rejected)


def save_asset(db: Session, ws: str, project_id: str | None, res: MediaResult, kind: str, provider: str, *, scene_id=None, prompt=None,
               size=(None, None), seconds=None, rejected=None) -> Asset:
    aid = new_id()
    key = f"{ws}/{project_id or 'library'}/{aid}{res.path.suffix}"
    storage().put(key, res.path, res.mime)
    a = Asset(id=aid, workspace_id=ws, project_id=project_id, scene_id=scene_id, kind=kind, provider=provider, model=res.model, storage_key=key,
              mime=res.mime, size_bytes=res.path.stat().st_size, width=size[0], height=size[1], seconds=seconds if seconds is not None else res.seconds,
              cost_usd=round(res.cost.usd, 6), prompt=prompt, license=res.license, rejected=rejected)
    db.add(a)
    return a


def asset_path(db: Session, asset_id: str) -> Path:
    return storage().local(db.get(Asset, asset_id).storage_key)


@contextmanager
def workdir():
    with tempfile.TemporaryDirectory(prefix="reelforge-") as d:
        yield Path(d)
