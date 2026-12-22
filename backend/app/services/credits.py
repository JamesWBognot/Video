"""Plans, credits and spend limits.

One credit is worth one US cent to the customer. Provider cost is charged at MARKUP times what it costs us, so
every credit sold keeps a margin no matter which provider or how many takes a video needs.
"""
import math
from dataclasses import dataclass
from decimal import Decimal

from sqlalchemy import func, select, update
from sqlalchemy.dialects.postgresql import insert
from sqlalchemy.orm import Session

from ..config import get_settings
from ..models import CreditEntry, Project, Usage, Workspace, now
from ..providers.base import Cost

MARKUP = 2.0
RENDER_CREDITS_PER_MINUTE = {"720p": 5, "1080p": 5, "1440p": 12, "2160p": 25}


@dataclass(frozen=True)
class Plan:
    id: str
    name: str
    price_usd: int
    credits: int  # per month (trial: once)
    max_seconds: int
    max_resolution: str
    channels: int
    concurrent: int


PLANS = {p.id: p for p in (
    Plan("trial", "Free trial", 0, 300, 60, "1080p", 1, 1),
    Plan("creator", "Creator", 29, 2900, 180, "1080p", 2, 2),
    Plan("studio", "Studio", 99, 11000, 600, "2160p", 10, 5),
    Plan("scale", "Scale", 299, 35000, 600, "2160p", 50, 15),
)}
TOPUP_CREDITS = 1000  # one US$10 pack


class LimitReached(Exception):
    """A budget or credit limit stops further paid work. The project pauses; nothing is lost."""


def to_credits(usd: float) -> int:
    return math.ceil(usd * 100 * MARKUP - 1e-9)


def move(db: Session, workspace_id: str, amount: int, kind: str, note: str = "", project_id: str | None = None) -> int:
    """Change the balance and write the ledger entry in one step. Refuses to go below zero."""
    bal = db.scalar(update(Workspace).where(Workspace.id == workspace_id, Workspace.credits + amount >= 0)
                    .values(credits=Workspace.credits + amount).returning(Workspace.credits))
    if bal is None:
        raise LimitReached("Not enough credits. Add credits or lower the quality setting to continue.")
    db.add(CreditEntry(workspace_id=workspace_id, project_id=project_id, kind=kind, amount=amount, balance_after=bal, note=note[:200]))
    return bal


def hold(db: Session, project: Project, credits: int) -> None:
    """Make sure at least `credits` are set aside for this project."""
    if not get_settings().billing_enabled or credits <= 0:
        return
    db.flush()  # refresh() would discard changes the caller has not written yet
    db.refresh(project, with_for_update=True)
    missing = credits - project.credits_held
    if missing > 0:
        move(db, project.workspace_id, -missing, "hold", f"Set aside for “{project.title[:120]}”", project.id)
        project.credits_held += missing


def settle(db: Session, project: Project) -> None:
    """Return whatever was set aside but not used."""
    db.flush()  # refresh() would discard changes the caller has not written yet
    db.refresh(project, with_for_update=True)
    project.reserved_usd = 0
    if project.credits_held > 0:
        move(db, project.workspace_id, project.credits_held, "release", f"Unused from “{project.title[:120]}”", project.id)
        project.credits_held = 0


def month_spend(db: Session, workspace_id: str) -> Decimal:
    start = now().replace(day=1, hour=0, minute=0, second=0, microsecond=0)
    return db.scalar(select(func.coalesce(func.sum(Usage.cost_usd), 0)).where(Usage.workspace_id == workspace_id, Usage.created_at >= start))


def reserve(db: Session, project_id: str, usd: float, own_key: bool) -> None:
    """Called before every paid provider call. Atomic, so parallel scenes cannot overshoot together."""
    if usd <= 0:
        return
    project = db.scalar(select(Project).where(Project.id == project_id).with_for_update())
    amount = Decimal(str(round(usd, 6)))
    if project.spent_usd + project.reserved_usd + amount > project.budget_usd:
        raise LimitReached(f"This video's budget of ${project.budget_usd} is used up (${project.spent_usd:.2f} spent). Raise it to continue.")
    ws = db.get(Workspace, project.workspace_id)
    if month_spend(db, ws.id) + project.reserved_usd + amount > ws.monthly_budget_usd:
        raise LimitReached(f"The workspace's monthly limit of ${ws.monthly_budget_usd} is reached. Raise it in Settings to continue.")
    if get_settings().billing_enabled and not own_key:
        need = to_credits(float(project.reserved_usd + amount))
        if project.credits_held < need:
            move(db, ws.id, -(need - project.credits_held), "hold", f"More for “{project.title[:120]}”", project.id)
            project.credits_held = need
    project.reserved_usd += amount


def unreserve(db: Session, project_id: str, usd: float) -> None:
    if usd > 0:
        db.execute(update(Project).where(Project.id == project_id)
                   .values(reserved_usd=func.greatest(0, Project.reserved_usd - Decimal(str(round(usd, 6))))))


def record(db: Session, *, key: str, workspace_id: str, project_id: str | None, provider: str, model: str, operation: str,
           cost: Cost, own_key: bool, credits: int | None = None) -> None:
    """Book one provider call. Recording the same key twice is a no-op."""
    amount = to_credits(cost.usd) if credits is None else credits
    if own_key and credits is None:
        amount = 0
    row = dict(key=key, workspace_id=workspace_id, project_id=project_id, provider=provider, model=model, operation=operation,
               quantity=cost.quantity, unit=cost.unit, cost_usd=Decimal(str(round(cost.usd, 6))), credits=amount, own_key=own_key, created_at=now())
    if not db.execute(insert(Usage).values(row).on_conflict_do_nothing(index_elements=["key"]).returning(Usage.id)).scalar():
        return
    if project_id:
        project = db.scalar(select(Project).where(Project.id == project_id).with_for_update())
        project.spent_usd += row["cost_usd"]
        if get_settings().billing_enabled and amount:
            if project.credits_held < amount:  # actual cost ran over the reservation: take what the balance allows
                extra = min(amount - project.credits_held, db.scalar(select(Workspace.credits).where(Workspace.id == workspace_id).with_for_update()))
                if extra > 0:
                    move(db, workspace_id, -extra, "hold", f"More for “{project.title[:120]}”", project_id)
                    project.credits_held += extra
            project.credits_held = max(0, project.credits_held - amount)
        project.credits_spent += amount
