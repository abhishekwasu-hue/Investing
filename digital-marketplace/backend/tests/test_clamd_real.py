"""REAL ClamAV (clamd) integration. Runs only when AMW_TEST_CLAMD_HOST is set (CI job `clamav`). Prints timings used in docs/FINAL_SECURITY_AUDIT.md."""
import os
import time

import pytest

from app.config import settings
from app.services import scanner

pytestmark = pytest.mark.skipif(not os.environ.get("AMW_TEST_CLAMD_HOST"), reason="AMW_TEST_CLAMD_HOST not set (real clamd only in the CI clamav job)")


@pytest.fixture(autouse=True)
def real(monkeypatch):
    monkeypatch.setattr(settings, "clamd_host", os.environ["AMW_TEST_CLAMD_HOST"])
    monkeypatch.setattr(settings, "clamd_port", int(os.environ.get("AMW_TEST_CLAMD_PORT", "3310")))
    monkeypatch.setattr(settings, "clamd_timeout_seconds", 300)
    monkeypatch.setattr(settings, "clamd_stream_max_bytes", 200 * 1024 * 1024)


def test_status_and_signature_database():
    st = scanner.scanner_status()
    assert st["configured"] and st["reachable"] and st["version"].startswith("ClamAV")
    print("CLAMD VERSION:", st["version"])


def test_clean_and_eicar_and_timings():
    t = time.monotonic(); r = scanner.scan_bytes(b"%PDF-1.4\n" + b"hello world " * 1000); small = time.monotonic() - t
    assert r.status == "clean", r
    r = scanner.scan_bytes(scanner.EICAR)
    assert r.status == "infected" and "Eicar" in r.detail, r
    import io, zipfile
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, "w") as z:
        z.writestr("book.pdf", scanner.EICAR)
    r = scanner.scan_bytes(buf.getvalue())
    assert r.status == "infected", ("EICAR inside a ZIP must be caught", r)
    # Observation (not an assertion): ClamAV's EICAR signature is whole-file; embedded after a prefix it is not matched.
    print("EICAR with prefix/suffix ->", scanner.scan_bytes(b"prefix " + scanner.EICAR + b" suffix").status)
    for mb in (10, 50, 150):
        data = os.urandom(mb * 1024 * 1024)
        t = time.monotonic(); r = scanner.scan_bytes(data); dt = time.monotonic() - t
        assert r.status == "clean", (mb, r)
        print(f"SCAN {mb} MB random data: {dt:.2f}s ({mb / dt:.1f} MB/s)")
    print(f"SCAN tiny file: {small * 1000:.0f} ms")


def test_concurrent_scans_and_oversize_handling():
    from concurrent.futures import ThreadPoolExecutor
    payloads = [os.urandom(20 * 1024 * 1024) for _ in range(4)]
    t = time.monotonic()
    with ThreadPoolExecutor(4) as ex:
        res = list(ex.map(scanner.scan_bytes, payloads))
    print(f"4 concurrent 20 MB scans: {time.monotonic() - t:.2f}s")
    assert [r.status for r in res] == ["clean"] * 4
    # a file above our configured stream limit is refused by us (quarantine), never sent half-way
    settings.clamd_stream_max_bytes = 1024
    assert scanner.scan_bytes(os.urandom(4096)).status == "error"


def _zip(members):
    import io, zipfile
    b = io.BytesIO()
    with zipfile.ZipFile(b, "w", zipfile.ZIP_DEFLATED) as z:
        for n, d in members.items():
            z.writestr(n, d)
    return b.getvalue()


def test_archive_attacks_against_real_clamd(monkeypatch):
    """Decompression bombs, nesting and entry floods. Observations about raw clamd are printed (they motivated scanner.archive_policy)."""
    bomb = _zip({"zeros.bin": b"\0" * (300 * 1024 * 1024)})  # ~300 KB zip expanding to 300 MB
    assert len(bomb) < 2_000_000
    # 1) what clamd alone does with it (policy disabled for this probe)
    monkeypatch.setattr(scanner, "archive_policy", lambda data, depth=0: None)
    t = time.monotonic(); raw = scanner.scan_bytes(bomb); dt = time.monotonic() - t
    print(f"RAW CLAMD, 300 MB zero bomb ({len(bomb)} bytes zipped): {raw.status} {raw.detail!r} in {dt:.1f}s")
    monkeypatch.undo()
    monkeypatch.setattr(settings, "clamd_host", os.environ["AMW_TEST_CLAMD_HOST"])
    monkeypatch.setattr(settings, "clamd_port", int(os.environ.get("AMW_TEST_CLAMD_PORT", "3310")))
    monkeypatch.setattr(settings, "clamd_timeout_seconds", 300)
    monkeypatch.setattr(settings, "clamd_stream_max_bytes", 200 * 1024 * 1024)
    # 2) with the application policy in front: rejected instantly, never sent to clamd
    t = time.monotonic(); r = scanner.scan_bytes(bomb); dt = time.monotonic() - t
    assert r.status == "infected" and r.scanner == "policy" and dt < 5, (r, dt)
    print(f"POLICY, same bomb: {r.status} {r.detail!r} in {dt:.2f}s")
    # 3) nesting beyond the policy depth and an entry flood
    z = scanner.EICAR
    for _ in range(5):
        z = _zip({"n.zip": z})
    r = scanner.scan_bytes(z); assert r.status == "infected" and "nested" in r.detail
    flood = _zip({f"f{i}.txt": b"x" for i in range(6000)}); r = scanner.scan_bytes(flood); assert r.status == "infected" and "entries" in r.detail
    # 4) EICAR at policy-permitted depth is still detected by clamd inside archives
    z = _zip({"book.pdf": scanner.EICAR}); r = scanner.scan_bytes(z); assert r.status == "infected" and "Eicar" in r.detail, r
    z = _zip({"inner.zip": _zip({"x.txt": scanner.EICAR})}); r = scanner.scan_bytes(z); assert r.status == "infected" and "Eicar" in r.detail, r
    # 5) a legitimate large-but-sane archive is accepted
    import os as _os
    r = scanner.scan_bytes(_zip({"a.bin": _os.urandom(5 * 1024 * 1024), "b.txt": b"hello " * 1000})); assert r.status == "clean", r


def test_signature_database_is_fresh_on_the_real_scanner():
    st = scanner.scanner_status()
    print("SIGNATURES:", st["version"], "age days:", st.get("signature_age_days"), "fresh:", st.get("signatures_fresh"))
    assert st["reachable"] and st["signatures_fresh"], st
