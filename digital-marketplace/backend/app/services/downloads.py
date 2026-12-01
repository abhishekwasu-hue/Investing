import io

from itsdangerous import BadSignature, SignatureExpired, URLSafeTimedSerializer

from ..config import settings

_ser = lambda: URLSafeTimedSerializer(settings.secret_key, salt="download-v1")  # noqa: E731


def make_download_token(entitlement_id: int, file_id: int, user_id: int) -> str:
    return _ser().dumps({"e": entitlement_id, "f": file_id, "u": user_id})


def read_download_token(token: str) -> dict | None:
    try:
        from .bizconfig import cfg
        return _ser().loads(token, max_age=cfg("download.link_ttl_seconds"))
    except (BadSignature, SignatureExpired):
        return None


def scan_ok(status: str) -> bool:
    """Only clean files are distributed. 'unscanned' (no scanner) is tolerated only while AMW_REQUIRE_CLEAN_SCAN is false (development/staging)."""
    return status == "clean" or (status == "unscanned" and not settings.require_clean_scan)


def watermark_pdf(src, text: str) -> bytes:
    """Stamp a small footer line on every page (personalised copy). Deterrence/traceability only — not DRM."""
    import io

    from pypdf import PdfReader, PdfWriter
    from reportlab.pdfgen import canvas
    wr = PdfWriter(clone_from=io.BytesIO(src) if isinstance(src, (bytes, bytearray)) else str(src))  # pages belong to the writer before they are modified (required by pypdf >= 7)
    for page in wr.pages:
        w, h = float(page.mediabox.width), float(page.mediabox.height)
        buf = io.BytesIO()
        c = canvas.Canvas(buf, pagesize=(w, h))
        c.setFont("Helvetica", 7)
        c.setFillGray(0.45)
        c.drawCentredString(w / 2, 10, text[:140])
        c.save()
        buf.seek(0)
        page.merge_page(PdfReader(buf).pages[0])
    out = io.BytesIO()
    wr.write(out)
    return out.getvalue()
