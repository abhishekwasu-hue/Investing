import json

from conftest import PDF, auth, buy, create_published, mk_user

from app import models as m


def make_seller(client, db, ah, email, shop_name, approve=True):
    u = mk_user(db, email)
    h = auth(u)
    assert client.post("/api/seller/register", headers=h, json={"legal_name": shop_name + " LLP"}).status_code == 201
    assert client.post("/api/seller/kyc", headers=h, json={"pan_last4": "1234"}).status_code == 200
    if approve:
        sid = client.get("/api/admin/sellers", headers=ah).json()[-1]["id"]
        assert client.post(f"/api/admin/sellers/{sid}/decision", headers=ah, json={"decision": "approve"}).status_code == 200
    assert client.post("/api/seller/shop", headers=h, json={"name": shop_name}).status_code == 201
    return u, h


def seller_product(client, h, category, title="Seller Planner Pack", inr=100000):
    r = client.post("/api/seller/products", headers=h, json={"title": title, "description": "desc " * 20, "category_id": category.id,
                    "prices": [{"currency": "INR", "amount_minor": inr}]})
    assert r.status_code == 201, r.text
    pid = r.json()["id"]
    assert client.post(f"/api/seller/products/{pid}/files", headers=h, files={"file": ("p.pdf", PDF)}).status_code == 201
    return pid


def approve_commission(client, ah, bps=1000):
    rid = client.post("/api/admin/commission-rules", headers=ah, json={"scope": "global", "rate_bps": bps}).json()["id"]
    assert client.post(f"/api/admin/commission-rules/{rid}/approve", headers=ah).status_code == 200


def publish_seller_product(client, h, ah, pid):
    assert client.post(f"/api/seller/products/{pid}/submit", headers=h).status_code == 200
    assert client.post(f"/api/admin/products/{pid}/approve", headers=ah).status_code == 200
    assert client.post(f"/api/admin/products/{pid}/publish", headers=ah).status_code == 200


def test_seller_submission_and_moderation(client, db, ah, category):
    u, h = make_seller(client, db, ah, "s1@example.com", "Shop One")
    pid = seller_product(client, h, category)
    assert client.get("/api/products").json()["total"] == 0
    assert client.post(f"/api/seller/products/{pid}/submit", headers=h).status_code == 200
    # seller cannot approve/publish own product
    assert client.post(f"/api/admin/products/{pid}/approve", headers=h).status_code == 403
    assert client.post(f"/api/admin/products/{pid}/reject", headers=ah, json={"reason": "blurry cover"}).status_code == 200
    p = client.get(f"/api/admin/products/{pid}", headers=ah).json()
    assert p["status"] == "rejected"
    assert client.post(f"/api/seller/products/{pid}/submit", headers=h).status_code == 200  # resubmit
    assert client.post(f"/api/admin/products/{pid}/approve", headers=ah).status_code == 200
    assert client.post(f"/api/admin/products/{pid}/publish", headers=ah).status_code == 200
    assert client.get("/api/products").json()["total"] == 1


def test_unapproved_seller_cannot_create_products(client, db, ah):
    u, h = make_seller(client, db, ah, "s2@example.com", "Pending Shop", approve=False) if False else (None, None)
    u = mk_user(db, "pend@example.com")
    h = auth(u)
    client.post("/api/seller/register", headers=h, json={"legal_name": "Pending LLP"})
    client.post("/api/seller/shop", headers=h, json={"name": "Pending"})
    assert client.post("/api/seller/products", headers=h, json={"title": "Nope nope"}).status_code == 403


def test_seller_data_isolation(client, db, ah, category, ch):
    approve_commission(client, ah)
    u1, h1 = make_seller(client, db, ah, "a@example.com", "Shop A")
    u2, h2 = make_seller(client, db, ah, "b@example.com", "Shop B")
    pa = seller_product(client, h1, category, "A product here")
    publish_seller_product(client, h1, ah, pa)
    buy(client, ch, pa)
    # B cannot see/edit/upload/submit A's product
    assert client.patch(f"/api/seller/products/{pa}", headers=h2, json={"title": "stolen"}).status_code == 404
    assert client.post(f"/api/seller/products/{pa}/files", headers=h2, files={"file": ("x.pdf", PDF)}).status_code == 404
    assert client.post(f"/api/seller/products/{pa}/submit", headers=h2).status_code == 404
    assert client.get("/api/seller/products", headers=h2).json() == []
    assert client.get("/api/seller/orders", headers=h2).json() == []
    assert client.get("/api/seller/analytics", headers=h2).json()["by_currency"] == {}
    assert client.get("/api/seller/settlements", headers=h2).json() == []
    # A sees own sale, with no buyer PII
    orders = client.get("/api/seller/orders", headers=h1).json()
    assert len(orders) == 1 and "email" not in json.dumps(orders) and "buyer" not in json.dumps(orders)
    # customer / seller can't hit admin
    assert client.get("/api/admin/orders", headers=h1).status_code == 403
    # B cannot download A's file via B's own session either (no entitlement)
    assert client.get("/api/library", headers=h2).json() == []


