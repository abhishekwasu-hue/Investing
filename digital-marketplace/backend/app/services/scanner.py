"""Malware scanning (ClamAV clamd over TCP, INSTREAM protocol — https://docs.clamav.net/manual/Usage/ClamdProtocol.html).
Results: clean | infected | error (scanner failure/limit) | unscanned (no scanner configured; never treated as clean in hardened envs)."""
import io
import socket
import struct
import time
import zipfile
from dataclasses import dataclass
from datetime import datetime, timezone

from ..config import settings

EICAR = b"X5O!P%@AP[4\\PZX54(P^)7CC)7}$EICAR-STANDARD-ANTIVIRUS-TEST-FILE!$H+H*"
CHUNK = 64 * 1024


@dataclass
class ScanResult:
    status: str            # clean|infected|error|unscanned
    detail: str = ""       # signature name, error text, or note
    ms: int = 0
    scanner: str = "none"


def _clamd(cmd: bytes) -> bytes:
    s = socket.create_connection((settings.clamd_host, settings.clamd_port), timeout=settings.clamd_timeout_seconds)
    try:
        s.sendall(cmd)
        return s.recv(4096)
    finally:
        s.close()


def archive_policy(data: bytes, depth: int = 0) -> str | None:
    """Reject ZIP-based files that could exhaust the scanner or hide content from it. Returns a reason or None.
    Checks declared sizes, entry count, compression ratio, nesting depth, and (by streaming each member) that the real content matches the
    declared size and CRC — a header that lies about sizes is rejected. Applies to every ZIP-structured file (zip, epub, docx, ...)."""
    if not data.startswith(b"PK") or not zipfile.is_zipfile(io.BytesIO(data)):
        return None
    if depth > settings.archive_max_depth:
        return f"archive nested deeper than {settings.archive_max_depth} levels"
    try:
        zf = zipfile.ZipFile(io.BytesIO(data))
        infos = zf.infolist()
        if len(infos) > settings.archive_max_entries:
            return f"archive has more than {settings.archive_max_entries} entries"
        if sum(i.file_size for i in infos) > settings.archive_max_total_bytes:
            return "archive expands to more than the allowed total size"
        for i in infos:
            if i.file_size > settings.archive_max_member_bytes:
                return f"archive member '{i.filename[:60]}' expands beyond the allowed size"
            if i.file_size > settings.archive_ratio_min_bytes and i.file_size > settings.archive_max_ratio * max(i.compress_size, 1):
                return f"archive member '{i.filename[:60]}' has a suspicious compression ratio (decompression bomb)"
        for i in infos:
            if i.is_dir():
                continue
            nested = i.file_size <= 25 * 1024 * 1024 and i.filename.lower().endswith((".zip", ".epub", ".docx", ".xlsx", ".pptx", ".jar", ".apk"))
            buf = io.BytesIO() if nested else None
            n = 0
            with zf.open(i) as f:  # streams; zipfile verifies CRC at end of member and raises on mismatch
                while True:
                    chunk = f.read(1024 * 1024)
                    if not chunk:
                        break
                    n += len(chunk)
                    if n > i.file_size:
                        return f"archive member '{i.filename[:60]}' is larger than its declared size"
                    if buf is not None:
                        buf.write(chunk)
            if buf is not None and (reason := archive_policy(buf.getvalue(), depth + 1)):
                return reason
    except (zipfile.BadZipFile, zlib_error, NotImplementedError, RuntimeError) as e:
        return f"archive is corrupt, encrypted or unsupported ({type(e).__name__})"
    return None


import zlib  # noqa: E402

zlib_error = zlib.error

_fresh_cache: dict = {"t": 0.0, "ok": True, "detail": ""}


def parse_signature_date(version: str | None) -> datetime | None:
    """'ClamAV 1.5.5/28196/Sun Nov 29 06:25:42 2026' -> datetime (UTC)."""
    try:
        txt = version.split("/", 2)[2].strip()
        for fmt in ("%a %b %d %H:%M:%S %Y", "%a %b %d %Y"):
            try:
                return datetime.strptime(" ".join(txt.split()), fmt).replace(tzinfo=timezone.utc)
            except ValueError:
                continue
    except (AttributeError, IndexError):
        pass
    return None


def signature_freshness(version: str | None) -> tuple[bool, str, int | None]:
    d = parse_signature_date(version)
    if d is None:
        return False, "signature database date unknown", None
    age = (datetime.now(timezone.utc) - d).days
    if age > settings.clamd_max_signature_age_days:
        return False, f"signature database is {age} days old (limit {settings.clamd_max_signature_age_days})", age
    return True, "", age


