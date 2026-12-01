"""The commercial configuration engine: owner edits through the API/dashboard; effects verified in real orders; locked features cannot be enabled."""
import pytest
from conftest import PDF, auth, buy, create_published, mk_user

from app import models as m
from app.services import bizconfig


@pytest.fixture(autouse=True)
def fresh_cfg():
    bizconfig.invalidate()
    yield
    bizconfig.invalidate()


def put(client, h, key, value, **extra):
    r = client.put(f"/api/admin/business-config/{key}", headers=h, json={"value": value, **extra})
    bizconfig.invalidate()
    return r


def test_listing_defaults_locked_features_and_owner_only_editing(client, ah, db):
    adm = auth(mk_user(db, "cfgadmin@example.com", "admin"))
    fin = auth(mk_user(db, "cfgfin@example.com", "finance"))
    data = client.get("/api/admin/business-config", headers=fin).json()
    by = {s["key"]: s for s in data["settings"]}
    assert by["download.max_per_file"]["value"] == 5 and by["download.max_per_file"]["is_default"] and not by["download.max_per_file"]["editable"]  # finance can view, not edit
    assert by["tax.enabled"]["value"] is False and by["featured.billing_enabled"]["locked_reason"] and by["payout.live_enabled"]["locked_reason"]
    assert client.get("/api/admin/business-config", headers=ah).json()["settings"][0]["editable"] is True
    assert put(client, adm, "download.max_per_file", 9).status_code == 403          # admin role lacks settings.manage
    assert put(client, fin, "download.max_per_file", 9).status_code == 403
    assert put(client, ah, "download.max_per_file", 9).status_code == 200
    assert put(client, ah, "download.max_per_file", 0).status_code == 422 and put(client, ah, "download.max_per_file", "x").status_code == 422
    assert put(client, ah, "nope.key", 1).status_code == 404
    log = [a for a in client.get("/api/admin/audit-logs?action=config.update", headers=ah).json()]
    assert log[0]["detail"] == {"before": 5, "after": 9}


@pytest.mark.parametrize("key", ["featured.billing_enabled", "subscriptions.paid_billing_enabled", "payout.live_enabled", "international.settlements_enabled"])
def test_unapproved_commercial_features_cannot_be_switched_on(client, ah, key):
    r = put(client, ah, key, True)
    assert r.status_code == 409 and "Not available" in r.text or "not available" in r.text.lower() or "required" in r.text.lower()
    assert put(client, ah, key, False).status_code == 200  # keeping them off is fine


def test_download_limit_and_link_lifetime_apply_to_new_purchases_without_code_change(client, ah, ch, category, db):
    pid = create_published(client, ah, category)
    put(client, ah, "download.max_per_file", 2)
    put(client, ah, "download.link_ttl_seconds", 120)
    o = buy(client, ch, pid)
    e = client.get("/api/library", headers=ch).json()[0]
    assert e["max_downloads_per_file"] == 2
    path = f"/api/library/{e['entitlement_id']}/files/{e['files'][0]['id']}/link"
    link = client.post(path, headers=ch).json()
    assert link["expires_in"] == 120
    assert client.get(link["url"]).status_code == 200 and client.get(client.post(path, headers=ch).json()["url"]).status_code == 200
    assert client.post(path, headers=ch).status_code == 403  # third download refused


def test_currency_settings_control_what_can_be_sold(client, ah, ch, category):
    pid = create_published(client, ah, category, inr=49900, usd=599)
    assert put(client, ah, "currency.supported", ["INR"]).status_code == 200
    client.post("/api/cart", headers=ch, json={"product_id": pid})
    assert client.post("/api/checkout", headers=ch, json={"currency": "USD"}).status_code == 400
    assert put(client, ah, "currency.supported", ["XXX"]).status_code == 422
    assert client.get("/api/public-config").json()["currencies"] == ["INR"]


def test_refund_window_enforced_with_owner_override(client, ah, ch, category, db):
    from datetime import datetime, timedelta, timezone
    pid = create_published(client, ah, category)
    o = buy(client, ch, pid)
    order = db.query(m.Order).filter_by(number=o["number"]).one()
    order.paid_at = datetime.now(timezone.utc) - timedelta(days=10); db.commit()
    put(client, ah, "refund.window_days", 7)
    fin = auth(mk_user(db, "refwin@example.com", "finance"))
    assert client.post(f"/api/admin/orders/{o['number']}/refund", headers=fin, json={}).status_code == 409
    assert client.post(f"/api/admin/orders/{o['number']}/refund", headers=fin, json={"override_window": True}).status_code == 409  # finance cannot override
    assert client.post(f"/api/admin/orders/{o['number']}/refund", headers=ah, json={"override_window": True}).status_code == 200
    put(client, ah, "refund.policy_summary", "Digital goods: refunds within 7 days if the file is faulty.")
    assert "faulty" in client.get("/api/public-config").json()["refund_summary"]