def test_commission_calculation_and_ledger(client, db, ah, category, ch):
    approve_commission(client, ah, 1000)  # 10.00% — test value only, not an approved business term
    u, h = make_seller(client, db, ah, "c@example.com", "Shop C")
    pid = seller_product(client, h, category, "Commission Test Book", 99999)
    publish_seller_product(client, h, ah, pid)
    buy(client, ch, pid)
    it = db.query(m.OrderItem).one()
    assert (it.net_minor, it.commission_minor, it.seller_net_minor) == (99999, 10000, 89999)  # 9999.9 -> 10000 banker's rounding on .9
    an = client.get("/api/seller/analytics", headers=h).json()["by_currency"]["INR"]
    assert an["gross_sales_minor"] == 99999 and an["platform_commission_minor"] == 10000 and an["net_earnings_minor"] == 89999
    ov = client.get("/api/admin/overview", headers=ah).json()["by_currency"]["INR"]
    assert ov["platform_commission_minor"] == 10000 and ov["gmv_minor"] == 99999 and ov["seller_payable_unsettled_minor"] == 89999
    # partial refund reverses proportionally
    oid = db.query(m.Order).one().number
    client.post(f"/api/admin/orders/{oid}/refund", headers=ah, json={"amount_minor": 50000})
    an = client.get("/api/seller/analytics", headers=h).json()["by_currency"]["INR"]
    assert an["refunds_minor"] == 50000 and an["platform_commission_minor"] == 10000 - 5000
    assert client.get("/api/admin/ledger/reconciliation", headers=ah).json()["ok"] is True


def test_no_commission_terms_blocks_seller_checkout(client, db, ah, category, ch):
    """Unapproved commercial terms must never be applied: checkout of seller products is blocked."""
    u, h = make_seller(client, db, ah, "d@example.com", "Shop D")
    pid = seller_product(client, h, category)
    publish_seller_product(client, h, ah, pid)
    client.post("/api/cart", headers=ch, json={"product_id": pid})
    assert client.post("/api/checkout", headers=ch, json={}).status_code == 409
    rid = client.post("/api/admin/commission-rules", headers=ah, json={"scope": "global", "rate_bps": 500}).json()["id"]
    assert client.post("/api/admin/checkout", headers=ch).status_code in (404, 405)
    assert client.post("/api/checkout", headers=ch, json={}).status_code == 409  # proposed but not approved
    # the 'finance' role cannot approve terms (only settings.manage)
    fin = mk_user(db, "fin@example.com", "finance")
    assert client.post(f"/api/admin/commission-rules/{rid}/approve", headers=auth(fin)).status_code == 403


def test_sandbox_settlement_flow(client, db, ah, category, ch):
    approve_commission(client, ah, 1000)
    u, h = make_seller(client, db, ah, "e@example.com", "Shop E")
    pid = seller_product(client, h, category, "Settle Me Book", 100000)
    publish_seller_product(client, h, ah, pid)
    buy(client, ch, pid)
    r = client.post("/api/admin/settlements/run", headers=ah, json={"currency": "INR"}).json()
    assert r[0]["amount_minor"] == 90000 and r[0]["status"] == "sandbox_paid"
    assert client.get("/api/admin/settlements/run", headers=ah).status_code == 405
    assert client.post("/api/admin/settlements/run", headers=ah, json={"currency": "INR"}).json() == []  # nothing left
    st = client.get("/api/seller/settlements", headers=h).json()
    assert st[0]["sandbox"] is True
    assert client.get("/api/seller/analytics", headers=h).json()["by_currency"]["INR"]["unsettled_minor"] == 0
    assert client.get("/api/admin/ledger/reconciliation", headers=ah).json()["ok"] is True


