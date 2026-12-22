from concurrent.futures import ThreadPoolExecutor
from datetime import timedelta

import pytest

from app import queue
from app.db import session_scope
from app.models import CreditEntry, Job, Project, Workspace, now
from app.pipeline import director
from app.providers.base import Cost
from app.services import credits


def _add(n=1, **kw):
    with session_scope() as db:
        return [queue.enqueue(db, "stage.audio", key=str(i), **kw) for i in range(n)]


def _claim(worker="w1"):
    with session_scope() as db:
        return queue.claim(db, "generate", worker)


def test_parallel_workers_never_claim_the_same_job():
    _add(30)
    with ThreadPoolExecutor(10) as pool:
        got = [j.id for j in pool.map(lambda i: _claim(f"w{i}"), range(30)) if j]
    assert len(got) == len(set(got)) == 30


def test_duplicate_jobs_are_ignored_until_the_first_ends():
    assert _add() == [True] and _add() == [False]
    j = _claim()
    assert _add() == [False]
    with session_scope() as db:
        queue.finish(db, j)
    assert _add() == [True]


def test_defer_keeps_payload_and_costs_no_attempt():
    _add(max_attempts=1)
    j = _claim()
    with session_scope() as db:
        queue.defer(db, j, queue.Defer(0, {"task": "abc"}))
    again = _claim()
    assert again.payload == {"task": "abc"} and again.attempts == 1


def test_failures_back_off_then_stop():
    _add(max_attempts=2)
    j = _claim()
    with session_scope() as db:
        assert queue.fail(db, j, "boom", retry=True)
    assert _claim() is None  # waiting out the backoff
    with session_scope() as db:
        db.get(Job, j.id).run_at = now()
    j = _claim()
    with session_scope() as db:
        assert not queue.fail(db, j, "boom", retry=True)
        assert db.get(Job, j.id).status == "failed"


def test_jobs_of_a_dead_worker_return_and_its_late_result_is_ignored():
    _add()
    old = _claim("dead")
    with session_scope() as db:
        db.get(Job, old.id).lease_until = now() - timedelta(seconds=1)
        assert queue.reap(db) == 1
    new = _claim("alive")
    with session_scope() as db:
        queue.finish(db, old)
    with session_scope() as db:
        assert db.get(Job, new.id).status == "running"


# ---- money ----------------------------------------------------------------------------------------------------------
def test_budget_blocks_parallel_overspend(project):
    """Ten scenes reserve US$1 at once against a US$5 budget: five get through."""
    def go(_):
        try:
            with session_scope() as db:
                credits.reserve(db, project, 1.0, own_key=True)
            return True
        except credits.LimitReached:
            return False
    with ThreadPoolExecutor(10) as pool:
        assert sum(pool.map(go, range(10))) == 5


def test_monthly_limit(project, ws):
    with session_scope() as db:
        db.get(Workspace, ws).monthly_budget_usd = 2
        credits.record(db, key="a", workspace_id=ws, project_id=None, provider="gemini", model="m", operation="video", cost=Cost(1.5, 1, "s"), own_key=True)
    with pytest.raises(credits.LimitReached, match="monthly"), session_scope() as db:
        credits.reserve(db, project, 0.6, own_key=True)


def test_credit_life_cycle_balances(project, ws, settings):
    settings(billing_enabled=True)
    with session_scope() as db:
        p = db.get(Project, project)
        credits.hold(db, p, 100)
        assert db.get(Workspace, ws).credits == 200
    with session_scope() as db:
        for _ in range(2):  # a retry records the same key again
            credits.record(db, key="clip-1", workspace_id=ws, project_id=project, provider="gemini", model="m", operation="video", cost=Cost(0.25, 4, "s"), own_key=False)
    with session_scope() as db:
        credits.settle(db, db.get(Project, project))
    with session_scope() as db:
        p, w = db.get(Project, project), db.get(Workspace, ws)
        assert (p.credits_spent, p.credits_held, w.credits) == (50, 0, 250)  # US$0.25 at 2x markup
        assert sum(e.amount for e in db.query(CreditEntry).filter_by(workspace_id=ws)) == w.credits


def test_balance_never_goes_negative(ws, settings):
    settings(billing_enabled=True)

    def take(_):
        try:
            with session_scope() as db:
                credits.move(db, ws, -100, "hold")
            return 1
        except credits.LimitReached:
            return 0
    with ThreadPoolExecutor(8) as pool:
        assert sum(pool.map(take, range(8))) == 3


def test_own_keys_cost_no_credits(project, ws, settings):
    settings(billing_enabled=True)
    with session_scope() as db:
        credits.record(db, key="x", workspace_id=ws, project_id=project, provider="gemini", model="m", operation="video", cost=Cost(3, 1, "s"), own_key=True)
    with session_scope() as db:
        assert db.get(Workspace, ws).credits == 300 and float(db.get(Project, project).spent_usd) == 3


@pytest.mark.parametrize(("change", "status"), [(director.cancel, "cancelled"), (director._complete, "complete")])
def test_settling_keeps_the_new_status(project, change, status):
    """Regression: refreshing the row while settling used to discard the status change."""
    with session_scope() as db:
        change(db, db.get(Project, project))
    with session_scope() as db:
        assert db.get(Project, project).status == status
