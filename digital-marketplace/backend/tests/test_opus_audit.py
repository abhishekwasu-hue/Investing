"""Regression tests for the defects confirmed in the full audit of 31 Dec 2026 (docs/OPUS_FULL_AUDIT.md). Every one of them failed before the fix."""
from datetime import datetime, timedelta, timezone

import pytest
from conftest import PDF, auth, buy, create_published, mk_user
from fastapi.testclient import TestClient

from app import models as m
from app.config import Settings, settings
from app.main import app

@pytest.fixture
def client():
    return TestClient(app, raise_server_exceptions=False)  # a crash is seen as the 500 a real visitor would get
@pytest.fixture
def shop(client, db, ah):
    u=mk_user(db,"s@example.com"); h=auth(u)
    client.post("/api/seller/register",headers=h,json={"legal_name":"Seller X"})
    db.refresh(u); h=auth(u)
    client.post("/api/seller/kyc",headers=h,json={"address":"a"})
    client.post("/api/seller/shop",headers=h,json={"name":"Shop X"})
    s=db.query(m.Seller).one()
    client.post(f"/api/admin/sellers/{s.id}/decision",headers=ah,json={"decision":"approve"})
    r=client.post("/api/admin/commission-rules",headers=ah,json={"scope":"global","rate_bps":1500}).json()
    client.post(f"/api/admin/commission-rules/{r['id']}/approve",headers=ah)
    return h,s.id
def sprod(client,h,ah,category,price=333,title="Seller thing"):
    p=client.post("/api/seller/products",headers=h,json={"title":title,"description":"d "*30,"category_id":category.id,"prices":[{"currency":"INR","amount_minor":price}]}).json()["id"]
    assert client.post(f"/api/seller/products/{p}/files",headers=h,data={"version":"1.0"},files={"file":("a.pdf",PDF)}).status_code==201
    assert client.post(f"/api/seller/products/{p}/submit",headers=h).status_code==200
    for x in("approve","publish"): assert client.post(f"/api/admin/products/{p}/{x}",headers=ah).status_code==200
    return p
def test_live_upload_needs_review(client,ah,ch,shop,category,db):
    h,_=shop; p=sprod(client,h,ah,category); buy(client,ch,p)
    r=client.post(f"/api/seller/products/{p}/files",headers=h,data={"version":"2.0"},files={"file":("evil.pdf",PDF+b"zz")})
    lib=client.get("/api/library",headers=ch).json()
    st=db.query(m.Product).filter_by(id=p).one().status
    assert "evil.pdf" not in [f["filename"] for f in lib[0]["files"]], (r.status_code,st)
def test_live_cover_needs_review(client,ah,shop,category,db):
    h,_=shop; p=sprod(client,h,ah,category)
    r=client.post(f"/api/seller/products/{p}/cover",headers=h,files={"file":("c.png",b"\x89PNG\r\n\x1a\n123")})
    assert db.query(m.Product).filter_by(id=p).one().status!="published", r.status_code
def test_suspended_seller_not_sold(client,ah,ch,shop,category):
    h,s=shop; p=sprod(client,h,ah,category)
    client.post(f"/api/admin/sellers/{s}/decision",headers=ah,json={"decision":"suspend"})
    assert client.get("/api/products").json()["total"]==0
def test_partial_refunds_commission_zero(client,ah,ch,shop,category,db):
    h,_=shop; p=sprod(client,h,ah,category,333); o=buy(client,ch,p)
    for a in (111,111,111): assert client.post(f"/api/admin/orders/{o['number']}/refund",headers=ah,json={"amount_minor":a}).status_code==200
    from sqlalchemy import func
    rows=dict(db.query(m.LedgerEntry.account,func.sum(m.LedgerEntry.amount_minor)).group_by(m.LedgerEntry.account))
    assert all(int(v)==0 for v in rows.values()), rows
