"""Run inside the api container while the clamav service is STOPPED: with AMW_REQUIRE_CLEAN_SCAN=true the platform must fail closed —
uploads are accepted into quarantine but cannot be submitted/published/delivered. Exits non-zero on any deviation."""
import io, secrets, sys
import httpx
from pypdf import PdfWriter
from app import models as m
from app.db import SessionLocal
from app.security import hash_password, make_token

BASE = "http://localhost:8000"; TAG = secrets.token_hex(3)
w = PdfWriter(); [w.add_blank_page(200, 200) for _ in range(2)]; buf = io.BytesIO(); w.write(buf); PDF = buf.getvalue()
with SessionLocal() as db:
    adm = m.User(email=f"fc-root-{TAG}@example.com", password_hash=hash_password("x" * 20), role="super_admin"); db.add(adm); db.commit()
    adm_id = adm.id; ah = {"Authorization": "Bearer " + make_token(adm_id, 0, True)}
st = httpx.get(f"{BASE}/api/admin/scanner/status", headers=ah).json()
assert st["configured"] and not st["reachable"], f"scanner should be unreachable for this test: {st}"
cat = next(c for c in httpx.get(f"{BASE}/api/categories").json() if c["slug"] == "ebooks")
pid = httpx.post(f"{BASE}/api/admin/products", headers=ah, json={"title": f"Fail closed {TAG}", "category_id": cat["id"], "description": "d" * 40, "prices": [{"currency": "INR", "amount_minor": 100}]}).json()["id"]
up = httpx.post(f"{BASE}/api/admin/products/{pid}/files", headers=ah, files={"file": ("a.pdf", PDF)})
assert up.status_code == 201 and up.json()["scan_status"] == "pending", f"file must be quarantined, got {up.status_code} {up.text[:200]}"
q = httpx.get(f"{BASE}/api/admin/quarantine", headers=ah).json()
assert any(x["id"] == up.json()["file_id"] for x in q), "file missing from the quarantine list"
sub = httpx.post(f"{BASE}/api/admin/products/{pid}/submit", headers=ah)
assert sub.status_code == 422 and "not scanned clean" in sub.text, f"unscanned file must block submission: {sub.status_code} {sub.text[:200]}"
httpx.post(f"{BASE}/api/admin/products/{pid}/archive", headers=ah)
import secrets as _s
from app.security import hash_password as _hp
with SessionLocal() as db:
    u = db.get(m.User, adm_id); u.is_active = False; u.password_hash = _hp(_s.token_urlsafe(32)); u.token_version += 1; db.commit()
print("FAIL-CLOSED OK: scanner down -> upload quarantined, product cannot be submitted or published")