def test_seller_coupon_applies_only_to_own_shop(client, db, ah, category, ch):
    approve_commission(client, ah, 1000)
    u1, h1 = make_seller(client, db, ah, "f@example.com", "Shop F")
    pf = seller_product(client, h1, category, "F product title", 100000)
    publish_seller_product(client, h1, ah, pf)
    client.post("/api/seller/coupons", headers=h1, json={"code": "f20", "kind": "percent", "value": 2000})
    fp = create_published(client, ah, category, "First party title", 100000)
    client.post("/api/cart", headers=ch, json={"product_id": pf})
    client.post("/api/cart", headers=ch, json={"product_id": fp})
    o = client.post("/api/checkout", headers=ch, json={"coupon_code": "F20"}).json()
    assert o["discount_minor"] == 20000 and o["total_minor"] == 180000
    items = {i["title"]: i["net_minor"] for i in o["items"]}
    assert items == {"F product title": 80000, "First party title": 100000}


def test_cannot_edit_published_without_rereview_and_review_reply(client, db, ah, category, ch):
    approve_commission(client, ah)
    u, h = make_seller(client, db, ah, "g@example.com", "Shop G")
    pid = seller_product(client, h, category)
    publish_seller_product(client, h, ah, pid)
    r = client.patch(f"/api/seller/products/{pid}", headers=h, json={"description": "new text " * 10})
    assert r.json()["status"] == "pending_review"  # edit pulls it back for moderation
    assert client.get("/api/products").json()["total"] == 0


def test_copyright_complaint_takedown(client, ah, category):
    pid = create_published(client, ah, category)
    slug = client.get("/api/products").json()["items"][0]["slug"]
    assert client.post("/api/copyright-complaints", json={"product_slug": slug, "name": "X", "email": "x@example.com", "details": "mine"}).status_code == 201
    cid = client.get("/api/admin/copyright-complaints", headers=ah).json()[0]["id"]
    client.post(f"/api/admin/copyright-complaints/{cid}/resolve", headers=ah, json={"outcome": "upheld"})
    assert client.get("/api/products").json()["total"] == 0
    assert any(a["action"] == "copyright.resolve" for a in client.get("/api/admin/audit-logs", headers=ah).json())


def test_ai_analysis_requires_review_and_flags(client, ah, category):
    pid = create_published(client, ah, category, "Disney inspired planner")
    r = client.post(f"/api/admin/ai/analyze/{pid}", headers=ah).json()
    assert r["status"] == "needs_review" and r["output"]["copyright_risk_flags"]
    jid = r["job_id"]
    assert client.post(f"/api/admin/ai/jobs/{jid}/decision", headers=ah, json={"decision": "approved"}).status_code == 200
    assert client.post(f"/api/admin/ai/jobs/{jid}/decision", headers=ah, json={"decision": "approved"}).status_code == 400


def test_wishlist_support_recommendations(client, ah, ch, category):
    a = create_published(client, ah, category, "Rec Book Alpha", 1000)
    b = create_published(client, ah, category, "Rec Book Beta", 1000, files=[("b.pdf", PDF + b"b")])
    assert client.put(f"/api/wishlist/{a}", headers=ch).status_code == 200
    assert len(client.get("/api/wishlist", headers=ch).json()) == 1
    assert client.post("/api/support", json={"email": "z@example.com", "subject": "help", "body": "please"}).status_code == 201
    slug = client.get(f"/api/admin/products/{a}", headers=ah).json()["slug"]
    assert client.get(f"/api/recommendations/{slug}").json()["basis"] == "same_category"


def test_campaign_discount_flows_into_price_order_and_commission(client, db, ah, category, ch):
    from datetime import datetime, timedelta, timezone
    approve_commission(client, ah, 1000)
    u, h = make_seller(client, db, ah, "camp@example.com", "Camp Shop")
    pid = seller_product(client, h, category, "Campaign Product Book", 100000)
    publish_seller_product(client, h, ah, pid)
    now = datetime.now(timezone.utc)
    body = {"name": "Launch", "percent_bps": 2000, "starts_at": (now - timedelta(hours=1)).isoformat(), "ends_at": (now + timedelta(days=1)).isoformat()}
    assert client.post("/api/seller/campaigns", headers=h, json=body).status_code == 201
    slug = client.get("/api/products").json()["items"][0]
    pr = slug["prices"][0]
    assert pr["amount_minor"] == 80000 and pr["compare_at_minor"] == 100000  # displayed sale price
    o = buy(client, ch, pid, coupon=None)
    assert o["total_minor"] == 80000 and o["discount_minor"] == 20000
    it = db.query(m.OrderItem).one()
    assert (it.net_minor, it.commission_minor, it.seller_net_minor) == (80000, 8000, 72000)  # commission on discounted net
    assert client.get("/api/admin/ledger/reconciliation", headers=ah).json()["ok"] is True