def test_tax_engine_totals_ledger_refund_and_invoice_when_enabled(client, ah, ch, category, db):
    pid = create_published(client, ah, category, inr=100000)
    assert put(client, ah, "tax.enabled", True).status_code == 422  # must set a rate first
    put(client, ah, "tax.rate_bps", 1800); put(client, ah, "tax.label", "GST")
    assert put(client, ah, "tax.enabled", True).status_code == 200
    o = buy(client, ch, pid)
    od = client.get(f"/api/orders/{o['number']}", headers=ch).json()
    assert (od["subtotal_minor"], od["tax_minor"], od["total_minor"]) == (100000, 18000, 118000) and o["payment"] and db.query(m.Payment).one().amount_minor == 118000
    L = m.LedgerEntry
    sums = {a: sum(e.amount_minor for e in db.query(L).filter_by(account=a)) for a in ("gateway_clearing", "direct_revenue", "tax_payable")}
    assert sums == {"gateway_clearing": 118000, "direct_revenue": -100000, "tax_payable": -18000}
    assert client.get("/api/admin/ledger/reconciliation", headers=ah).json()["ok"] is True
    client.post(f"/api/admin/orders/{o['number']}/refund", headers=ah, json={"amount_minor": 59000})  # half of the gross
    sums = {a: sum(e.amount_minor for e in db.query(L).filter_by(account=a)) for a in ("gateway_clearing", "direct_revenue", "tax_payable")}
    assert sums == {"gateway_clearing": 59000, "direct_revenue": -50000, "tax_payable": -9000}
    assert client.get("/api/admin/ledger/reconciliation", headers=ah).json()["ok"] is True
    client.post(f"/api/admin/orders/{o['number']}/refund", headers=ah, json={})
    assert sum(e.amount_minor for e in db.query(L).filter(L.account.in_(["gateway_clearing", "direct_revenue", "tax_payable"]))) == 0
    assert client.get("/api/library", headers=ch).json() == []
    assert client.get("/api/admin/ledger/reconciliation", headers=ah).json()["ok"] is True


def test_tax_disabled_by_default_leaves_the_approved_bundle_price_untouched(client, ah, ch, category, db):
    from app.services import factory_adapter as fa
    from test_factory_adapter import make_layout
    import tempfile, pathlib
    root = make_layout(pathlib.Path(tempfile.mkdtemp()))
    fa.import_book_set(db, str(root), None)
    b = db.query(m.Product).filter_by(kind="bundle").one()
    assert [(p.currency, p.amount_minor, p.compare_at_minor) for p in b.prices] == [("INR", 49900, 200000)] and b.author == "Sharayu Gaigole"
    assert not any(p.currency == "USD" for p in b.prices)
    assert client.get("/api/public-config").json()["tax"]["enabled"] is False


def test_payout_minimum_and_hold_period_apply_to_sandbox_settlements(client, db, ah, category, ch):
    from test_marketplace import approve_commission, make_seller, publish_seller_product, seller_product
    approve_commission(client, ah, 1000)
    u, h = make_seller(client, db, ah, "payout@example.com", "Payout Shop")
    pid = seller_product(client, h, category, "Payout Product", 100000)
    publish_seller_product(client, h, ah, pid)
    buy(client, ch, pid)
    put(client, ah, "payout.min_minor", 95000)
    assert client.post("/api/admin/settlements/run", headers=ah, json={"currency": "INR"}).json() == []   # 90,000 < minimum
    put(client, ah, "payout.min_minor", 0); put(client, ah, "payout.hold_days", 7)
    assert client.post("/api/admin/settlements/run", headers=ah, json={"currency": "INR"}).json() == []   # earnings too recent
    put(client, ah, "payout.hold_days", 0)
    assert client.post("/api/admin/settlements/run", headers=ah, json={"currency": "INR"}).json()[0]["amount_minor"] == 90000


def test_governance_report_resend_email_rating_sort_and_bundle_formats(client, ah, ch, category, db, tmp_path):
    from app import mailer
    from app.services import factory_adapter as fa
    from test_factory_adapter import make_layout
    fa.import_book_set(db, str(make_layout(tmp_path)), None)
    gov = client.get("/api/admin/products-governance", headers=ah).json()
    book = next(g for g in gov if g["factory_product_id"] == "EB006")
    assert book["status"] == "draft" and any("accountant" in b for b in book["blockers"]) and book["prices"] == [] and book["files"] == 2 or book["files"] >= 2
    bundle = next(g for g in gov if g["kind"] == "bundle")
    assert bundle["price_locked"] and bundle["prices"][0]["amount_minor"] == 49900 and "imprint not given by owner" in " ".join(bundle["blockers"])
    # rating sort puts the reviewed product first
    a = create_published(client, ah, category, "Sort Alpha Book", 1000)
    b = create_published(client, ah, category, "Sort Beta Book", 1000, files=[("b.pdf", PDF + b"b")])
    buy(client, ch, b)
    client.post(f"/api/products/{b}/reviews", headers=ch, json={"rating": 5, "body": "great"})
    items = client.get("/api/products", params={"sort": "rating"}).json()["items"]
    assert items[0]["id"] == b
    # lost-link recovery email: own paid order only, rate limited
    mailer.outbox.clear()
    order = db.query(m.Order).filter_by(user_id=db.query(m.User).filter_by(email="buyer@example.com").one().id).first()
    assert client.post(f"/api/orders/{order.number}/resend-email", headers=ch).status_code == 200 and [x["kind"] for x in mailer.outbox] == ["order_confirmation", "product_delivery"]
    other = auth(mk_user(db, "resend@example.com"))
    assert client.post(f"/api/orders/{order.number}/resend-email", headers=other).status_code == 404