def test_hold_counts_recent_refund(client,ah,ch,shop,category,db):
    h,_=shop; p=sprod(client,h,ah,category,10000); o=buy(client,ch,p)
    old=datetime.now(timezone.utc)-timedelta(days=30)
    db.query(m.LedgerEntry).update({"created_at":old}); db.commit()
    client.post(f"/api/admin/orders/{o['number']}/refund",headers=ah,json={})
    client.put("/api/admin/business-config/payout.hold_days",headers=ah,json={"value":7})
    r=client.post("/api/admin/settlements/run",headers=ah,json={"currency":"INR"}).json()
    client.put("/api/admin/business-config/payout.hold_days",headers=ah,json={"value":0})
    assert r==[], r
def test_cart_keeps_later_items(client,ah,ch,category):
    a=create_published(client,ah,category,"Aaa one"); b=create_published(client,ah,category,"Bbb two")
    client.post("/api/cart",headers=ch,json={"product_id":a}); o=client.post("/api/checkout",headers=ch,json={}).json()
    client.post("/api/cart",headers=ch,json={"product_id":b})
    client.post(f"/api/payments/sandbox/{o['payment']['provider_order_id']}/success",headers=ch)
    assert [i["product"]["id"] for i in client.get("/api/cart",headers=ch).json()["items"]]==[b]
def test_cart_shows_campaign_price(client,ah,ch,category):
    a=create_published(client,ah,category)
    n=datetime.now(timezone.utc)
    client.post("/api/admin/campaigns",headers=ah,json={"name":"sale","percent_bps":5000,"starts_at":(n-timedelta(days=1)).isoformat(),"ends_at":(n+timedelta(days=1)).isoformat(),"product_ids":[a]})
    client.post("/api/cart",headers=ch,json={"product_id":a})
    cart=client.get("/api/cart",headers=ch).json()["subtotal_minor"]; tot=client.post("/api/checkout",headers=ch,json={}).json()["total_minor"]
    assert cart==tot,(cart,tot)
def test_reset_clears_lockout(client,db,customer):
    for _ in range(10):
        db.add(m.AuditLog(action="auth.login_failed",target_type="user",target_id=str(customer.id),detail={}))
    db.commit()
    from app.routers.auth import _reset_serializer
    t=_reset_serializer().dumps({"u":customer.id,"h":customer.password_hash[-16:]})
    assert client.post("/api/auth/reset",json={"token":t,"new_password":"brand-new-password"}).status_code==200
    assert client.post("/api/auth/login",json={"email":customer.email,"password":"brand-new-password"}).status_code==200
def test_otp_failures_lock(client,db):
    from app.security import new_totp_secret
    u=mk_user(db,"st@example.com","admin"); u.mfa_enabled=True; u.mfa_secret=new_totp_secret(); db.commit()
    from app.security import reset_rate_limits
    for _ in range(11):
        reset_rate_limits(); r=client.post("/api/auth/login",json={"email":u.email,"password":"correct-horse-battery","otp":"000000"})
    assert r.status_code==429
def test_blockers_not_clearable_by_patch(client,ah,category,db):
    p=client.post("/api/admin/products",headers=ah,json={"title":"Blocked","category_id":category.id,"attributes":{"publication_blockers":["owner"]}}).json()["id"]
    a=mk_user(db,"adm@example.com","admin")
    client.patch(f"/api/admin/products/{p}",headers=auth(a),json={"attributes":{}})
    assert db.query(m.Product).filter_by(id=p).one().attributes.get("publication_blockers")==["owner"]
def test_settings_put_cannot_bypass_registry(client,ah):
    r=client.put("/api/admin/settings/cfg.payout.live_enabled",headers=ah,json={"value":True}); assert r.status_code>=400
def test_category_update_same_attrs(client,ah,category):
    c=[x for x in client.get("/api/admin/categories",headers=ah).json() if x["id"]==category.id][0]
    r=client.put(f"/api/admin/categories/{category.id}",headers=ah,json={k:c[k] for k in("slug","names","parent_id","supported_formats","is_active","attributes")}); assert r.status_code==200,r.status_code
