"""Seed a LOCAL THROW-AWAY database for the visual review (never run against a real database).
Real data: the EB001-EB010 books and covers from the Factory folder, imported as DRAFTS; only the Business E-book Set is marked published IN THIS LOCAL DB so the storefront can be shown.
Sandbox data (clearly labelled): test accounts, a test seller with two 'Sandbox sample' products, orders/refund/tickets/coupon/review created through the real API with the sandbox payment provider.
Env: AMW_DATABASE_URL (…/amw_review), AMW_STORAGE_ROOT, FACTORY_EBOOKS_DIR, optional AMW_CLAMD_HOST. Prints the account list (test passwords only)."""
import io, json, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "backend"))
assert "amw_review" in os.environ["AMW_DATABASE_URL"], "refusing to run outside the review database"
os.environ["AMW_ENV"] = "development"; os.environ["AMW_RATE_LIMIT_PER_MINUTE"] = "100000"
from datetime import datetime, timezone
from fastapi.testclient import TestClient
from pypdf import PdfWriter
from sqlalchemy import text
from app import models as m
from app.db import Base, SessionLocal, engine
from app.main import app
from app.security import hash_password, make_token
from app.seed import seed_categories, seed_core
from app.services.factory_adapter import import_book_set

with engine.begin() as c:
    c.execute(text("DROP SCHEMA public CASCADE; CREATE SCHEMA public;"))
Base.metadata.create_all(engine)
SECRET = "JBSWY3DPEHPK3PXP"; PW = "review-password-1"
def user(db, email, role="customer", name=None, mfa=False):
    u = m.User(email=email, password_hash=hash_password(PW), role=role, display_name=name or email.split("@")[0], email_verified_at=datetime.now(timezone.utc), **({"mfa_enabled": True, "mfa_secret": SECRET} if mfa else {}))
    db.add(u); db.commit(); db.refresh(u); return u
def auth(u, mfa=True): return {"Authorization": f"Bearer {make_token(u.id, u.token_version, mfa)}"}
def pdf(pages=6, w=420, h=560):
    wr = PdfWriter(); [wr.add_blank_page(w, h) for _ in range(pages)]; b = io.BytesIO(); wr.write(b); return b.getvalue()
with SessionLocal() as db:
    seed_core(db); seed_categories(db)
    admin = user(db, "admin@example.com", "super_admin", "Review Admin", mfa=True)
    cust = user(db, "customer@example.com", "customer", "Asha Customer")
    cust2 = user(db, "buyer2@example.com", "customer", "Ravi Buyer")
    sel = user(db, "seller@example.com", "customer", "Sana Seller")
    ids = dict(admin=admin.id, cust=cust.id, cust2=cust2.id, sel=sel.id)
    rep = import_book_set(db, os.environ["FACTORY_EBOOKS_DIR"], None)
    b = db.get(m.Product, rep["bundle"]["product_id"]); setid = b.id; setslug = b.slug
    b.attributes = {**b.attributes, "publication_blockers": []}; b.status, b.is_featured, b.published_at = "published", True, datetime.now(timezone.utc); db.commit()
with SessionLocal() as db:
    admin, cust, cust2, sel = [db.get(m.User, ids[k]) for k in ("admin", "cust", "cust2", "sel")]
    ah, ch, c2, sh = auth(admin), auth(cust), auth(cust2), auth(sel)
cl = TestClient(app)
def ok(r, code=200):
    assert r.status_code == code, (r.request.method, r.request.url, r.status_code, r.text[:300]); return r.json() if r.content else None
cats = {c["slug"]: c["id"] for c in cl.get("/api/categories").json()}
# commission rule (owner-approved scope) so seller sales show commission
rid = ok(cl.post("/api/admin/commission-rules", headers=ah, json={"scope": "global", "rate_bps": 1000}), 201)["id"]; ok(cl.post(f"/api/admin/commission-rules/{rid}/approve", headers=ah))
# test seller: register, KYC, approve, shop
ok(cl.post("/api/seller/register", headers=sh, json={"legal_name": "Sandbox Studio LLP"}), 201); ok(cl.post("/api/seller/kyc", headers=sh, json={"pan_last4": "1234"}))
sid = [s for s in cl.get("/api/admin/sellers", headers=ah).json()][-1]["id"]; ok(cl.post(f"/api/admin/sellers/{sid}/decision", headers=ah, json={"decision": "approve"}))
shop = ok(cl.post("/api/seller/shop", headers=sh, json={"name": "Sandbox Studio (test seller)"}), 201)
def sprod(title, price, cat, publish=True, submit=True):
    pid = ok(cl.post("/api/seller/products", headers=sh, json={"title": title, "description": "Sandbox sample product created for the visual review. Not a real catalogue item. " * 3, "category_id": cats[cat], "prices": [{"currency": "INR", "amount_minor": price}]}), 201)["id"]
    ok(cl.post(f"/api/seller/products/{pid}/files", headers=sh, files={"file": (title.split("—")[-1].strip().replace(" ", "_") + ".pdf", pdf())}), 201)
    if submit:
        ok(cl.post(f"/api/seller/products/{pid}/submit", headers=sh))
        if publish:
            ok(cl.post(f"/api/admin/products/{pid}/approve", headers=ah)); ok(cl.post(f"/api/admin/products/{pid}/publish", headers=ah))
    return pid
