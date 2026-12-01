import secrets

import jwt
from fastapi import Depends, HTTPException, Request
from sqlalchemy.orm import Session

from . import models as m
from .db import get_db

SAFE_METHODS = {"GET", "HEAD", "OPTIONS"}


def _auth(request: Request, db: Session) -> tuple[m.User | None, dict]:
    from .security import decode_token
    token, via_cookie = None, False
    h = request.headers.get("authorization", "")
    if h.lower().startswith("bearer "):
        token = h[7:]
    elif request.cookies.get("amw_session"):
        token, via_cookie = request.cookies["amw_session"], True
    if not token:
        return None, {}
    try:
        claims = decode_token(token)
    except jwt.PyJWTError:
        raise HTTPException(401, "Invalid or expired session")
    if via_cookie and request.method not in SAFE_METHODS:  # CSRF: double-submit token
        c, hd = request.cookies.get("amw_csrf", ""), request.headers.get("x-csrf-token", "")
        if not c or not secrets.compare_digest(c, hd):
            raise HTTPException(403, "CSRF validation failed")
    user = db.get(m.User, int(claims["sub"]))
    if not user or not user.is_active or user.token_version != claims.get("tv"):
        raise HTTPException(401, "Invalid or expired session")
    return user, claims


def optional_user(request: Request, db: Session = Depends(get_db)) -> m.User | None:
    return _auth(request, db)[0]


def current_user(request: Request, db: Session = Depends(get_db)) -> m.User:
    user, claims = _auth(request, db)
    if not user:
        raise HTTPException(401, "Authentication required")
    request.state.mfa = bool(claims.get("mfa"))
    return user


def require_perm(code: str):
    def dep(request: Request, user: m.User = Depends(current_user), db: Session = Depends(get_db)) -> m.User:
        role = db.get(m.Role, user.role)
        if not role or not role.is_privileged:
            raise HTTPException(403, "Insufficient permissions")
        if not request.state.mfa:
            raise HTTPException(403, "MFA required for privileged accounts")
        if not db.get(m.RolePermission, (user.role, code)):
            raise HTTPException(403, "Insufficient permissions")
        return user
    return dep


def require_seller(user: m.User = Depends(current_user), db: Session = Depends(get_db)) -> m.Seller:
    s = db.query(m.Seller).filter_by(user_id=user.id).first()
    if not s:
        raise HTTPException(403, "Seller account required")
    return s


def active_shop(seller: m.Seller = Depends(require_seller)) -> m.Shop:
    if seller.status != "active" or not seller.shop:
        raise HTTPException(403, "Seller not active or shop not created")
    return seller.shop


def client_ip(request: Request) -> str | None:
    return request.client.host if request.client else None