def test_country_price_edit(client,ah,category):
    pr=[{"currency":"INR","amount_minor":100},{"currency":"INR","amount_minor":90,"country":"US"}]
    p=client.post("/api/admin/products",headers=ah,json={"title":"Priced","category_id":category.id,"prices":pr}).json()["id"]
    r=client.patch(f"/api/admin/products/{p}",headers=ah,json={"prices":pr}); assert r.status_code==200,r.status_code
def test_dup_coupon(client,ah):
    j={"code":"ABC","kind":"percent","value":100}; client.post("/api/admin/coupons",headers=ah,json=j)
    assert client.post("/api/admin/coupons",headers=ah,json=j).status_code<500
@pytest.mark.parametrize("path",["/api/products?offset=-1","/api/products?limit=-1","/api/products?q=%00","/api/products?q=a%00b","/api/orders-x","/api/previews/99999999999999999999"])
def test_no_500_get(client,path): assert client.get(path).status_code<500
def test_no_500_nul(client): assert client.post("/api/auth/register",json={"email":"n@example.com","password":"x"*12,"display_name":"a\0b"}).status_code<500
def test_no_500_cart(client,ch): assert client.post("/api/cart",headers=ch,json={"product_id":10**20}).status_code<500
def test_no_500_ticket(client): assert client.post("/api/support",json={"email":"x"*400,"subject":"s","body":"b"}).status_code<500
def test_no_500_refund_str(client,ah,ch,category):
    p=create_published(client,ah,category); o=buy(client,ch,p)
    assert client.post(f"/api/admin/orders/{o['number']}/refund",headers=ah,json={"amount_minor":"100"}).status_code in(200,400,422)
def test_no_500_provider(client): assert client.post("/api/payments/webhooks/foo",content=b"{}").status_code<500
def test_no_500_sig(client): assert client.post("/api/payments/webhooks/sandbox",content=b"{}",headers={"x-sandbox-signature":b"\xe9\xe9"}).status_code<500
def test_refunded_buyer_cannot_review(client,ah,ch,category):
    p=create_published(client,ah,category); o=buy(client,ch,p); client.post(f"/api/admin/orders/{o['number']}/refund",headers=ah,json={})
    assert client.post(f"/api/products/{p}/reviews",headers=ch,json={"rating":1}).status_code==403
def test_seller_orders_hide_failed(client,ah,ch,shop,category):
    h,_=shop; p=sprod(client,h,ah,category); buy(client,ch,p,outcome="fail")
    assert client.get("/api/seller/orders",headers=h).json()==[]
def test_bestseller_total(client,ah,ch,category):
    for i in range(3): buy(client,ch,create_published(client,ah,category,f"Title {i}"))
    assert client.get("/api/products?sort=bestsellers&limit=1").json()["total"]==3
def test_replay_checkout_returns_client(client,ah,ch,category):
    p=create_published(client,ah,category); client.post("/api/cart",headers=ch,json={"product_id":p})
    h={**ch,"Idempotency-Key":"k1"}; a=client.post("/api/checkout",headers=h,json={}).json(); b=client.post("/api/checkout",headers=h,json={}).json()
    assert a["number"]==b["number"] and b["client"], b["client"]
def test_bundle_publish_checks_items(client,ah,category,db):
    i=client.post("/api/admin/products",headers=ah,json={"title":"Item one","description":"d","category_id":category.id,"attributes":{"publication_blockers":["review pending"]}}).json()["id"]
    b=client.post("/api/admin/products",headers=ah,json={"title":"Set","kind":"bundle","description":"d","category_id":category.id,"prices":[{"currency":"INR","amount_minor":1}]}).json()["id"]
    client.post(f"/api/admin/products/{b}/bundle-items",headers=ah,json={"item_ids":[i]})
    for x in("submit","approve"): client.post(f"/api/admin/products/{b}/{x}",headers=ah)
    assert client.post(f"/api/admin/products/{b}/publish",headers=ah).status_code==409
