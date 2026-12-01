from fastapi import APIRouter, Depends, HTTPException, Request, Response
from pydantic import BaseModel, EmailStr, Field
from sqlalchemy.orm import Session

from .. import models as m
from ..audit import audit
from ..config import settings
from ..db import get_db
from ..deps import client_ip, current_user
from ..security import (hash_password, make_token, new_totp_secret, rate_limit, verify_password, verify_totp)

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
            "locale": u.locale, "mfa_enabled": u.mfa_enabled}


@router.post("/register", status_code=201)
def register(body: RegisterIn, request: Request, db: Session = Depends(get_db)):
    rate_limit(request, "register", 10)
    email = body.email.lower()
    if db.query(m.User).filter_by(email=email).first():
        raise HTTPException(409, "Email already registered")
    u = m.User(email=email, password_hash=hash_password(body.password), display_name=body.display_name,
               country=body.country.upper(), role="customer")
    db.add(u)
    db.flush()
    audit(db, u.id, "user.register", "user", u.id, ip=client_ip(request))
    db.commit()
    return user_out(u)


@router.post("/login")
def login(body: LoginIn, request: Request, response: Response, db: Session = Depends(get_db)):
    rate_limit(request, "login", settings.login_rate_limit_per_minute)
    u = db.query(m.User).filter_by(email=body.email.lower()).first()
    if not u or not u.is_active or not verify_password(body.password, u.password_hash):
        audit(db, None, "auth.login_failed", "user", u.id if u else None, ip=client_ip(request))
        db.commit()
        raise HTTPException(401, "Invalid credentials")
    role = db.get(m.Role, u.role)
    mfa_ok = False
    if u.mfa_enabled:
        if not body.otp or not verify_totp(u.mfa_secret, body.otp):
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
