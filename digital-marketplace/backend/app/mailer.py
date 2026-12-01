"""Outgoing mail. Console mailer (dev/test) logs the message; SMTP when AMW_SMTP_HOST is set."""
import logging
import smtplib
from email.message import EmailMessage

from .config import settings

log = logging.getLogger("amw.mail")
outbox: list[dict] = []  # inspected by tests; capped


def send_mail(to: str, subject: str, body: str) -> None:
    if not settings.smtp_host:
        if settings.is_prod:
            raise RuntimeError("SMTP not configured in production")
        outbox.append({"to": to, "subject": subject, "body": body})
        del outbox[:-50]
        log.info("console mailer: to=%s subject=%s", to, subject)
        return
    msg = EmailMessage()
    msg["From"], msg["To"], msg["Subject"] = settings.mail_from, to, subject
    msg.set_content(body)
    with smtplib.SMTP(settings.smtp_host, settings.smtp_port, timeout=20) as s:
        s.starttls()
        if settings.smtp_user:
            s.login(settings.smtp_user, settings.smtp_password)
        s.send_message(msg)