def test_coupon_max_uses(client,ah,ch,db,category):
    p=create_published(client,ah,category); client.post("/api/admin/coupons",headers=ah,json={"code":"ONE","kind":"percent","value":1000,"max_uses":1})
    u2=mk_user(db,"b2@example.com"); os=[]
    for h in(ch,auth(u2)):
        client.post("/api/cart",headers=h,json={"product_id":p}); r=client.post("/api/checkout",headers=h,json={"coupon_code":"ONE"}); os.append((h,r))
    for h,r in os:
        if r.status_code==201: client.post(f"/api/payments/sandbox/{r.json()['payment']['provider_order_id']}/success",headers=h)
    assert db.query(m.Coupon).one().used_count==1,[r.status_code for _,r in os]
def test_campaign_mixed_tz(client,ah): assert client.post("/api/admin/campaigns",headers=ah,json={"name":"x","percent_bps":10,"starts_at":"2026-01-01T00:00:00","ends_at":"2026-02-01T00:00:00Z","product_ids":[1]}).status_code<500


def test_seller_update_reaches_buyers_only_after_review(client, ah, ch, shop, category, db):
    h, _ = shop
    p = sprod(client, h, ah, category)
    buy(client, ch, p)
    names = lambda: [f["filename"] for f in client.get("/api/library", headers=ch).json()[0]["files"]]
    up = lambda v, n: client.post(f"/api/seller/products/{p}/files", headers=h, data={"version": v}, files={"file": (n, PDF)})
    assert up("1.0", "swap.pdf").status_code == 409  # the version buyers already have is immutable
    assert up("2.0", "new.pdf").json()["status"] == "pending_review" and names() == ["a.pdf"]
    assert up("2.0", "late.pdf").status_code == 409  # nothing can be swapped while it is being reviewed
    for s in ("approve", "publish"):
        assert client.post(f"/api/admin/products/{p}/{s}", headers=ah).status_code == 200
    assert names() == ["new.pdf"]


def test_razorpay_refund_outage_records_nothing_and_retry_uses_the_same_key(client, ah, ch, category, monkeypatch, db):
    import httpx
    from app.payments import razorpay
    o = buy(client, ch, create_published(client, ah, category))
    db.query(m.Payment).update({"provider": "razorpay", "provider_payment_id": "pay_1"}); db.commit()
    monkeypatch.setattr(settings, "razorpay_key_id", "rzp_test_x"); monkeypatch.setattr(settings, "razorpay_key_secret", "s")
    keys = []

    def post(url, **kw):
        keys.append(kw["headers"]["X-Refund-Idempotency"])
        if len(keys) == 1:
            raise httpx.ReadTimeout("slow")
        return httpx.Response(200, json={"id": "rfnd_1"}, request=httpx.Request("POST", url))
    monkeypatch.setattr(razorpay.httpx, "post", post)
    url = f"/api/admin/orders/{o['number']}/refund"
    assert client.post(url, headers=ah, json={}).status_code == 503
    assert db.query(m.Refund).count() == 0 and db.query(m.LedgerEntry).filter_by(entry_type="refund").count() == 0
    assert client.post(url, headers=ah, json={}).status_code == 200 and keys[0] == keys[1] and len(keys[0]) >= 10


def test_checkout_survives_payment_provider_outage(client, ah, ch, category, monkeypatch, db):
    from app.payments.base import ProviderUnavailable
    from app.payments.sandbox import SandboxProvider

    def down(self, **kw):
        raise ProviderUnavailable("x")
    p = create_published(client, ah, category)
    client.post("/api/cart", headers=ch, json={"product_id": p})
    monkeypatch.setattr(SandboxProvider, "create_order", down)
    assert client.post("/api/checkout", headers=ch, json={}).status_code == 503 and db.query(m.Order).count() == 0


def test_sandbox_webhook_secret_is_private_in_hardened_environments():
    s = Settings(_env_file=None, env="staging", secret_key="k" * 40)
    assert s.sandbox_secret != "sandbox-webhook-secret" and s.sandbox_secret != Settings(_env_file=None, env="staging", secret_key="j" * 40).sandbox_secret


