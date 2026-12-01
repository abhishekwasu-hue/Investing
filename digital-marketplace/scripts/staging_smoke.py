"""Runs INSIDE the api container of a staging/CI stack: a full sandbox purchase over real HTTP (localhost:8000) — create staff + customer straight in the
database (no mail, no UI), publish a product, buy, pay (sandbox), download, verify bytes, refund, reconcile. Exits non-zero on any failure.
  docker compose -p amw-staging -f docker-compose.staging.yml --env-file .env.staging exec -T api python /srv/scripts_staging_smoke.py   (copied by CI)"""
import hashlib, io, sys
import httpx
from pypdf import PdfWriter
from app import models as m
from app.db import SessionLocal
from app.security import hash_password, make_token
from app.seed import seed_categories, seed_core

BASE = "http://localhost:8000"
w = PdfWriter(); [w.add_blank_page(200, 200) for _ in range(3)]; buf = io.BytesIO(); w.write(buf); PDF = buf.getvalue()
with SessionLocal() as db:
    seed_core(db); seed_categories(db)
    adm = m.User(email="staging-root@example.com", password_hash=hash_password("x" * 20), role="super_admin"); cus = m.User(email="staging-buyer@example.com", password_hash=hash_password("x" * 20))
    db.add_all([adm, cus]); db.commit(); ah = {"Authorization": "Bearer " + make_token(adm.id, 0, True)}; ch = {"Authorization": "Bearer " + make_token(cus.id, 0, False)}
cat = next(c for c in httpx.get(f"{BASE}/api/categories").json() if c["slug"] == "ebooks")
ok = lambda r, code=200, what="": (r.status_code == code) or sys.exit(f"FAIL {what}: {r.status_code} {r.text[:200]}")  # noqa: E731
pid = httpx.post(f"{BASE}/api/admin/products", headers=ah, json={"title": "Staging smoke book", "category_id": cat["id"], "description": "d" * 40, "prices": [{"currency": "INR", "amount_minor": 49900}]}).json()["id"]
ok(httpx.post(f"{BASE}/api/admin/products/{pid}/files", headers=ah, files={"file": ("s.pdf", PDF)}), 201, "upload")
for s in ("submit", "approve", "publish"):
    ok(httpx.post(f"{BASE}/api/admin/products/{pid}/{s}", headers=ah), 200, s)
ok(httpx.post(f"{BASE}/api/cart", headers=ch, json={"product_id": pid}), 201, "cart")
o = httpx.post(f"{BASE}/api/checkout", headers=ch, json={"currency": "INR"}); ok(o, 201, "checkout"); o = o.json()
ok(httpx.post(f"{BASE}/api/payments/sandbox/{o['payment']['provider_order_id']}/success", headers=ch), 200, "sandbox pay (staging allows the sandbox provider)")
lib = httpx.get(f"{BASE}/api/library", headers=ch).json(); e = lib[0]; f = e["files"][0]
link = httpx.post(f"{BASE}/api/library/{e['entitlement_id']}/files/{f['id']}/link", headers=ch).json()["url"]
got = httpx.get(BASE + link, follow_redirects=True); ok(got, 200, "download")
assert hashlib.sha256(got.content).hexdigest() == f["sha256"] == hashlib.sha256(PDF).hexdigest(), "download hash mismatch"
ok(httpx.post(f"{BASE}/api/admin/orders/{o['number']}/refund", headers=ah, json={}), 200, "refund")
assert httpx.get(f"{BASE}/api/library", headers=ch).json() == [], "access not revoked"
assert httpx.get(f"{BASE}/api/admin/ledger/reconciliation", headers=ah).json()["ok"], "ledger unbalanced"
print("STAGING SMOKE PASSED: publish -> buy (sandbox) -> download (hash verified) -> refund -> revoked -> ledger balanced")