def _signatures_ok() -> tuple[bool, str]:
    """Cached 5-minute freshness check, only enforced when scanning is mandatory."""
    now = time.monotonic()
    if now - _fresh_cache["t"] < 300 and _fresh_cache.get("key") == (settings.clamd_host, settings.clamd_port):
        return _fresh_cache["ok"], _fresh_cache["detail"]
    try:
        ver = _clamd(b"zVERSION\0").rstrip(b"\0\n").decode()
        ok, detail, _ = signature_freshness(ver)
    except OSError as e:
        ok, detail = False, f"scanner unreachable: {type(e).__name__}"
    _fresh_cache.update(t=now, ok=ok, detail=detail, key=(settings.clamd_host, settings.clamd_port))
    return ok, detail


def scan_bytes(data: bytes) -> ScanResult:
    t0 = time.monotonic()
    if (reason := archive_policy(data)):
        return ScanResult("infected", f"Policy.ArchiveLimits: {reason}", 0, "policy")  # rejected like a detection: never stored, audited
    if not settings.clamd_host:
        # no scanner configured: only the EICAR test signature is recognised; anything else is merely 'unscanned'
        return ScanResult("infected", "Eicar-Signature (built-in)", 0, "builtin") if EICAR in data else ScanResult("unscanned", "no scanner configured", 0, "none")
    if len(data) > settings.clamd_stream_max_bytes:
        return ScanResult("error", f"file larger than scanner stream limit ({settings.clamd_stream_max_bytes} bytes)", 0, "clamd")
    if settings.require_clean_scan:
        ok, detail = _signatures_ok()
        if not ok:
            return ScanResult("error", f"scan refused: {detail}", 0, "clamd")  # fail closed -> quarantined
    deadline = t0 + settings.clamd_timeout_seconds

    def left() -> float:
        r = deadline - time.monotonic()
        if r <= 0:
            raise socket.timeout("total scan time budget exceeded")
        return r
    try:
        s = socket.create_connection((settings.clamd_host, settings.clamd_port), timeout=left())
        try:
            s.settimeout(left()); s.sendall(b"zINSTREAM\0")
            for i in range(0, len(data), CHUNK):
                chunk = data[i:i + CHUNK]
                s.settimeout(left()); s.sendall(struct.pack(">I", len(chunk)) + chunk)
            s.settimeout(left()); s.sendall(struct.pack(">I", 0))
            resp = b""
            while not resp.endswith(b"\0") and len(resp) < 4096:
                s.settimeout(left())
                part = s.recv(4096)
                if not part:
                    break
                resp += part
        finally:
            s.close()
    except (OSError, socket.timeout) as e:
        return ScanResult("error", f"scanner unreachable: {type(e).__name__}", int((time.monotonic() - t0) * 1000), "clamd")
    text = resp.rstrip(b"\0\n").decode("utf-8", "replace")
    ms = int((time.monotonic() - t0) * 1000)
    if text.endswith("OK"):
        return ScanResult("clean", "", ms, "clamd")
    if text.endswith("FOUND"):
        return ScanResult("infected", text.removeprefix("stream:").removesuffix("FOUND").strip(), ms, "clamd")
    return ScanResult("error", text[:200] or "empty reply", ms, "clamd")  # includes "INSTREAM size limit exceeded", "ERROR"


def scanner_status() -> dict:
    """Admin System view: is the scanner reachable and which signature database does it run?"""
    if not settings.clamd_host:
        return {"configured": False, "reachable": False, "version": None, "note": "No scanner configured: files are stored as 'unscanned'. Hardened environments need AMW_REQUIRE_CLEAN_SCAN=true plus a scanner."}
    try:
        pong = _clamd(b"zPING\0").rstrip(b"\0\n").decode()
        ver = _clamd(b"zVERSION\0").rstrip(b"\0\n").decode()
        fresh, why, age = signature_freshness(ver)
        return {"configured": True, "reachable": pong == "PONG", "version": ver, "signature_age_days": age, "signatures_fresh": fresh,
                "note": "" if fresh else why + (" — scans fail closed while AMW_REQUIRE_CLEAN_SCAN=true" if settings.require_clean_scan else "")}
    except OSError as e:
        return {"configured": True, "reachable": False, "version": None, "note": f"unreachable: {type(e).__name__}"}
