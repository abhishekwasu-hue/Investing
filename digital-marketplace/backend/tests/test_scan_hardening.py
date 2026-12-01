"""Phase 9 scanner hardening: archive policy (decompression bombs, forged headers, nesting), total scan deadline, signature freshness,
concurrent uploads, bulk-upload limits. Uses the protocol-faithful fake clamd from test_malware_scan; the same policy is exercised against
a REAL clamd in tests/test_clamd_real.py (CI job `clamav`)."""
import io
import struct
import time
import zipfile
from concurrent.futures import ThreadPoolExecutor

from conftest import PDF
from test_malware_scan import FakeClamd, clamd, new_product, upload  # noqa: F401  (fixtures)

from app import models as m
from app.config import settings
from app.services import scanner


def mkzip(members: dict, compression=zipfile.ZIP_DEFLATED) -> bytes:
    b = io.BytesIO()
    with zipfile.ZipFile(b, "w", compression) as z:
        for n, d in members.items():
            z.writestr(n, d)
    return b.getvalue()


def test_clean_archives_pass_policy():
    assert scanner.archive_policy(PDF) is None
    assert scanner.archive_policy(mkzip({"book.epub": b"x" * 5000, "cover.jpg": b"\xff\xd8" + b"y" * 3000})) is None
    inner = mkzip({"a.txt": b"hello"})
    assert scanner.archive_policy(mkzip({"inner.zip": inner})) is None


def test_decompression_bomb_by_ratio_is_rejected_before_the_scanner(clamd, monkeypatch):
    monkeypatch.setattr(settings, "archive_ratio_min_bytes", 1024 * 1024)  # keep the test light: 30 MB of zeros, ratio ~1000
    bomb = mkzip({"zeros.bin": b"\0" * (30 * 1024 * 1024)})
    assert len(bomb) < 200_000
    r = scanner.scan_bytes(bomb)
    assert r.status == "infected" and "compression ratio" in r.detail and r.scanner == "policy"
    assert clamd.seen == []  # never reached clamd


def test_declared_size_limits_entries_and_nesting(clamd, monkeypatch):
    monkeypatch.setattr(settings, "archive_max_member_bytes", 10_000)
    assert "expands beyond" in scanner.scan_bytes(mkzip({"big.bin": b"a" * 20_000})).detail
    monkeypatch.setattr(settings, "archive_max_member_bytes", 200 * 1024 * 1024); monkeypatch.setattr(settings, "archive_max_total_bytes", 10_000)
    assert "total size" in scanner.scan_bytes(mkzip({"a": b"x" * 6000, "b": b"x" * 6000})).detail
    monkeypatch.setattr(settings, "archive_max_total_bytes", 400 * 1024 * 1024); monkeypatch.setattr(settings, "archive_max_entries", 5)
    assert "more than 5 entries" in scanner.scan_bytes(mkzip({f"f{i}": b"x" for i in range(6)})).detail
    monkeypatch.setattr(settings, "archive_max_entries", 5000)
    z = b"leaf"
    for _ in range(5):
        z = mkzip({"n.zip": z})
    assert "nested deeper" in scanner.scan_bytes(z).detail
    assert clamd.seen == []


