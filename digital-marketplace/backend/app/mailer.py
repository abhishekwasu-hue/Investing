"""Provider-independent transactional email. Backends: in-memory console (dev/test), SMTP (any provider: SES, SendGrid, Postmark, Mailgun, own server).
Delivery never blocks or breaks the business transaction: failures are recorded in email_logs and swallowed."""
import logging
import smtplib
from concurrent.futures import ThreadPoolExecutor
from email.message import EmailMessage

from .config import settings

log = logging.getLogger("amw.mail")
outbox: list[dict] = []  # console backend + tests (capped)
_pool = ThreadPoolExecutor(max_workers=2, thread_name_prefix="amw-mail")
_pending: list = []  # futures, so tests/shutdown can wait for background work


def _submit(fn, *a):
    _pending.append(_pool.submit(fn, *a))
    del _pending[:-500]


def flush(timeout: float = 10.0) -> None:
    """Wait for queued deliveries and log writes (tests, graceful shutdown)."""
    for f in list(_pending):
        f.result(timeout)
    _pending.clear()


def mask(addr: str) -> str:
    local, _, dom = addr.partition("@")
    return f"{local[:1]}***@{dom}" if dom else "***"


def _smtp_send(to: str, subject: str, body: str) -> None:
    msg = EmailMessage()
    msg["From"], msg["To"], msg["Subject"] = settings.mail_from, to, subject
    msg.set_content(body)
    cls = smtplib.SMTP_SSL if settings.smtp_ssl else smtplib.SMTP
    with cls(settings.smtp_host, settings.smtp_port, timeout=20) as s:
        if not settings.smtp_ssl and settings.smtp_starttls:
            s.starttls()
        if settings.smtp_user:
            s.login(settings.smtp_user, settings.smtp_password)
        s.send_message(msg)


def _record(kind: str, user_id: int | None, to: str, status: str, error: str | None = None) -> None:
    """Write the delivery log from the background pool: the request thread must never hold a second DB connection (pool deadlock under load)."""
    _submit(_record_now, kind, user_id, to, status, error)


def _record_now(kind: str, user_id: int | None, to: str, status: str, error: str | None) -> None:
    from .db import SessionLocal
    from .models import EmailLog
    try:
        with SessionLocal() as db:
            db.add(EmailLog(kind=kind, user_id=user_id, to_masked=mask(to), status=status, error=(error or "")[:255] or None))
            db.commit()
    except Exception:  # noqa: BLE001 - logging must never break mail delivery
        log.exception("could not write email_logs")


def _deliver(kind: str, user_id: int | None, to: str, subject: str, body: str) -> None:
    try:
        _smtp_send(to, subject, body)
        _record_now(kind, user_id, to, "sent", None)  # already on a pool thread
    except Exception as e:  # noqa: BLE001
        log.warning("email %s failed: %s", kind, type(e).__name__)
        _record_now(kind, user_id, to, "failed", type(e).__name__)


def send_mail(to: str, subject: str, body: str, kind: str = "generic", user_id: int | None = None) -> str:
    """Returns 'sent' (console), 'queued' (SMTP, sent in background) or 'not_configured'."""
    if not settings.smtp_host:
        if settings.hardened:
            _record(kind, user_id, to, "not_configured")
            log.error("SMTP is not configured; email %s not delivered", kind)
            return "not_configured"
        outbox.append({"to": to, "subject": subject, "body": body, "kind": kind})
        del outbox[:-100]
        _record(kind, user_id, to, "sent")
        return "sent"
    _submit(_deliver, kind, user_id, to, subject, body)
    return "queued"
