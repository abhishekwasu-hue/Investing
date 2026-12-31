from fastapi import APIRouter, Depends, HTTPException, Request, Response
from pydantic import BaseModel, EmailStr, Field
from sqlalchemy.orm import Session

from .. import models as m
from ..audit import audit
from ..config import settings
from ..db import get_db
from ..deps import client_ip, current_user
from ..security import (burn_password_check, hash_password, make_token, new_totp_secret, rate_limit, verify_password, verify_totp)

router = APIRouter(prefix="/api/auth", tags=["auth"])


class RegisterIn(BaseModel):
    email: EmailStr
    password: str = Field(min_length=10, max_length=128)
    display_name: str = Field(default="", max_length=120)
    country: str = Field(default="IN", min_length=2, max_length=2)


class LoginIn(BaseModel):
    email: EmailStr
    password: str
    otp: str | None = None


def user_out(u: m.User) -> dict:
    return {"id": u.id, "email": u.email, "role": u.role, "display_name": u.display_name, "country": u.country,
            "locale": u.locale, "mfa_enabled": u.mfa_enabled, "email_verified": u.email_verified_at is not None}


@router.post("/register", status_code=201)
def register(body: RegisterIn, request: Request, db: Session = Depends(get_db)):
    rate_limit(request, "register", settings.register_rate_limit_per_minute)
    email = body.email.lower()
    if db.query(m.User).filter_by(email=email).first():
        raise HTTPException(409, "Email already registered")
    u = m.User(email=email, password_hash=hash_password(body.password), display_name=body.display_name,
               country=body.country.upper(), role="customer")
    db.add(u)
    db.flush()
    audit(db, u.id, "user.register", "user", u.id, ip=client_ip(request))
    db.commit()
    from .. import emails
    emails.verification(u)
    return user_out(u)


@router.post("/login")
def login(body: LoginIn, request: Request, response: Response, db: Session = Depends(get_db)):
    rate_limit(request, "login", settings.login_rate_limit_per_minute)
    u = db.query(m.User).filter_by(email=body.email.lower()).first()
    if u:  # per-account brute-force lock: too many recent failures -> 429 regardless of source IP (the password is not even checked)
        from datetime import datetime, timedelta, timezone
        since = datetime.now(timezone.utc) - timedelta(minutes=settings.lockout_minutes)
        mine = db.query(m.AuditLog).filter(m.AuditLog.target_type == "user", m.AuditLog.target_id == str(u.id), m.AuditLog.created_at >= since)
        cleared = mine.filter(m.AuditLog.action.in_(["auth.login", "auth.password_reset"])).order_by(m.AuditLog.id.desc()).first()  # a good login or a reset starts afresh
        fails = mine.filter(m.AuditLog.action == "auth.login_failed", m.AuditLog.id > (cleared.id if cleared else 0)).count()
        if fails >= settings.lockout_threshold:
            raise HTTPException(429, "Too many failed attempts for this account. Try again later or reset your password.")
    if not u:
        burn_password_check(body.password)
    if not u or not verify_password(body.password, u.password_hash) or not u.is_active:
        audit(db, None, "auth.login_failed", "user", u.id if u else None, ip=client_ip(request))
        db.commit()
        raise HTTPException(401, "Invalid credentials")
    role = db.get(m.Role, u.role)
    mfa_ok = False
    if u.mfa_enabled:
        if not body.otp or not verify_totp(u.mfa_secret, body.otp):
            if body.otp:  # wrong codes count towards the account lock, otherwise a stolen password allows unlimited code guessing
                audit(db, None, "auth.login_failed", "user", u.id, ip=client_ip(request), step="otp")
                db.commit()
            raise HTTPException(401, "Valid one-time code required")
        mfa_ok = True
    token = make_token(u.id, u.token_version, mfa_ok)
    audit(db, u.id, "auth.login", "user", u.id, ip=client_ip(request), mfa=mfa_ok)
    db.commit()
    import secrets
    csrf = secrets.token_urlsafe(24)
    response.set_cookie("amw_session", token, httponly=True, samesite="lax", secure=settings.cookie_secure, max_age=settings.access_token_minutes * 60)
    response.set_cookie("amw_csrf", csrf, httponly=False, samesite="lax", secure=settings.cookie_secure, max_age=settings.access_token_minutes * 60)
    return {"access_token": token, "csrf_token": csrf, "user": user_out(u),
            "mfa_enrollment_required": bool(role and role.is_privileged and not u.mfa_enabled)}


@router.post("/logout")
def logout(response: Response, user: m.User = Depends(current_user), db: Session = Depends(get_db)):
    user.token_version += 1  # revokes all sessions
    db.commit()
    response.delete_cookie("amw_session")
    response.delete_cookie("amw_csrf")
    return {"ok": True}


@router.get("/me")
def me(user: m.User = Depends(current_user)):
    return user_out(user)