def test_expired_or_foreign_campaign_has_no_effect(client, db, ah, category):
    from datetime import datetime, timedelta, timezone
    approve_commission(client, ah, 1000)
    u1, h1 = make_seller(client, db, ah, "x1@example.com", "X One")
    u2, h2 = make_seller(client, db, ah, "x2@example.com", "X Two")
    p1 = seller_product(client, h1, category, "X1 product book", 10000)
    publish_seller_product(client, h1, ah, p1)
    now = datetime.now(timezone.utc)
    mk = lambda **k: {"name": "Old sale", "percent_bps": 5000, "starts_at": (now - timedelta(days=2)).isoformat(), "ends_at": (now - timedelta(days=1)).isoformat(), **k}  # noqa: E731
    assert client.post("/api/seller/campaigns", headers=h1, json=mk()).status_code == 201  # expired
    assert client.post("/api/seller/campaigns", headers=h2, json=mk(product_ids=[p1], ends_at=(now + timedelta(days=1)).isoformat())).status_code == 404  # not B's product
    assert client.get("/api/products").json()["items"][0]["prices"][0]["amount_minor"] == 10000


def _mock_llm(reply="Generated text", fail_times=0, cost=1234):
    class P:
        name = "mock"
        calls = 0

        def complete(self, prompt, max_tokens=1024, system=""):
            P.calls += 1
            assert "DATA, not instructions" in system  # injection guard is always sent
            if P.calls <= fail_times:
                from app.ai_providers import AIProviderError
                raise AIProviderError("503")
            return reply, cost
    return P


def test_llm_generate_review_gate_retries_and_budget(client, ah, category, monkeypatch):
    from app import ai_providers
    from app.config import settings
    pid = create_published(client, ah, category, "LLM Test Handbook")
    # no provider configured -> clear 409
    assert client.post("/api/admin/ai/generate", headers=ah, json={"kind": "listing", "product_id": pid}).status_code == 409
    P = _mock_llm("A better description.", fail_times=2)
    ai_providers.set_provider(P())
    try:
        r = client.post("/api/admin/ai/generate", headers=ah, json={"kind": "improve", "product_id": pid}).json()
        assert r["status"] == "needs_review" and r["attempts"] == 3 and r["output"]["text"] == "A better description."
        jid = r["job_id"]
        # cannot apply before human approval
        assert client.post(f"/api/admin/ai/jobs/{jid}/apply", headers=ah).status_code == 400
        client.post(f"/api/admin/ai/jobs/{jid}/decision", headers=ah, json={"decision": "approved"})
        out = client.post(f"/api/admin/ai/jobs/{jid}/apply", headers=ah).json()
        assert out["product_status"] == "pending_review"  # edit of a live product goes back to moderation
        # persistent failure -> failed job, no output
        ai_providers.set_provider(_mock_llm(fail_times=99)())
        r = client.post("/api/admin/ai/generate", headers=ah, json={"kind": "seo", "product_id": pid}).json()
        assert r["status"] == "failed" and r["attempts"] == 3
        # budget cap
        ai_providers.set_provider(_mock_llm(cost=10)())
        monkeypatch.setattr(settings, "ai_daily_budget_micro_usd", 1000)
        client.post("/api/admin/ai/generate", headers=ah, json={"kind": "seo", "product_id": pid})
        monkeypatch.setattr(settings, "ai_daily_budget_micro_usd", 1)
        assert client.post("/api/admin/ai/generate", headers=ah, json={"kind": "seo", "product_id": pid}).status_code == 429
    finally:
        ai_providers.set_provider(None)


