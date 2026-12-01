from itsdangerous import BadSignature, SignatureExpired, URLSafeTimedSerializer

from ..config import settings

_ser = lambda: URLSafeTimedSerializer(settings.secret_key, salt="download-v1")  # noqa: E731


def make_download_token(entitlement_id: int, file_id: int, user_id: int) -> str:
    return _ser().dumps({"e": entitlement_id, "f": file_id, "u": user_id})


def read_download_token(token: str) -> dict | None:
    try:
        return _ser().loads(token, max_age=settings.download_url_ttl_seconds)
    except (BadSignature, SignatureExpired):
        return None


def scan_ok(status: str) -> bool:
    return status == "clean" or (status == "unscanned" and not settings.require_clean_scan)
