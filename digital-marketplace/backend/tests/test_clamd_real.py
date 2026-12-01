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