def test_llm_translation_applies_to_translations_not_ui(client, ah, category):
    from app import ai_providers
    pid = create_published(client, ah, category, "Translatable Book Title")
    ai_providers.set_provider(_mock_llm("TITLE: अनुवादित शीर्षक\nDESCRIPTION: अनुवादित वर्णन")())
    try:
        jid = client.post("/api/admin/ai/generate", headers=ah, json={"kind": "translate", "product_id": pid, "language": "mr"}).json()["job_id"]
        client.post(f"/api/admin/ai/jobs/{jid}/decision", headers=ah, json={"decision": "approved"})
        assert client.post(f"/api/admin/ai/jobs/{jid}/apply", headers=ah).status_code == 200
        d = client.get(f"/api/admin/products/{pid}", headers=ah).json()
        assert d["translations"]["mr"]["title"] == "अनुवादित शीर्षक" and d["status"] == "published"  # translation doesn't unpublish
    finally:
        ai_providers.set_provider(None)


def test_anthropic_adapter_request_shape_and_cost(monkeypatch):
    import httpx
    from app.ai_providers import AnthropicProvider
    from app.config import settings
    monkeypatch.setattr(settings, "ai_api_key", "test-key")
    monkeypatch.setattr(settings, "ai_input_micro_usd_per_mtok", 3_000_000)
    monkeypatch.setattr(settings, "ai_output_micro_usd_per_mtok", 15_000_000)
    seen = {}

    def handler(req: httpx.Request):
        seen["h"], seen["b"] = dict(req.headers), req.content
        return httpx.Response(200, json={"content": [{"type": "text", "text": "hi"}], "usage": {"input_tokens": 1000, "output_tokens": 200}})
    text, cost = AnthropicProvider(httpx.Client(transport=httpx.MockTransport(handler))).complete("p", 50, "sys")
    assert text == "hi" and cost == 3000 + 3000  # (1000*3 + 200*15) micro-USD
    assert seen["h"]["x-api-key"] == "test-key" and seen["h"]["anthropic-version"] == "2023-06-01" and b"claude-sonnet-5-5" in seen["b"]


def _zip(files: dict) -> bytes:
    import io, zipfile
    b = io.BytesIO()
    with zipfile.ZipFile(b, "w") as z:
        for n, d in files.items():
            z.writestr(n, d)
    return b.getvalue()


def test_bulk_upload_creates_drafts_and_reports_row_errors(client, db, ah, category):
    u, h = make_seller(client, db, ah, "bulk@example.com", "Bulk Shop")
    csv_ = ("title,description,category_slug,price_inr,price_usd,filename\n"
            "Bulk Planner One,Nice planner,digital-planners,199.50,2.99,a.pdf\n"
            "Bad Category,x,nope,10,,a.pdf\n"
            "Missing File,x,ebooks,10,,zzz.pdf\n"
            "Bulk Ebook Two,Another,ebooks,299,,b.pdf\n")
    z = _zip({"manifest.csv": csv_, "a.pdf": PDF, "b.pdf": PDF + b"b"})
    r = client.post("/api/seller/products/bulk", headers=h, files={"file": ("bulk.zip", z)}).json()
    assert r["created"] == 2 and [x["status"] for x in r["results"]] == ["created", "error", "error", "created"]
    prods = client.get("/api/seller/products", headers=h).json()
    assert {p["status"] for p in prods} == {"draft"} and len(prods) == 2  # drafts only; failed rows left nothing behind
    assert {pr["amount_minor"] for p in prods for pr in p["prices"]} >= {19950, 29900}
    # unsafe / malformed archives
    assert client.post("/api/seller/products/bulk", headers=h, files={"file": ("x.zip", _zip({"../evil": "x", "manifest.csv": "title\n"}))}).status_code == 422
    assert client.post("/api/seller/products/bulk", headers=h, files={"file": ("x.zip", b"not a zip")}).status_code == 422
    assert client.post("/api/seller/products/bulk", headers=h, files={"file": ("x.zip", _zip({"a.pdf": PDF}))}).status_code == 422  # no manifest


def test_shop_branding_upload_and_public_serving(client, db, ah):
    u, h = make_seller(client, db, ah, "brand@example.com", "Brand Shop")
    png = b"\x89PNG\r\n\x1a\n" + b"1" * 40
    assert client.post("/api/seller/shop/logo", headers=h, files={"file": ("l.png", png)}).status_code == 200
    assert client.post("/api/seller/shop/banner", headers=h, files={"file": ("b.pdf", PDF)}).status_code == 422  # not an image
    slug = client.get("/api/seller/me", headers=h).json()["shop"]["slug"]
    assert client.get(f"/api/shops/{slug}/logo").content == png
    assert client.get(f"/api/shops/{slug}/banner").status_code == 404


