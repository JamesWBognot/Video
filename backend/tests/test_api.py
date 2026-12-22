import hashlib
import hmac
import json
import time

import pytest
from conftest import signup
from fastapi.testclient import TestClient

from app.db import session_scope
from app.main import app
from app.models import Job, ProviderCredential, Workspace

SCRIPT = {"script": "One line here.\n\nAnother line.", "settings": {"source": "script", "seconds": 15, "visual_mix": "motion"}}


@pytest.fixture(autouse=True)
def _voice(monkeypatch):
    monkeypatch.setattr("app.providers.local_voice.installed", lambda: True)


def test_everything_needs_a_session():
    c = TestClient(app)
    public = {"/api/auth/signup", "/api/auth/login", "/api/auth/logout", "/api/billing/webhook", "/api/health"}
    for path, ops in app.openapi()["paths"].items():
        for method in ops:
            if path in public:
                continue
            url = path.replace("{", "").replace("}", "")
            assert c.request(method, url, json={}).status_code == 401, f"{method} {path}"


def test_login_is_throttled_and_does_not_reveal_accounts(client):
    c = TestClient(app)
    a = c.post("/api/auth/login", json={"email": "a@example.com", "password": "wrong"})
    b = c.post("/api/auth/login", json={"email": "nobody@example.com", "password": "wrong"})
    assert (a.status_code, a.json()) == (b.status_code, b.json()) == (401, {"detail": "Wrong email or password"})
    for _ in range(10):
        r = c.post("/api/auth/login", json={"email": "a@example.com", "password": "wrong"})
    assert r.status_code == 429


def test_session_cookie_and_logout(client):
    cookie = next(c for c in client.cookies.jar if c.name == "rf_session")
    assert cookie.has_nonstandard_attr("HttpOnly")
    token = cookie.value
    client.post("/api/auth/logout")
    assert TestClient(app, cookies={"rf_session": token}).get("/api/auth/me").status_code == 401


def test_other_sites_cannot_post(client):
    assert client.post("/api/projects", json=SCRIPT, headers={"origin": "https://evil.example"}).status_code == 403
    assert client.post("/api/projects", json=SCRIPT, headers={"origin": "http://localhost:3000"}).status_code == 201


def test_workspaces_are_isolated(client):
    pid = client.post("/api/projects", json=SCRIPT).json()["id"]
    ch = client.post("/api/channels", json={"name": "A", "niche": "cars"}).json()["id"]
    other = signup("b@example.com")
    for method, url in [("GET", f"/projects/{pid}"), ("DELETE", f"/projects/{pid}"), ("POST", f"/projects/{pid}/cancel"), ("GET", f"/projects/{pid}/bundle"),
                        ("GET", f"/channels/{ch}"), ("DELETE", f"/channels/{ch}"), ("POST", f"/channels/{ch}/produce")]:
        assert other.request(method, f"/api{url}").status_code == 404, url
    assert other.get("/api/projects").json()["total"] == 0


def test_provider_keys_are_encrypted_and_never_returned(client):
    client.put("/api/integrations/gemini", json={"key": "secret-gemini-key-1234"})
    r = client.get("/api/integrations")
    g = next(i for i in r.json()["items"] if i["id"] == "gemini")
    assert (g["state"], g["hint"], g["source"]) == ("unverified", "…1234", "own")
    assert "secret-gemini" not in r.text
    with session_scope() as db:
        assert "secret-gemini" not in db.query(ProviderCredential).one().secret


def test_unconnected_providers_are_not_claimed(client):
    states = {i["id"]: i["state"] for i in client.get("/api/integrations").json()["items"]}
    assert {states[k] for k in ("claude", "gemini", "kling", "fal", "elevenlabs", "pexels")} == {"off"}


def test_idea_without_claude_is_refused_clearly(client):
    r = client.post("/api/projects", json={"prompt": "History of Formula 1", "settings": {"source": "idea"}})
    assert r.status_code == 409 and "Claude" in r.json()["detail"]
    assert client.get("/api/projects").json()["total"] == 0


