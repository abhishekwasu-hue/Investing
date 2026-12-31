import base64
import hashlib
import hmac
import secrets
import struct
import time
from collections import defaultdict, deque
from datetime import datetime, timedelta, timezone

import jwt
from argon2 import PasswordHasher
from argon2.exceptions import VerifyMismatchError
from fastapi import HTTPException, Request

from .config import settings

_ph = PasswordHasher()


def hash_password(pw: str) -> str:
    return _ph.hash(pw)


def verify_password(pw: str, hashed: str) -> bool:
    try:
        return _ph.verify(hashed, pw)
    except VerifyMismatchError:
        return False


def make_token(user_id: int, token_version: int, mfa: bool, minutes: int | None = None) -> str:
    exp = datetime.now(timezone.utc) + timedelta(minutes=minutes or settings.access_token_minutes)
    return jwt.encode({"sub": str(user_id), "tv": token_version, "mfa": mfa, "exp": exp},
                      settings.secret_key, algorithm="HS256")


def decode_token(token: str) -> dict:
    return jwt.decode(token, settings.secret_key, algorithms=["HS256"])


_DUMMY_HASH = _ph.hash("no-such-account")


def burn_password_check(pw: str) -> None:
    """Same work as a real check, so response time does not reveal whether an account exists."""
    verify_password(pw, _DUMMY_HASH)


# ---- TOTP (RFC 6238, SHA1, 30s, 6 digits) -------------------------------------------------
def new_totp_secret() -> str:
    return base64.b32encode(secrets.token_bytes(20)).decode()


def totp_code(secret: str, at: float | None = None) -> str:
    counter = int((at if at is not None else time.time()) // 30)
    key = base64.b32decode(secret)
    h = hmac.new(key, struct.pack(">Q", counter), hashlib.sha1).digest()
    o = h[-1] & 0x0F
    return f"{(struct.unpack('>I', h[o:o + 4])[0] & 0x7FFFFFFF) % 1_000_000:06d}"


def verify_totp(secret: str, code: str) -> bool:
    now = time.time()
    return any(hmac.compare_digest(totp_code(secret, now + d).encode(), code.strip().encode()) for d in (-30, 0, 30))


# ---- Rate limiting (process-local sliding window; use Redis in multi-process production) --
_hits: dict[str, deque] = defaultdict(deque)


_redis = None


def _get_redis():
    global _redis
    if _redis is None and settings.redis_url:
        import redis
        _redis = redis.Redis.from_url(settings.redis_url, socket_timeout=1)
    return _redis


def rate_limit(request: Request, bucket: str, limit: int | None = None):
    limit = limit or settings.rate_limit_per_minute
    ip = request.client.host if request.client else "unknown"
    key = f"{bucket}:{ip}"
    r = _get_redis()
    if r is not None:  # shared across workers; fixed 60 s window
        try:
            k = f"amw:rl:{key}"
            p = r.pipeline()  # counter and expiry are set together: a crash in between can no longer leave a counter that never expires
            p.set(k, 0, ex=60, nx=True)
            p.incr(k)
            n = p.execute()[1]
            if n > limit:
                raise HTTPException(429, "Too many requests")
            return
        except HTTPException:
            raise
        except Exception:  # Redis down: fall back to the local limiter rather than failing open
            pass
    now = time.monotonic()
    q = _hits[key]
    while q and now - q[0] > 60:
        q.popleft()
    if len(q) >= limit:
        raise HTTPException(429, "Too many requests")
    q.append(now)


def reset_rate_limits():
    _hits.clear()
    r = _get_redis()
    if r is not None:
        for k in r.scan_iter("amw:rl:*"):
            r.delete(k)
