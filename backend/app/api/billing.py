"""Stripe Checkout, the customer portal and webhooks. Credits are only ever granted by a verified webhook."""
import logging

import stripe
from fastapi import APIRouter, HTTPException, Request
from pydantic import BaseModel
from sqlalchemy import select
from sqlalchemy.dialects.postgresql import insert

from ..config import get_settings
from ..db import session_scope
from ..models import CreditEntry, StripeEvent, Workspace, now
from ..services import credits
from .deps import DB, WS, Me

log = logging.getLogger("reelforge.billing")
router = APIRouter(prefix="/api/billing", tags=["billing"])


def _prices() -> dict[str, str]:
    s = get_settings()
    return {k: v for k, v in {"creator": s.stripe_price_creator, "studio": s.stripe_price_studio, "scale": s.stripe_price_scale}.items() if v}


def _client() -> stripe.StripeClient:
    if not get_settings().stripe_secret_key:
        raise HTTPException(409, "Payments are not set up on this installation")
    return stripe.StripeClient(get_settings().stripe_secret_key)


@router.get("")
def overview(ws: WS, db: DB):
    rows = db.scalars(select(CreditEntry).where(CreditEntry.workspace_id == ws.id).order_by(CreditEntry.id.desc()).limit(40))
    return {"enabled": get_settings().billing_enabled, "payments_ready": bool(get_settings().stripe_secret_key), "plan": ws.plan, "plan_status": ws.plan_status, "credits": ws.credits,
            "has_customer": bool(ws.stripe_customer_id), "can_topup": bool(get_settings().stripe_price_topup),
            "plans": [{**p.__dict__, "available": p.id in _prices()} for p in credits.PLANS.values()],
            "ledger": [{"id": e.id, "kind": e.kind, "amount": e.amount, "balance": e.balance_after, "note": e.note, "at": e.created_at} for e in rows]}


class Checkout(BaseModel):
    item: str  # a plan id, or "topup"


@router.post("/checkout")
def checkout(body: Checkout, user: Me, ws: WS):
    client, s = _client(), get_settings()
    topup = body.item == "topup"
    price = s.stripe_price_topup if topup else _prices().get(body.item)
    if not price:
        raise HTTPException(404, "This plan is not available")
    if not topup and ws.stripe_subscription_id and ws.plan_status == "active":
        raise HTTPException(409, "You already have a subscription. Change it in the billing portal.")
    params: dict = {"mode": "payment" if topup else "subscription", "line_items": [{"price": price, "quantity": 1}], "client_reference_id": ws.id,
                    "metadata": {"workspace_id": ws.id, "item": body.item}, "success_url": f"{s.public_url}/settings?tab=billing&paid=1",
                    "cancel_url": f"{s.public_url}/settings?tab=billing"}
    if ws.stripe_customer_id:
        params["customer"] = ws.stripe_customer_id
    else:
        params["customer_email"] = user.email
        if topup:
            params["customer_creation"] = "always"
    if not topup:
        params["subscription_data"] = {"metadata": {"workspace_id": ws.id}}
    try:
        return {"url": client.v1.checkout.sessions.create(params=params).url}
    except stripe.StripeError as e:
        log.exception("checkout failed")
        raise HTTPException(502, "Stripe could not start the checkout") from e


@router.post("/portal")
def portal(ws: WS):
    if not ws.stripe_customer_id:
        raise HTTPException(409, "There is no billing account yet")
    url = _client().v1.billing_portal.sessions.create(params={"customer": ws.stripe_customer_id, "return_url": f"{get_settings().public_url}/settings?tab=billing"}).url
    return {"url": url}


@router.post("/webhook", include_in_schema=False)
async def webhook(request: Request):
    payload = await request.body()
    secret = get_settings().stripe_webhook_secret
    if not secret:
        raise HTTPException(409, "Payments are not set up")
    try:
        ev = stripe.Webhook.construct_event(payload, request.headers.get("stripe-signature", ""), secret)
    except (ValueError, stripe.SignatureVerificationError) as e:
        raise HTTPException(400, "Invalid signature") from e
    data = ev.to_dict() if hasattr(ev, "to_dict") else dict(ev)
    with session_scope() as db:
        # The event id is stored in the same transaction as its effect, so a redelivery cannot grant twice.
        fresh = db.execute(insert(StripeEvent).values(id=data["id"], type=data["type"], created_at=now()).on_conflict_do_nothing().returning(StripeEvent.id)).scalar()
        if fresh:
            apply_event(db, data["type"], data["data"]["object"])
    return {"received": True}


def _workspace(db, obj: dict) -> Workspace | None:
    meta = obj.get("metadata") or {}
    if wid := meta.get("workspace_id") or obj.get("client_reference_id"):
        return db.get(Workspace, wid, with_for_update=True)
    if cid := obj.get("customer"):
        return db.scalar(select(Workspace).where(Workspace.stripe_customer_id == cid).with_for_update())
    return None


def _price_ids(obj: dict) -> list[str]:
    """Price ids on an invoice or subscription, across Stripe API versions."""
    lines = (obj.get("lines") or obj.get("items") or {}).get("data", [])
    out = []
    for line in lines:
        price = line.get("price") or ((line.get("pricing") or {}).get("price_details") or {}).get("price")
        out.append(price["id"] if isinstance(price, dict) else price)
    return [p for p in out if p]


def apply_event(db, kind: str, obj: dict) -> None:
    plan_of = {v: k for k, v in _prices().items()}
    if kind == "invoice.paid" and not (obj.get("metadata") or {}).get("workspace_id"):
        details = obj.get("subscription_details") or (obj.get("parent") or {}).get("subscription_details") or {}
        obj = {**obj, "metadata": details.get("metadata") or {}}
    ws = _workspace(db, obj)
    if ws is None:
        log.warning("stripe event %s matches no workspace", kind)
        return
    if kind == "checkout.session.completed":
        ws.stripe_customer_id = obj.get("customer") or ws.stripe_customer_id
        if obj.get("mode") == "subscription":
            ws.stripe_subscription_id = obj.get("subscription")
        elif obj.get("payment_status") == "paid" and (obj.get("metadata") or {}).get("item") == "topup":
            credits.move(db, ws.id, credits.TOPUP_CREDITS, "purchase", "Credit pack")
    elif kind == "invoice.paid":  # first payment and every renewal
        ws.stripe_customer_id = obj.get("customer") or ws.stripe_customer_id
        plan = next((plan_of[p] for p in reversed(_price_ids(obj)) if p in plan_of), None)
        if plan and (obj.get("amount_paid") or 0) > 0:
            ws.plan, ws.plan_status = plan, "active"
            if obj.get("billing_reason") in ("subscription_create", "subscription_cycle"):
                credits.move(db, ws.id, credits.PLANS[plan].credits, "grant", f"{credits.PLANS[plan].name} plan")
    elif kind == "invoice.payment_failed":
        ws.plan_status = "past_due"
    elif kind == "customer.subscription.updated":
        plan = next((plan_of[p] for p in _price_ids(obj) if p in plan_of), None)
        status = obj.get("status")
        ws.plan_status = "active" if status in ("active", "trialing") else str(status)[:20]
        if plan and status == "active":
            ws.plan = plan
    elif kind == "customer.subscription.deleted":
        ws.plan, ws.plan_status, ws.stripe_subscription_id = "trial", "active", None
