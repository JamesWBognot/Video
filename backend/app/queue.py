"""A durable job queue in PostgreSQL.

Jobs are written in the same transaction as the state change that needs them, claimed with SKIP LOCKED, and
protected by a lease that a live worker keeps renewing. A crashed worker's jobs are picked up again.
"""
import random
from datetime import timedelta

from sqlalchemy import func, or_, select, text, update
from sqlalchemy.dialects.postgresql import insert
from sqlalchemy.orm import Session

from .models import Job, new_id, now

LEASE = timedelta(seconds=90)


class Defer(Exception):
    """Run again later without using up an attempt (waiting on a provider, not failing)."""

    def __init__(self, seconds: float, payload: dict | None = None):
        super().__init__("deferred")
        self.seconds, self.payload = seconds, payload


def enqueue(db: Session, kind: str, *, project_id: str | None = None, payload: dict | None = None, lane: str = "generate",
            key: str | None = None, delay: float = 0, priority: int = 100, max_attempts: int = 4) -> bool:
    """Add a job unless an identical one is already queued or running. Returns whether it was added."""
    row = dict(id=new_id(), kind=kind, lane=lane, project_id=project_id, payload=payload or {}, priority=priority,
               dedupe_key=f"{kind}:{key or project_id or new_id()}", run_at=now() + timedelta(seconds=delay), status="queued",
               attempts=0, max_attempts=max_attempts, created_at=now(), updated_at=now())
    stmt = insert(Job).values(row).on_conflict_do_nothing(index_elements=["dedupe_key"], index_where=text("status in ('queued','running')"))
    return bool(db.execute(stmt.returning(Job.id)).scalar())


def claim(db: Session, lane: str, worker: str) -> Job | None:
    job = db.scalar(select(Job).where(Job.lane == lane, Job.status == "queued", Job.run_at <= now())
                    .order_by(Job.priority, Job.run_at).limit(1).with_for_update(skip_locked=True))
    if job:
        job.status, job.worker, job.lease_until = "running", worker, now() + LEASE
        job.attempts += 1
    return job


def renew(db: Session, ids: list[str], worker: str) -> None:
    if ids:
        db.execute(update(Job).where(Job.id.in_(ids), Job.worker == worker, Job.status == "running").values(lease_until=now() + LEASE))


def _own(db: Session, job: Job) -> Job | None:
    """The row, if this worker still holds it (it may have been cancelled or reclaimed meanwhile)."""
    row = db.scalar(select(Job).where(Job.id == job.id).with_for_update())
    return row if row and row.status == "running" and row.worker == job.worker else None


def finish(db: Session, job: Job) -> None:
    if row := _own(db, job):
        row.status, row.error, row.lease_until = "done", None, None


def defer(db: Session, job: Job, d: Defer) -> None:
    if row := _own(db, job):
        row.status, row.lease_until = "queued", None
        row.attempts -= 1
        row.run_at = now() + timedelta(seconds=d.seconds)
        if d.payload is not None:
            row.payload = d.payload


def fail(db: Session, job: Job, message: str, *, retry: bool, wait: float | None = None) -> bool:
    """Returns True if the job will be tried again."""
    row = _own(db, job)
    if not row:
        return True
    row.error, row.lease_until = message[:2000], None
    if retry and row.attempts < row.max_attempts:
        backoff = min(300, 5 * 3 ** (row.attempts - 1)) * random.uniform(0.8, 1.3)
        row.status, row.run_at = "queued", now() + timedelta(seconds=max(wait or 0, backoff))
        return True
    row.status = "failed"
    return False


def reap(db: Session) -> int:
    """Requeue jobs whose worker stopped renewing its lease."""
    r = db.execute(update(Job).where(Job.status == "running", or_(Job.lease_until < now(), Job.lease_until.is_(None)))
                   .values(status="queued", run_at=now(), worker=None))
    return r.rowcount


def cancel_project(db: Session, project_id: str) -> None:
    db.execute(update(Job).where(Job.project_id == project_id, Job.status.in_(("queued", "running"))).values(status="cancelled"))


def active(db: Session, project_id: str, kind: str | None = None) -> int:
    q = select(func.count()).select_from(Job).where(Job.project_id == project_id, Job.status.in_(("queued", "running")))
    return db.scalar(q.where(Job.kind == kind) if kind else q)