def test_forged_header_and_corrupt_archives_are_rejected(clamd):
    data = bytearray(mkzip({"a.bin": b"A" * 50_000}))
    cd = data.rfind(b"PK\x01\x02")
    struct.pack_into("<I", data, cd + 24, 10)  # central directory claims 10 bytes; real content is 50,000
    r = scanner.scan_bytes(bytes(data))
    assert r.status == "infected" and ("corrupt" in r.detail or "larger than" in r.detail)
    trunc = mkzip({"a.bin": b"B" * 50_000})
    assert scanner.scan_bytes(trunc[: len(trunc) // 2]).status == "clean"  # no central directory = not a zip any more: handed to the scanner as opaque bytes
    flipped = bytearray(mkzip({"a.bin": b"C" * 5000}, zipfile.ZIP_STORED)); flipped[40] ^= 0xFF  # content byte flipped -> CRC mismatch
    assert scanner.scan_bytes(bytes(flipped)).status == "infected"
    assert len(clamd.seen) == 1  # only the truncated (non-zip) blob reached the scanner


def test_total_scan_deadline_is_enforced(monkeypatch):
    f = FakeClamd("hang")
    monkeypatch.setattr(settings, "clamd_host", "127.0.0.1"); monkeypatch.setattr(settings, "clamd_port", f.port)
    monkeypatch.setattr(settings, "clamd_timeout_seconds", 1)
    t = time.monotonic(); r = scanner.scan_bytes(PDF); dt = time.monotonic() - t
    assert r.status == "error" and dt < 2.5, (r, dt)


def test_stale_signatures_fail_closed_only_when_scanning_is_mandatory(clamd, monkeypatch):
    stale = b"ClamAV 1.5.5/27000/Mon Jan 5 06:25:42 2026\0"
    orig = scanner._clamd
    monkeypatch.setattr(scanner, "_clamd", lambda cmd: stale if cmd == b"zVERSION\0" else orig(cmd))
    scanner._fresh_cache["t"] = 0
    monkeypatch.setattr(settings, "require_clean_scan", False)
    assert scanner.scan_bytes(PDF).status == "clean"  # advisory only when not mandatory
    scanner._fresh_cache["t"] = 0
    monkeypatch.setattr(settings, "require_clean_scan", True)
    r = scanner.scan_bytes(PDF)
    assert r.status == "error" and "days old" in r.detail
    st = scanner.scanner_status(); assert st["signatures_fresh"] is False and "fail closed" in st["note"]
    scanner._fresh_cache["t"] = 0


def test_signature_date_parsing():
    assert scanner.parse_signature_date("ClamAV 1.5.5/28196/Sun Nov 29 06:25:42 2026").year == 2026
    ok, why, age = scanner.signature_freshness(f"ClamAV 1/1/{time.strftime('%a %b %d %H:%M:%S %Y')}")
    assert ok and age == 0
    assert scanner.signature_freshness("garbage")[0] is False


def test_concurrent_uploads_are_each_scanned_and_classified(client, ah, category, clamd, db):
    pids = [new_product(client, ah, category, f"Concurrent Book {i}") for i in range(8)]
    payloads = [(PDF + bytes([i])) if i % 3 else (PDF + b"\n" + scanner.EICAR) for i in range(8)]

    def go(i):
        return upload(client, ah, pids[i], f"f{i}.pdf", payloads[i]).status_code
    with ThreadPoolExecutor(8) as ex:
        codes = list(ex.map(go, range(8)))
    assert codes == [422 if i % 3 == 0 else 201 for i in range(8)]  # infected rejected, clean stored; no cross-contamination
    assert db.query(m.ProductFile).count() == sum(1 for i in range(8) if i % 3)
    assert {f.scan_status for f in db.query(m.ProductFile)} == {"clean"}
    assert len(clamd.seen) == 8


def test_bulk_upload_size_limits(client, db, ah, category, monkeypatch):
    from test_marketplace import _zip, make_seller
    u, h = make_seller(client, db, ah, "bulk2@example.com", "Bulk Shop Two")
    big_manifest = _zip({"manifest.csv": "title,description,category_slug,price_inr,price_usd,filename\n" + "x" * (1024 * 1024 + 10)})
    assert client.post("/api/seller/products/bulk", headers=h, files={"file": ("x.zip", big_manifest)}).status_code == 422
    monkeypatch.setattr(settings, "max_upload_bytes", 1000)
    z = _zip({"manifest.csv": "title,description,category_slug,price_inr,price_usd,filename\nT,d,ebooks,10,,a.pdf\n", "a.pdf": b"%PDF" + b"0" * 5000})
    assert client.post("/api/seller/products/bulk", headers=h, files={"file": ("x.zip", z)}).status_code == 422  # member above the per-file limit, rejected before reading it


def test_encrypted_zip_members_are_rejected(clamd):
    """A password-protected ZIP cannot be inspected by any scanner, so it must not be accepted as 'clean'."""
    d = bytearray(mkzip({"s.txt": b"secret" * 100}))
    d[d.find(b"PK\x03\x04") + 6] |= 1   # general-purpose flag bit 0 = encrypted (local header)
    d[d.rfind(b"PK\x01\x02") + 8] |= 1  # ... and central directory
    r = scanner.scan_bytes(bytes(d))
    assert r.status == "infected" and "encrypted" in r.detail and clamd.seen == []