p1 = sprod("Sandbox sample — Weekly Planner", 19900, "digital-planners"); p2 = sprod("Sandbox sample — Invoice Templates", 29900, "business-templates"); p3 = sprod("Sandbox sample — Pending Review Guide", 14900, "ebooks", publish=False); p4 = sprod("Sandbox sample — Draft Checklist", 9900, "ebooks", submit=False)
ok(cl.post("/api/seller/coupons", headers=sh, json={"code": "SANDBOX10", "kind": "percent", "value": 10}), 201)
# admin coupon
ok(cl.post("/api/admin/coupons", headers=ah, json={"code": "WELCOME75", "kind": "percent", "value": 10, "max_uses": 100}), 201)
def buy(h, pid, outcome="success", coupon=None):
    ok(cl.post("/api/cart", headers=h, json={"product_id": pid}), 201)
    o = ok(cl.post("/api/checkout", headers=h, json={"currency": "INR", "coupon_code": coupon}), 201)
    if o["status"] == "pending": ok(cl.post(f"/api/payments/sandbox/{o['payment']['provider_order_id']}/{outcome}", headers=h))
    return o
o1 = buy(ch, setid); o_failed = buy(ch, p1, "fail")
o2 = buy(ch, p2); o3 = buy(c2, p1, coupon="SANDBOX10"); o4 = buy(c2, p2)
ok(cl.post(f"/api/admin/orders/{o4['number']}/refund", headers=ah, json={}))  # refunded order for the Orders/Ledger views
# a pending (unpaid) order left in the cart for the checkout screenshots is done in the browser script
# wishlist, review, support, complaint
cl.put(f"/api/wishlist/{p1}", headers=ch)
cl.put(f"/api/wishlist/{setid}", headers=c2)
r = cl.post(f"/api/products/{setid}/reviews", headers=ch, json={"rating": 5, "body": "Very practical: clear chapters and useful templates. (sandbox review)"}); print("review", r.status_code)
cl.post(f"/api/products/{p1}/reviews", headers=c2, json={"rating": 4, "body": "Good planner, prints well. (sandbox review)"})
ok(cl.post("/api/support", headers=ch, json={"email": "customer@example.com", "subject": "Download link question", "body": "How many times can I download my files?", "order_number": o1["number"]}), 201)
cl.post("/api/support", json={"email": "guest@example.com", "subject": "Pre-sale question", "body": "Do you offer a GST invoice?"})
cl.post("/api/copyright-complaints", json={"product_slug": "sandbox-sample-weekly-planner", "name": "Sample Complainant", "email": "rights@example.com", "details": "Sandbox sample complaint for the review dashboard."})
with SessionLocal() as db:
    s = db.get(m.Product, setid); print("set:", s.slug, s.status)
json.dump({"set_slug": setslug, "set_id": setid, "p1": p1, "p2": p2, "p3": p3, "p4": p4, "order_set": o1["number"], "order_failed": o_failed["number"], "order_seller": o2["number"], "order_refunded": o4["number"], "shop_slug": shop.get("slug"),
           "accounts": {"admin": ["admin@example.com", PW, SECRET], "customer": ["customer@example.com", PW], "customer2": ["buyer2@example.com", PW], "seller": ["seller@example.com", PW]}}, open("/tmp/review_seed.json", "w"), indent=1)
print("review DB ready", open("/tmp/review_seed.json").read()[:400])

# --- extra accounts for review states (unverified e-mail; a user whose verification link is shown) ---
from app import emails
with SessionLocal() as db:
    user(db, "unverified@example.com", "customer", "Uma Unverified").email_verified_at = None; db.commit()
    v = user(db, "verifyme@example.com", "customer", "Vera Verify"); v.email_verified_at = None; db.commit(); db.refresh(v)
    s = json.load(open("/tmp/review_seed.json")); s["verify_token"] = emails.make_verify_token(v); s["accounts"]["unverified"] = ["unverified@example.com", PW]
    json.dump(s, open("/tmp/review_seed.json", "w"), indent=1)
