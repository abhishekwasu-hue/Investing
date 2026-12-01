"""Owner-reserved features must be OFF by default and must not block direct sales of company-owned products."""
from conftest import buy, create_published, auth, mk_user

from app.config import Settings


def test_commercial_gates_default_off():
    s = Settings(_env_file=None)
    assert s.live_payments_enabled is False and s.live_settlements_enabled is False
    assert s.ai_provider == "none" and s.ai_api_key == ""            # no paid AI integration
    assert s.payment_provider == "sandbox" and s.require_clean_scan is False and s.storage_backend == "local"


def test_direct_sales_work_with_every_gated_feature_disabled(client, ah, ch, category, db):
    from app import models as m
    assert db.query(m.CommissionRule).count() == 0 and db.query(m.SubscriptionPlan).count() == 0 and db.query(m.Affiliate).count() == 0
    pid = create_published(client, ah, category, inr=49900)
    o = buy(client, ch, pid)
    assert o["total_minor"] == 49900 and client.get(f"/api/orders/{o['number']}", headers=ch).json()["status"] == "paid"
    assert client.get("/api/admin/ledger/reconciliation", headers=ah).json()["ok"] is True
    ov = client.get("/api/admin/overview", headers=ah).json()["by_currency"]["INR"]
    assert ov["direct_revenue_minor"] == 49900 and ov["platform_commission_minor"] == 0 and ov["seller_payable_unsettled_minor"] == 0


def test_each_gated_feature_refuses_activation_without_owner_approval(client, ah, ch, db):
    # affiliate: referral earns nothing without an approved rate
    assert client.post("/api/affiliate", headers=ch).json()["rate_active"] is False
    # paid subscription plans cannot be subscribed (billing disabled) and need owner approval first
    client.post("/api/admin/subscription-plans", headers=ah, json={"code": "paid1", "audience": "customer", "prices": {"INR": 9900}})
    assert client.post("/api/subscriptions", headers=ch, json={"plan_code": "paid1"}).status_code == 404
    client.post("/api/admin/subscription-plans/paid1/approve", headers=ah)
    assert client.post("/api/subscriptions", headers=ch, json={"plan_code": "paid1"}).status_code == 409
    # live settlement is not available: only sandbox settlements, labelled as such
    assert client.post("/api/admin/settlements/run", headers=ah, json={"currency": "INR"}).json() == []
    # AI generation refuses without a configured provider (no paid calls possible)
    assert client.post("/api/admin/ai/generate", headers=ah, json={"kind": "seo", "product_id": 1}).status_code in (400, 409)
    # a finance-level staff account cannot approve commercial terms
    fin = mk_user(db, "fin9@example.com", "finance")
    rid = client.post("/api/admin/commission-rules", headers=ah, json={"scope": "affiliate", "rate_bps": 500}).json()["id"]
    assert client.post(f"/api/admin/commission-rules/{rid}/approve", headers=auth(fin)).status_code == 403