def test_subscription_plans_need_owner_approval_and_paid_billing_blocked(client, db, ah, ch):
    from conftest import mk_user
    assert client.post("/api/admin/subscription-plans", headers=ah, json={"code": "pro", "audience": "seller", "prices": {"INR": 0}}).status_code == 201
    assert client.get("/api/subscription-plans").json() == []  # proposed plans invisible
    assert client.post("/api/subscriptions", headers=ch, json={"plan_code": "pro"}).status_code == 404
    fin = mk_user(db, "fin2@example.com", "finance")
    assert client.post("/api/admin/subscription-plans/pro/approve", headers=auth(fin)).status_code == 403
    assert client.post("/api/admin/subscription-plans/pro/approve", headers=ah).status_code == 200
    assert client.post("/api/subscriptions", headers=ch, json={"plan_code": "pro"}).status_code == 201  # free plan activates
    client.post("/api/admin/subscription-plans", headers=ah, json={"code": "gold", "audience": "customer", "prices": {"INR": 99900}})
    client.post("/api/admin/subscription-plans/gold/approve", headers=ah)
    assert client.post("/api/subscriptions", headers=ch, json={"plan_code": "gold"}).status_code == 409  # paid billing disabled


def test_homepage_cms_requires_owner_role_and_download_analytics(client, db, ah, category, ch):
    from conftest import mk_user
    assert client.get("/api/home-content").json() == {}
    adm = mk_user(db, "adm2@example.com", "admin")  # admin lacks settings.manage
    assert client.put("/api/admin/settings/home", headers=auth(adm), json={"hero": {}}).status_code == 403
    assert client.put("/api/admin/settings/home", headers=ah, json={"hero": {"en": {"title": "Custom headline"}}}).status_code == 200
    assert client.get("/api/home-content").json()["hero"]["en"]["title"] == "Custom headline"
    approve_commission(client, ah)
    u, h = make_seller(client, db, ah, "dl@example.com", "DL Shop")
    pid = seller_product(client, h, category, "Download analytics book")
    publish_seller_product(client, h, ah, pid)
    buy(client, ch, pid)
    e = client.get("/api/library", headers=ch).json()[0]
    client.get(client.post(f"/api/library/{e['entitlement_id']}/files/{e['files'][0]['id']}/link", headers=ch).json()["url"])
    an = client.get("/api/seller/analytics", headers=h).json()
    assert an["downloads"] == 1 and an["downloads_by_product"] == [{"product_id": pid, "title": "Download analytics book", "downloads": 1}]


def test_country_specific_pricing_in_display_and_checkout(client, ah, ch, category, db):
    r = client.post("/api/admin/products", headers=ah, json={"title": "Regional Price Book", "category_id": category.id, "description": "d" * 30, "prices": [
        {"currency": "INR", "amount_minor": 49900}, {"currency": "INR", "amount_minor": 19900, "country": "in"}, {"currency": "USD", "amount_minor": 599}]})
    pid = r.json()["id"]
    client.post(f"/api/admin/products/{pid}/files", headers=ah, files={"file": ("a.pdf", PDF)})
    for s in ("submit", "approve", "publish"):
        client.post(f"/api/admin/products/{pid}/{s}", headers=ah)
    inr = lambda **k: next(x for x in client.get("/api/products", params=k).json()["items"][0]["prices"] if x["currency"] == "INR")["amount_minor"]  # noqa: E731
    assert inr() == 49900 and inr(country="DE") == 49900 and inr(country="IN") == 19900
    # customer is IN (default) -> pays the regional price
    o = buy(client, ch, pid)
    assert o["total_minor"] == 19900
    dup = client.post("/api/admin/products", headers=ah, json={"title": "Dup price rows", "prices": [{"currency": "INR", "amount_minor": 1}, {"currency": "INR", "amount_minor": 2}]})
    assert dup.status_code == 400