def test_bad_script_is_a_clear_error(client):
    r = client.post("/api/projects", json={**SCRIPT, "script": "@boom x\nHi"})
    assert r.status_code == 422 and "@boom" in str(r.json()["detail"])


def test_plan_limits(client, settings):
    settings(billing_enabled=True)
    big = {**SCRIPT, "settings": {**SCRIPT["settings"], "resolution": "2160p"}}
    assert "1080p" in client.post("/api/projects", json=big).json()["detail"]
    assert client.post("/api/projects", json=SCRIPT).status_code == 201
    assert client.post("/api/projects", json=SCRIPT).status_code == 409  # one at a time on the trial


def test_channel_validation_and_schedule(client):
    body = {"name": "Pit Wall", "niche": "Formula 1", "weekdays": [4, 0, 2, 0], "active": True, "timezone": "Europe/London"}
    c = client.post("/api/channels", json=body).json()
    assert c["weekdays"] == [0, 2, 4] and c["next_slot_at"] and c["require_approval"] is True
    assert client.post("/api/channels", json={**body, "timezone": "Mars/Base"}).status_code == 422
    assert client.post("/api/channels", json={**body, "weekdays": []}).status_code == 422
    assert len(client.get(f"/api/channels/{c['id']}").json()["upcoming"]) == 5


# ---- Stripe -----------------------------------------------------------------------------------------------------------
def _hook(event, secret="whsec_test"):
    payload, t = json.dumps(event), int(time.time())
    sig = hmac.new(secret.encode(), f"{t}.{payload}".encode(), hashlib.sha256).hexdigest()
    return TestClient(app).post("/api/billing/webhook", content=payload, headers={"stripe-signature": f"t={t},v1={sig}"})


def _event(eid, kind, obj):
    return {"id": eid, "object": "event", "type": kind, "api_version": "2025-01-01", "created": 1, "livemode": False, "pending_webhooks": 0, "request": None, "data": {"object": obj}}


def _balance(ws):
    with session_scope() as db:
        w = db.get(Workspace, ws)
        return w.plan, w.credits


def test_stripe_webhook(ws, settings):
    settings(stripe_webhook_secret="whsec_test", stripe_price_creator="price_c", stripe_price_studio="price_s")
    invoice = {"object": "invoice", "customer": "cus_1", "amount_paid": 2900, "billing_reason": "subscription_create",
               "parent": {"subscription_details": {"metadata": {"workspace_id": ws}}}, "lines": {"data": [{"pricing": {"price_details": {"price": "price_c"}}}]}}
    first = _event("evt_1", "invoice.paid", invoice)
    assert _hook(first, "whsec_wrong").status_code == 400
    assert _balance(ws) == ("trial", 300)
    assert _hook(first).status_code == 200
    assert _hook(first).status_code == 200  # redelivered: no second grant
    assert _balance(ws) == ("creator", 3200)
    _hook(_event("evt_2", "invoice.paid", {**invoice, "amount_paid": 0}))
    assert _balance(ws) == ("creator", 3200)
    _hook(_event("evt_3", "checkout.session.completed", {"mode": "payment", "payment_status": "unpaid", "metadata": {"workspace_id": ws, "item": "topup"}}))
    assert _balance(ws)[1] == 3200
    _hook(_event("evt_4", "checkout.session.completed", {"mode": "payment", "payment_status": "paid", "metadata": {"workspace_id": ws, "item": "topup"}}))
    assert _balance(ws)[1] == 4200
    _hook(_event("evt_5", "customer.subscription.deleted", {"customer": "cus_1", "metadata": {}}))
    assert _balance(ws) == ("trial", 4200)


def test_deleting_a_project_removes_its_jobs(client):
    pid = client.post("/api/projects", json=SCRIPT).json()["id"]
    assert client.delete(f"/api/projects/{pid}").status_code == 200
    with session_scope() as db:
        assert not db.query(Job).filter(Job.status.in_(("queued", "running"))).count()
