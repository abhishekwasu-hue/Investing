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
    def read(self, key: str) -> bytes: ...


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

    def read(self, key: str) -> bytes:
        return self.open_path(key).read_bytes()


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

    def presign(self, key: str, filename: str, ttl: int, content_type: str = "application/octet-stream") -> str:
        safe = filename.replace('"', "")
        return self.client.generate_presigned_url(
            "get_object", ExpiresIn=ttl,
            Params={"Bucket": self.bucket, "Key": key, "ResponseContentDisposition": f'attachment; filename="{safe}"', "ResponseContentType": content_type})

    def delete(self, key: str) -> None:
        self.client.delete_object(Bucket=self.bucket, Key=key)

    def read(self, key: str) -> bytes:
        return self.client.get_object(Bucket=self.bucket, Key=key)["Body"].read()


def serve_file(key: str, media_type: str | None = None, filename: str | None = None, headers: dict | None = None):
    """Response for a stored object: local -> streamed file; S3-compatible -> bytes (small public assets such as covers). Product downloads use presigned URLs instead."""
    from fastapi.responses import FileResponse, Response
    st = get_storage()
    if isinstance(st, S3Storage):
        return Response(st.read(key), media_type=media_type or "application/octet-stream", headers=headers or {})
    return FileResponse(st.open_path(key), media_type=media_type, filename=filename, headers=headers or {})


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
