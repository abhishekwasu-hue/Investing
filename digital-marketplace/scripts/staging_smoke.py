"""Runs INSIDE the api container of a staging/CI stack: a full sandbox purchase over real HTTP (localhost:8000) — create staff + customer straight in the
database (no mail, no UI), publish a product, buy, pay (sandbox), download, verify bytes, refund, reconcile. Exits non-zero on any failure.
  docker compose -p amw-staging -f docker-compose.staging.yml --env-file .env.staging exec -T api python /srv/scripts_staging_smoke.py   (copied by CI)"""
import hashlib, io, secrets, sys
import httpx
from pypdf import PdfWriter
from app import models as m
from app.db import SessionLocal
from app.security import hash_password, make_token, new_totp_secret, totp_code
from app.seed import seed_categories, seed_core

BASE = "http://localhost:8000"
TAG = secrets.token_hex(3)  # unique users per run: the smoke test can be repeated on the same staging database
w = PdfWriter(); [w.add_blank_page(200, 200) for _ in range(3)]; buf = io.BytesIO(); w.write(buf); PDF = buf.getvalue()
with SessionLocal() as db:
    seed_core(db); seed_categories(db)
    adm = m.User(email=f"staging-root-{TAG}@example.com", password_hash=hash_password("x" * 20), role="super_admin"); cus = m.User(email=f"staging-buyer-{TAG}@example.com", password_hash=hash_password("x" * 20))
    db.add_all([adm, cus]); db.commit(); ah = {"Authorization": "Bearer " + make_token(adm.id, 0, True)}; ch = {"Authorization": "Bearer " + make_token(cus.id, 0, False)}
# --- security properties of the staging stack (real ClamAV, MFA, cookies) ---
with SessionLocal() as db:
    mfa_admin = m.User(email=f"staging-mfa-{TAG}@example.com", password_hash=hash_password("y" * 20), role="super_admin", mfa_enabled=True, mfa_secret=new_totp_secret())
    db.add(mfa_admin); db.commit(); mfa_secret = mfa_admin.mfa_secret
st = httpx.get(f"{BASE}/api/admin/scanner/status", headers=ah).json()
assert st["configured"] and st["reachable"] and st.get("signatures_fresh"), f"scanner not ready/fresh: {st}"
print("scanner:", st["version"], "signature age days:", st.get("signature_age_days"))
no_mfa = {"Authorization": "Bearer " + make_token(adm.id, 0, False)}
assert httpx.get(f"{BASE}/api/admin/overview", headers=no_mfa).status_code in (401, 403), "admin API reachable without MFA"
r = httpx.post(f"{BASE}/api/auth/login", json={"email": f"staging-mfa-{TAG}@example.com", "password": "y" * 20})
assert r.status_code in (401, 403, 422) and "access_token" not in r.text, "MFA admin logged in without a one-time code"
r = httpx.post(f"{BASE}/api/auth/login", json={"email": f"staging-mfa-{TAG}@example.com", "password": "y" * 20, "otp": totp_code(mfa_secret)})
assert r.status_code == 200, r.text
cookies = [h for h in r.headers.get_list("set-cookie")]
assert cookies and all("secure" in c.lower() for c in cookies) and any("httponly" in c.lower() for c in cookies), f"cookies not secure/httponly: {cookies}"
cat = next(c for c in httpx.get(f"{BASE}/api/categories").json() if c["slug"] == "ebooks")
ok = lambda r, code=200, what="": (r.status_code == code) or sys.exit(f"FAIL {what}: {r.status_code} {r.text[:200]}")  # noqa: E731
pid = httpx.post(f"{BASE}/api/admin/products", headers=ah, json={"title": f"Staging smoke book {TAG}", "category_id": cat["id"], "description": "d" * 40, "prices": [{"currency": "INR", "amount_minor": 49900}]}).json()["id"]
import zipfile
zb = io.BytesIO()
with zipfile.ZipFile(zb, "w") as z:
    z.writestr("eicar.com", b"X5O!P%@AP[4\\PZX54(P^)7CC)7}$EICAR-STANDARD-ANTIVIRUS-TEST-FILE!$H+H*")  # standard AV test string, harmless
bad = httpx.post(f"{BASE}/api/admin/products/{pid}/files", headers=ah, files={"file": ("eicar.zip", zb.getvalue())})
assert bad.status_code == 422 and "malware signature" in bad.text, f"ZIP-wrapped EICAR was not rejected by ClamAV: {bad.status_code} {bad.text[:200]}"
logs = httpx.get(f"{BASE}/api/admin/audit-logs?action=file.scan", headers=ah).json()
assert logs and "Eicar" in str(logs[0]["detail"]) and logs[0]["detail"]["result"] == "infected", f"rejection not audited with the signature name: {logs[:1]}"
up = httpx.post(f"{BASE}/api/admin/products/{pid}/files", headers=ah, files={"file": ("s.pdf", PDF)}); ok(up, 201, "upload")
assert up.json()["scan_status"] == "clean", f"clean file not scanned clean by real ClamAV: {up.json()}"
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
# --- leave the staging site clean: nothing published, no usable test accounts (they carry passwords that are visible in the repository) ---
ok(httpx.post(f"{BASE}/api/admin/products/{pid}/archive", headers=ah), 200, "archive the smoke product")
listing = httpx.get(f"{BASE}/api/products?q=Staging smoke book").json()
items = listing.get("items", listing) if isinstance(listing, dict) else listing
assert not any(f"Staging smoke book {TAG}" in str(i.get("title", "")) for i in items), "smoke product still public after archive"
import secrets as _s
with SessionLocal() as db:
    for u in db.query(m.User).filter(m.User.email.in_([f"staging-root-{TAG}@example.com", f"staging-buyer-{TAG}@example.com", f"staging-mfa-{TAG}@example.com"])):
        u.is_active = False; u.password_hash = hash_password(_s.token_urlsafe(32)); u.mfa_enabled = False; u.mfa_secret = None; u.token_version += 1
    db.commit()
r = httpx.post(f"{BASE}/api/auth/login", json={"email": f"staging-mfa-{TAG}@example.com", "password": "y" * 20})
assert r.status_code in (401, 403), f"deactivated smoke account can still log in: {r.status_code}"
assert httpx.get(f"{BASE}/api/admin/overview", headers=ah).status_code in (401, 403), "deactivated smoke admin token still works"
print("STAGING SMOKE PASSED: publish -> buy (sandbox) -> download (hash verified) -> refund -> revoked -> ledger balanced")