def test_razorpay_events_without_payment_or_event_id(monkeypatch):
    import hashlib
    import hmac
    import json
    from app.payments.razorpay import RazorpayProvider
    for k, v in (("razorpay_key_id", "rzp_test_abc"), ("razorpay_key_secret", "s"), ("razorpay_webhook_secret", "w")):
        monkeypatch.setattr(settings, k, v)
    evs = []
    for name in ("settlement.processed", "payout.processed"):
        raw = json.dumps({"event": name, "payload": {}}).encode()
        evs.append(RazorpayProvider().verify_webhook(raw, {"x-razorpay-signature": hmac.new(b"w", raw, hashlib.sha256).hexdigest()}))
    assert evs[0].type.startswith("ignored.") and evs[0].event_id and evs[0].event_id != evs[1].event_id


def test_parallel_settlement_runs_pay_once(client, ah, ch, shop, category, db, admin):
    from concurrent.futures import ThreadPoolExecutor
    h, _ = shop
    buy(client, ch, sprod(client, h, ah, category, 10000))
    with ThreadPoolExecutor(4) as ex:
        list(ex.map(lambda _: client.post("/api/admin/settlements/run", headers=ah, json={"currency": "INR"}), range(4)))
    assert [s.amount_minor for s in db.query(m.Settlement)] == [8500]


def test_review_moderation(client, ah, ch, category, db):
    p = create_published(client, ah, category)
    buy(client, ch, p)
    client.post(f"/api/products/{p}/reviews", headers=ch, json={"rating": 1, "body": "abuse"})
    rid = client.get("/api/admin/reviews", headers=ah).json()[0]["id"]
    assert client.post(f"/api/admin/reviews/{rid}/status", headers=ch, json={"status": "hidden", "reason": "abusive"}).status_code == 403
    assert client.post(f"/api/admin/reviews/{rid}/status", headers=ah, json={"status": "hidden"}).status_code == 422
    assert client.post(f"/api/admin/reviews/{rid}/status", headers=ah, json={"status": "hidden", "reason": "abusive"}).status_code == 200
    slug = db.get(m.Product, p).slug
    assert client.get(f"/api/products/{slug}/reviews").json() == [] and client.get(f"/api/products/{slug}").json()["review_count"] == 0


def test_account_suspension_and_owner_cannot_lock_himself_out(client, ah, ch, admin, customer):
    assert client.post(f"/api/admin/users/{customer.id}/active", headers=ah, json={"active": False}).status_code == 200
    assert client.get("/api/auth/me", headers=ch).status_code == 401
    assert client.post("/api/auth/login", json={"email": customer.email, "password": "correct-horse-battery"}).status_code == 401
    assert client.post(f"/api/admin/users/{admin.id}/active", headers=ah, json={"active": False}).status_code == 409
    assert client.post(f"/api/admin/users/{admin.id}/role", headers=ah, json={"role": "customer"}).status_code == 409


def test_ledger_entries_listing(client, ah, ch, category):
    o = buy(client, ch, create_published(client, ah, category))
    d = client.get(f"/api/admin/ledger/entries?order={o['number']}", headers=ah).json()
    assert d["total"] == 2 and sum(e["amount_minor"] for e in d["items"]) == 0
    assert client.get("/api/admin/ledger/entries", headers=ch).status_code == 403


def test_upload_waits_for_a_slot_then_answers_503(client, ah, category, monkeypatch):
    from app import deps
    pid = client.post("/api/admin/products", headers=ah, json={"title": "Slot", "category_id": category.id}).json()["id"]
    monkeypatch.setattr(settings, "upload_wait_seconds", 0)
    up = lambda: client.post(f"/api/admin/products/{pid}/files", headers=ah, files={"file": ("a.pdf", PDF)}).status_code
    taken = 0
    while deps._upload_slots.acquire(blocking=False):
        taken += 1
    try:
        assert up() == 503
    finally:
        for _ in range(taken):
            deps._upload_slots.release()
    assert up() == 201 and up() == 201  # the slot is released after every upload