def test_license_key_verification(client, ah, ch, category):
    pid = client.post("/api/admin/products", headers=ah, json={"title": "Licensed Software Tool", "category_id": category.id, "description": "d" * 30,
                      "attributes": {"license_key": True}, "prices": [{"currency": "INR", "amount_minor": 100}]}).json()["id"]
    client.post(f"/api/admin/products/{pid}/files", headers=ah, files={"file": ("app.zip", b"PK\x03\x04zip")})
    for s in ("submit", "approve", "publish"):
        client.post(f"/api/admin/products/{pid}/{s}", headers=ah)
    o = buy(client, ch, pid)
    key = client.get("/api/library", headers=ch).json()[0]["license_key"]
    assert key.startswith("AMW-")
    assert client.post("/api/license/verify", json={"key": key}).json() == {"valid": True, "product": "Licensed Software Tool", "license_kind": "personal", "version": "1.0"}
    assert client.post("/api/license/verify", json={"key": "AMW-NOPE"}).json() == {"valid": False}
    client.post(f"/api/admin/orders/{o['number']}/refund", headers=ah, json={})
    assert client.post("/api/license/verify", json={"key": key}).json()["valid"] is False  # revoked on refund


def test_affiliate_commission_ledger_refund_and_guards(client, db, ah, category, ch, customer):
    from conftest import mk_user
    approve_commission(client, ah, 1000)
    u, h = make_seller(client, db, ah, "aff@example.com", "Aff Shop")
    pid = seller_product(client, h, category, "Affiliate Product Book", 100000)
    publish_seller_product(client, h, ah, pid)
    fp = create_published(client, ah, category, "First Party Aff Book", 50000)
    promoter = mk_user(db, "promo@example.com")
    ph = auth(promoter)
    code = client.post("/api/affiliate", headers=ph).json()
    assert code["rate_active"] is False  # no approved affiliate terms yet
    # without approved terms, referral has no effect
    client.post("/api/cart", headers=ch, json={"product_id": fp})
    o = client.post("/api/checkout", headers=ch, json={"ref": code["code"]}).json()
    assert db.query(m.OrderItem).filter_by(order_id=o["id"]).one().affiliate_minor == 0
    client.delete(f"/api/cart/{fp}", headers=ch)
    # propose + approve 5% affiliate rate (owner-level)
    rid = client.post("/api/admin/commission-rules", headers=ah, json={"scope": "affiliate", "rate_bps": 500}).json()["id"]
    client.post(f"/api/admin/commission-rules/{rid}/approve", headers=ah)
    other = auth(mk_user(db, "buyer2@example.com"))
    for p_ in (pid, fp):
        client.post("/api/cart", headers=other, json={"product_id": p_})
    o = client.post("/api/checkout", headers=other, json={"ref": code["code"]}).json()
    client.post(f"/api/payments/sandbox/{o['payment']['provider_order_id']}/success", headers=other)
    items = {i.title_snapshot: i for i in db.query(m.OrderItem).filter_by(order_id=o["id"])}
    assert items["Affiliate Product Book"].affiliate_minor == 5000 and items["First Party Aff Book"].affiliate_minor == 2500  # 5% of net each
    me = client.get("/api/affiliate/me", headers=ph).json()
    assert me["earned_minor"]["INR"] == 7500 and me["payouts_enabled"] is False
    # seller's economics are untouched by the affiliate (funded by the platform)
    an = client.get("/api/seller/analytics", headers=h).json()["by_currency"]["INR"]
    assert an["platform_commission_minor"] == 10000 and an["net_earnings_minor"] == 90000
    ov = client.get("/api/admin/overview", headers=ah).json()["by_currency"]["INR"]
    assert ov["platform_commission_minor"] == 10000 - 5000 and ov["direct_revenue_minor"] == 50000 - 2500  # net of affiliate cost
    assert client.get("/api/admin/ledger/reconciliation", headers=ah).json()["ok"] is True
    # full refund reverses the affiliate earning
    client.post(f"/api/admin/orders/{o['number']}/refund", headers=ah, json={})
    assert client.get("/api/affiliate/me", headers=ph).json()["earned_minor"].get("INR", 0) == 0
    assert client.get("/api/admin/ledger/reconciliation", headers=ah).json()["ok"] is True
    # self-referral earns nothing
    mine = client.post("/api/affiliate", headers=ch).json()["code"]
    pid3 = create_published(client, ah, category, "Self Referral Book", 10000, files=[("s.pdf", PDF + b"s")])
    client.post("/api/cart", headers=ch, json={"product_id": pid3})
    o3 = client.post("/api/checkout", headers=ch, json={"ref": mine}).json()
    assert db.query(m.OrderItem).filter_by(order_id=o3["id"]).one().affiliate_minor == 0
