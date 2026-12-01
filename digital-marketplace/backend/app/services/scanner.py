"""Malware scanning (ClamAV clamd over TCP, INSTREAM protocol — https://docs.clamav.net/manual/Usage/ClamdProtocol.html).
Results: clean | infected | error (scanner failure/limit) | unscanned (no scanner configured; never treated as clean in hardened envs)."""
import socket
import struct
import time
from dataclasses import dataclass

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


def scan_bytes(data: bytes) -> ScanResult:
    t0 = time.monotonic()
    if not settings.clamd_host:
        # no scanner configured: only the EICAR test signature is recognised; anything else is merely 'unscanned'
        return ScanResult("infected", "Eicar-Signature (built-in)", 0, "builtin") if EICAR in data else ScanResult("unscanned", "no scanner configured", 0, "none")
    if len(data) > settings.clamd_stream_max_bytes:
        return ScanResult("error", f"file larger than scanner stream limit ({settings.clamd_stream_max_bytes} bytes)", 0, "clamd")
    try:
        s = socket.create_connection((settings.clamd_host, settings.clamd_port), timeout=settings.clamd_timeout_seconds)
        try:
            s.sendall(b"zINSTREAM\0")
            for i in range(0, len(data), CHUNK):
                chunk = data[i:i + CHUNK]
                s.sendall(struct.pack(">I", len(chunk)) + chunk)
            s.sendall(struct.pack(">I", 0))
            resp = b""
            while not resp.endswith(b"\0") and len(resp) < 4096:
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
        return {"configured": True, "reachable": pong == "PONG", "version": ver, "note": ""}
    except OSError as e:
        return {"configured": True, "reachable": False, "version": None, "note": f"unreachable: {type(e).__name__}"}
