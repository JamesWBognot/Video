import os
import tempfile
from pathlib import Path

_dir = tempfile.mkdtemp(prefix="reelforge-tests-")
os.environ.update({
    "RF_ENV": "test", "RF_DATA_DIR": _dir, "RF_DISABLE_WIKIMEDIA": "1",
    "RF_DATABASE_URL": os.environ.get("RF_TEST_DATABASE_URL", "postgresql+psycopg://reelforge:reelforge@localhost:5432/reelforge_test"),
    **{f"RF_{k}_API_KEY": "" for k in ("ANTHROPIC", "GEMINI", "KLING", "FAL", "ELEVENLABS", "PEXELS")},
})

import pytest  # noqa: E402
from fastapi.testclient import TestClient  # noqa: E402
from sqlalchemy import text  # noqa: E402

from app.config import get_settings  # noqa: E402
from app.db import Base, engine, session_scope  # noqa: E402
from app.main import app  # noqa: E402
from app.models import Project, User  # noqa: E402

FIXTURES = Path(_dir)


@pytest.fixture(scope="session", autouse=True)
def _schema():
    assert "test" in get_settings().database_url.rsplit("/", 1)[1], "tests erase the database; use one with 'test' in its name"
    Base.metadata.drop_all(engine())
    Base.metadata.create_all(engine())


@pytest.fixture(autouse=True)
def _clean():
    names = ", ".join(t.name for t in Base.metadata.sorted_tables)
    with engine().begin() as c:
        c.execute(text(f"TRUNCATE {names} RESTART IDENTITY CASCADE"))


@pytest.fixture
def settings(monkeypatch):
    """Change settings for one test: settings(billing_enabled=True)."""
    def change(**kw):
        for k, v in kw.items():
            monkeypatch.setattr(get_settings(), k, v)
    return change


def signup(email="a@example.com") -> TestClient:
    c = TestClient(app)
    assert c.post("/api/auth/signup", json={"email": email, "password": "long-password-1", "name": "Studio"}).status_code == 200
    return c


@pytest.fixture
def client() -> TestClient:
    return signup()


@pytest.fixture
def ws(client) -> str:
    return client.get("/api/auth/me").json()["workspace"]["id"]


@pytest.fixture
def project(ws) -> str:
    with session_scope() as db:
        p = Project(workspace_id=ws, title="Test film", settings={"source": "script", "aspect": "9:16", "seconds": 30, "platform": "shorts", "style": "cinematic", "resolution": "720p"},
                    status="running", stage="audio", budget_usd=5)
        db.add(p)
        db.flush()
        return p.id


def user_id(email="a@example.com") -> str:
    with session_scope() as db:
        return db.query(User).filter_by(email=email).one().id