@router.patch("/me")
def update_me(body: dict, user: m.User = Depends(current_user), db: Session = Depends(get_db)):
    """Self-service profile: display name, country (drives country pricing), UI locale. Email/role are not editable here."""
    if "display_name" in body:
        user.display_name = str(body["display_name"])[:120]
    if "country" in body:
        c = str(body["country"]).upper()
        if len(c) != 2 or not c.isalpha():
            raise HTTPException(422, "country must be a 2-letter ISO code")
        user.country = c
    if "locale" in body:
        user.locale = str(body["locale"])[:10]
    db.commit()
    return user_out(user)


@router.post("/change-password")
def change_password(body: dict, user: m.User = Depends(current_user), db: Session = Depends(get_db)):
    pw = str(body.get("new_password", ""))
    if not verify_password(str(body.get("current_password", "")), user.password_hash):
        raise HTTPException(400, "Current password is incorrect")
    if not 10 <= len(pw) <= 128:
        raise HTTPException(422, "Password must be 10-128 characters")
    user.password_hash = hash_password(pw)
    user.token_version += 1
    audit(db, user.id, "auth.password_changed", "user", user.id)
    db.commit()
    return {"ok": True, "detail": "All sessions were signed out; log in again"}


@router.post("/mfa/setup")
def mfa_setup(user: m.User = Depends(current_user), db: Session = Depends(get_db)):
    if user.mfa_enabled:
        raise HTTPException(409, "MFA already enabled")
    user.mfa_secret = new_totp_secret()
    db.commit()
    return {"secret": user.mfa_secret, "otpauth_uri": f"otpauth://totp/{settings.brand_name}:{user.email}?secret={user.mfa_secret}&issuer={settings.brand_name}"}


@router.post("/mfa/confirm")
def mfa_confirm(body: dict, user: m.User = Depends(current_user), db: Session = Depends(get_db)):
    if not user.mfa_secret or not verify_totp(user.mfa_secret, str(body.get("otp", ""))):
        raise HTTPException(400, "Invalid code")
    user.mfa_enabled = True
    user.token_version += 1
    audit(db, user.id, "auth.mfa_enabled", "user", user.id)
    db.commit()
    return {"ok": True, "detail": "MFA enabled; log in again with a one-time code"}


def _reset_serializer():
    from itsdangerous import URLSafeTimedSerializer
    return URLSafeTimedSerializer(settings.secret_key, salt="pwd-reset-v1")


@router.post("/forgot")
def forgot(body: dict, request: Request, db: Session = Depends(get_db)):
    """Always answers 200 (no account enumeration). The token embeds a fragment of the current password hash,
    so it becomes invalid as soon as the password changes (single use)."""
    from .. import emails
    rate_limit(request, "forgot", 5)
    u = db.query(m.User).filter_by(email=str(body.get("email", "")).lower()).first()
    if u and u.is_active:
        tok = _reset_serializer().dumps({"u": u.id, "h": u.password_hash[-16:]})
        emails.password_reset(u, tok, settings.reset_token_ttl_seconds // 60)
        audit(db, u.id, "auth.reset_requested", "user", u.id, ip=client_ip(request))
        db.commit()
    return {"ok": True}


@router.post("/reset")
def reset(body: dict, request: Request, db: Session = Depends(get_db)):
    from itsdangerous import BadSignature
    rate_limit(request, "reset", 10)
    pw = str(body.get("new_password", ""))
    if not 10 <= len(pw) <= 128:
        raise HTTPException(422, "Password must be 10-128 characters")
    try:
        d = _reset_serializer().loads(str(body.get("token", "")), max_age=settings.reset_token_ttl_seconds)
    except BadSignature:
        raise HTTPException(400, "Invalid or expired reset code")
    u = db.get(m.User, d["u"])
    if not u or u.password_hash[-16:] != d["h"]:
        raise HTTPException(400, "Invalid or expired reset code")
    u.password_hash = hash_password(pw)
    u.token_version += 1  # signs out every existing session
    audit(db, u.id, "auth.password_reset", "user", u.id, ip=client_ip(request))
    db.commit()
    return {"ok": True}


@router.post("/verify-email")
def verify_email(body: dict, request: Request, db: Session = Depends(get_db)):
    from datetime import datetime, timezone

    from .. import emails
    rate_limit(request, "verify", 20)
    d = emails.read_verify_token(str(body.get("token", "")))
    u = db.get(m.User, d["u"]) if d else None
    if not u or u.email != d["e"]:  # token is bound to the address it was issued for
        raise HTTPException(400, "Invalid or expired verification link")
    if not u.email_verified_at:
        u.email_verified_at = datetime.now(timezone.utc)
        audit(db, u.id, "auth.email_verified", "user", u.id)
        db.commit()
    return {"ok": True}


@router.post("/resend-verification")
def resend_verification(request: Request, user: m.User = Depends(current_user)):
    from .. import emails
    rate_limit(request, "resend_verify", 3)
    if user.email_verified_at:
        return {"ok": True, "already_verified": True}
    emails.verification(user)
    return {"ok": True}