def test_wishlist_and_cart_ignore_hidden_products(client, ah, ch, category):
    draft = client.post("/api/admin/products", headers=ah, json={"title": "Secret draft", "category_id": category.id}).json()["id"]
    assert client.put(f"/api/wishlist/{draft}", headers=ch).status_code == 404  # used to reveal the title of an unpublished product


def test_rejected_seller_can_correct_details_and_be_approved(client, ah, ch, db):
    client.post("/api/seller/register", headers=ch, json={"legal_name": "Second Try LLP"})
    client.post("/api/seller/kyc", headers=ch, json={"pan_last4": "1234"})
    s = db.query(m.Seller).one()
    decide = lambda d: client.post(f"/api/admin/sellers/{s.id}/decision", headers=ah, json={"decision": d}).status_code
    assert decide("reject") == 200 and decide("approve") == 409
    assert client.post("/api/seller/kyc", headers=ch, json={"pan_last4": "5678"}).status_code == 200
    db.expire_all()
    assert (s.status, s.kyc_status) == ("pending", "submitted") and decide("approve") == 200


def test_cart_previews_coupon_and_marks_owned_items(client, ah, ch, category):
    a, b = create_published(client, ah, category, title="Preview A"), create_published(client, ah, category, title="Preview B")
    buy(client, ch, a)
    client.post("/api/admin/coupons", headers=ah, json={"code": "TEN", "kind": "percent", "value": 1000})
    client.post("/api/cart", headers=ch, json={"product_id": b})
    c = client.get("/api/cart?coupon=ten", headers=ch).json()
    assert c["coupon"]["error"] is None and c["coupon"]["discount_minor"] == c["subtotal_minor"] // 10
    o = client.post("/api/checkout", headers=ch, json={"coupon_code": "TEN"}).json()
    assert o["discount_minor"] == c["coupon"]["discount_minor"]  # the preview equals what checkout charges
    assert client.get("/api/cart?coupon=NOPE", headers=ch).json()["coupon"]["error"] == "Coupon is not valid"
    client.post("/api/cart", headers=ch, json={"product_id": a})
    assert {i["product"]["id"]: i["owned"] for i in client.get("/api/cart", headers=ch).json()["items"]} == {a: True, b: False}
    assert [client.get(f"/api/library/owns/{x}", headers=ch).json()["owned"] for x in (a, b)] == [True, False]


def test_staff_and_seller_screens_get_the_facts_they_need(client, ah, ch, shop, category):
    h, _ = shop
    p = client.post("/api/seller/products", headers=h, json={"title": "Needs work", "description": "d" * 60, "category_id": category.id, "prices": [{"currency": "INR", "amount_minor": 100}]}).json()["id"]
    client.post(f"/api/seller/products/{p}/files", headers=h, files={"file": ("a.pdf", PDF)})
    client.post(f"/api/seller/products/{p}/submit", headers=h)
    assert client.get("/api/admin/overview", headers=ah).json()["attention"]["to_review"] == 1
    client.post(f"/api/admin/products/{p}/reject", headers=ah, json={"reason": "Cover missing"})
    assert client.get("/api/seller/products", headers=h).json()[0]["rejection_reason"] == "Cover missing"
    q = create_published(client, ah, category, title="Order facts")
    buy(client, ch, q)
    o = client.get("/api/admin/orders", headers=ah).json()[0]
    assert o["items"] == ["Order facts"] and "@" in o["customer"] and o["created_at"]
    assert {c["id"]: c["product_count"] for c in client.get("/api/categories").json()}[category.id] == 1
    assert any(a["actor"] for a in client.get("/api/admin/audit-logs", headers=ah).json())


def test_coupon_preview_cannot_be_used_to_guess_codes(client, ah, ch, category):
    client.post("/api/cart", headers=ch, json={"product_id": create_published(client, ah, category)})
    codes = [client.get(f"/api/cart?coupon=GUESS{i}", headers=ch).status_code for i in range(22)]
    assert codes[0] == 200 and codes[-1] == 429
    assert client.get("/api/cart", headers=ch).status_code == 200  # the cart itself still opens
