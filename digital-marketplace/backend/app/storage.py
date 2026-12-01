"""Private object storage. Keys are server-generated (uuid); user-supplied names never form paths."""
import hashlib
import os
import re
import uuid
from pathlib import Path
from typing import Protocol

from .config import settings

SAFE_KEY = re.compile(r"^[a-f0-9]{2}/[a-f0-9]{32}$")


class Storage(Protocol):
    def put(self, data: bytes) -> str: ...
    def open_path(self, key: str) -> Path: ...
    def delete(self, key: str) -> None: ...


class LocalPrivateStorage:
    """Filesystem store outside any web root. Production uses S3-compatible storage (see S3Storage)."""

    def __init__(self, root: str):
        self.root = Path(root).resolve()
        self.root.mkdir(parents=True, exist_ok=True)

    def _path(self, key: str) -> Path:
        if not SAFE_KEY.match(key):
            raise ValueError("invalid storage key")
        p = (self.root / key).resolve()
        if self.root not in p.parents:
            raise ValueError("path traversal")
        return p

    def put(self, data: bytes) -> str:
        h = uuid.uuid4().hex
        key = f"{h[:2]}/{h}"
        p = self._path(key)
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_bytes(data)
        os.chmod(p, 0o600)
        return key

    def open_path(self, key: str) -> Path:
        p = self._path(key)
        if not p.is_file():
            raise FileNotFoundError(key)
        return p

    def delete(self, key: str) -> None:
        self._path(key).unlink(missing_ok=True)


class S3Storage:
    """S3-compatible (AWS S3 / MinIO). Delivery uses presigned URLs; see services/downloads.py. Not exercised in unit tests."""

    def __init__(self):
        import boto3
        from botocore.config import Config
        self.bucket = settings.s3_bucket
        # "when_required": newer botocore adds trailing CRC checksums by default, which several S3-compatible stores (and mocks) reject with HTTP 500
        self.client = boto3.client("s3", endpoint_url=settings.s3_endpoint_url or None,
                                   config=Config(request_checksum_calculation="when_required", response_checksum_validation="when_required"))

    def put(self, data: bytes) -> str:
        h = uuid.uuid4().hex
        key = f"{h[:2]}/{h}"
        extra = {"ServerSideEncryption": settings.s3_sse} if settings.s3_sse else {}
        self.client.put_object(Bucket=self.bucket, Key=key, Body=data, **extra)
        return key

    def open_path(self, key: str) -> Path:
        raise NotImplementedError("S3 objects are served via presigned URL")

    def presign(self, key: str, filename: str, ttl: int) -> str:
        return self.client.generate_presigned_url(
            "get_object", ExpiresIn=ttl,
            Params={"Bucket": self.bucket, "Key": key, "ResponseContentDisposition": f'attachment; filename="{filename}"'})

    def delete(self, key: str) -> None:
        self.client.delete_object(Bucket=self.bucket, Key=key)


_storage: Storage | None = None


def get_storage() -> Storage:
    global _storage
    if _storage is None:
        _storage = S3Storage() if settings.storage_backend == "s3" else LocalPrivateStorage(settings.storage_root)
    return _storage


def set_storage(s: Storage | None):
    global _storage
    _storage = s


# ---- upload validation -------------------------------------------------------------------
MAGIC = {
    "pdf": [b"%PDF-"], "png": [b"\x89PNG\r\n\x1a\n"], "jpg": [b"\xff\xd8\xff"], "jpeg": [b"\xff\xd8\xff"],
    "zip": [b"PK\x03\x04"], "epub": [b"PK\x03\x04"], "xlsx": [b"PK\x03\x04"], "docx": [b"PK\x03\x04"],
    "webp": [b"RIFF"], "mp3": [b"ID3", b"\xff\xfb", b"\xff\xf3"], "ttf": [b"\x00\x01\x00\x00"], "otf": [b"OTTO"],
    "mp4": [b"\x00\x00\x00"],
}
MIME = {"pdf": "application/pdf", "png": "image/png", "jpg": "image/jpeg", "jpeg": "image/jpeg", "zip": "application/zip",
        "epub": "application/epub+zip", "xlsx": "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
        "docx": "application/vnd.openxmlformats-officedocument.wordprocessingml.document", "csv": "text/csv",
        "txt": "text/plain", "json": "application/json", "webp": "image/webp", "mp3": "audio/mpeg", "mp4": "video/mp4",
        "ttf": "font/ttf", "otf": "font/otf", "xls": "application/vnd.ms-excel"}


class UploadError(ValueError):
    pass


def validate_upload(filename: str, data: bytes) -> tuple[str, str]:
    """Returns (safe_display_name, mime). Enforces allow-list extension, size, and magic bytes."""
    name = os.path.basename((filename or "").replace("\\", "/")).strip()
    name = re.sub(r"[^A-Za-z0-9._ -]", "_", name)[:200]
    if not name or name.startswith("."):
        raise UploadError("invalid filename")
    ext = name.rsplit(".", 1)[-1].lower() if "." in name else ""
    if ext not in {e.strip() for e in settings.allowed_extensions.split(",")}:
        raise UploadError(f"file type .{ext} not allowed")
    if len(data) == 0 or len(data) > settings.max_upload_bytes:
        raise UploadError("file empty or too large")
    sigs = MAGIC.get(ext)
    if sigs and not any(data.startswith(s) for s in sigs):
        raise UploadError("file content does not match its extension")
    return name, MIME.get(ext, "application/octet-stream")


def sha256_hex(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


# ---- malware-scan workflow ----------------------------------------------------------------
EICAR = b"X5O!P%@AP[4\\PZX54(P^)7CC)7}$EICAR-STANDARD-ANTIVIRUS-TEST-FILE!$H+H*"


def scan_bytes(data: bytes) -> str:
    """Returns clean|infected|unscanned. Real AV is ClamAV (clamd) when AMW_CLAMD_HOST is set; otherwise
    only the EICAR test signature is detected and everything else is 'unscanned' (never claimed clean)."""
    host = os.environ.get("AMW_CLAMD_HOST")
    if host:
        import socket
        s = socket.create_connection((host, int(os.environ.get("AMW_CLAMD_PORT", "3310"))), timeout=30)
        try:
            s.sendall(b"zINSTREAM\0")
            for i in range(0, len(data), 8192):
                chunk = data[i:i + 8192]
                s.sendall(len(chunk).to_bytes(4, "big") + chunk)
            s.sendall((0).to_bytes(4, "big"))
            resp = s.recv(4096)
        finally:
            s.close()
        return "clean" if b"OK" in resp else "infected" if b"FOUND" in resp else "unscanned"
    return "infected" if EICAR in data else "unscanned"
