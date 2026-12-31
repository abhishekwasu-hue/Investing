from fastapi import APIRouter, Depends, HTTPException, Request
from fastapi.concurrency import run_in_threadpool
from fastapi.responses import FileResponse
from pydantic import BaseModel, EmailStr, Field
from sqlalchemy.orm import Session

from .. import models as m
from ..audit import audit
from ..config import settings
from ..db import get_db
from ..deps import client_ip, current_user, optional_user
from ..money import apply_bps, format_money
from ..payments import get_provider
from ..payments.base import InvalidSignature
from ..security import rate_limit
from ..serializers import product_out
from ..services import commerce
from ..services.bizconfig import cfg
from ..services.catalog import is_on_sale, on_sale
from ..services.products import delivered_version
from ..services.downloads import make_download_token, read_download_token, scan_ok, watermark_pdf
from ..storage import get_storage

router = APIRouter(prefix="/api", tags=["account"])


# ---------------- cart / wishlist ----------------
class CartIn(BaseModel):
    product_id: int
    license_kind: str = "personal"


@router.get("/cart")
def get_cart(request: Request, currency: str = "INR", coupon: str | None = None, user: m.User = Depends(current_user), db: Session = Depends(get_db)):
    out, total, priced = [], 0, []
    owned = {e.product_id for e in db.query(m.Entitlement).filter_by(user_id=user.id).filter(m.Entitlement.revoked_at.is_(None))}
    for ci in db.query(m.CartItem).filter_by(user_id=user.id):
        p = db.get(m.Product, ci.product_id)
        pr = commerce.price_of(p, currency, ci.license_kind, user.country)
        available = is_on_sale(p)
        # the running campaign is applied here too, so the cart shows what checkout will charge (before coupons and tax)
        amt = pr.amount_minor - apply_bps(pr.amount_minor, commerce.campaign_bps(db, p)) if pr and available else None
        total += amt or 0
        if amt is not None:
            priced.append((p.shop_id, amt))
        out.append({"product": product_out(db, p, country=user.country), "available": available, "owned": p.id in owned, "license_kind": ci.license_kind, "amount_minor": amt,
                    "display": format_money(amt, currency) if amt is not None else None})
    res = {"items": out, "subtotal_minor": total, "currency": currency, "coupon": None}
    if coupon and coupon.strip() and priced:  # preview only: nothing is reserved until checkout
        rate_limit(request, "coupon", 20)  # codes must not be guessable by trying thousands
        try:
            c = commerce.validate_coupon(db, coupon, currency, user.id)
            res["coupon"] = {"code": c.code, "discount_minor": sum(commerce.coupon_shares(c, priced)), "error": None}
        except HTTPException as e:
            res["coupon"] = {"code": coupon.strip()[:40], "discount_minor": 0, "error": e.detail}
    return res


@router.post("/cart", status_code=201)
def add_cart(body: CartIn, user: m.User = Depends(current_user), db: Session = Depends(get_db)):
    p = db.get(m.Product, body.product_id)
    if not is_on_sale(p):
        raise HTTPException(404, "Product not found")
    if body.license_kind not in ("personal", "commercial"):
        raise HTTPException(400, "Unknown license")
    ci = db.query(m.CartItem).filter_by(user_id=user.id, product_id=p.id).first()
    if ci:
        ci.license_kind = body.license_kind
    else:
        db.add(m.CartItem(user_id=user.id, product_id=p.id, license_kind=body.license_kind))
    db.commit()
    return {"ok": True}


@router.delete("/cart/{product_id}")
def remove_cart(product_id: int, user: m.User = Depends(current_user), db: Session = Depends(get_db)):
    db.query(m.CartItem).filter_by(user_id=user.id, product_id=product_id).delete()
    db.commit()
    return {"ok": True}


@router.get("/wishlist")
def wishlist(user: m.User = Depends(current_user), db: Session = Depends(get_db)):
    return [product_out(db, p, country=user.country) for p in db.query(m.Product).join(m.Wishlist, m.Wishlist.product_id == m.Product.id).filter(m.Wishlist.user_id == user.id, on_sale())]


@router.put("/wishlist/{product_id}")
def wish_add(product_id: int, user: m.User = Depends(current_user), db: Session = Depends(get_db)):
    if not is_on_sale(db.get(m.Product, product_id)):
        raise HTTPException(404)
    if not db.get(m.Wishlist, (user.id, product_id)):
        db.add(m.Wishlist(user_id=user.id, product_id=product_id))
        db.commit()
    return {"ok": True}


@router.delete("/wishlist/{product_id}")
def wish_del(product_id: int, user: m.User = Depends(current_user), db: Session = Depends(get_db)):
    db.query(m.Wishlist).filter_by(user_id=user.id, product_id=product_id).delete()
    db.commit()
    return {"ok": True}


# ---------------- checkout / orders ----------------
class CheckoutIn(BaseModel):
    currency: str = "INR"
    coupon_code: str | None = None
    ref: str | None = Field(default=None, max_length=24)  # affiliate code


def order_out(o: m.Order, pay: m.Payment | None = None) -> dict:
    d = {"id": o.id, "number": o.number, "status": o.status, "currency": o.currency, "subtotal_minor": o.subtotal_minor,
         "discount_minor": o.discount_minor, "tax_minor": o.tax_minor, "total_minor": o.total_minor, "created_at": o.created_at,
         "items": [{"id": i.id, "product_id": i.product_id, "title": i.title_snapshot, "license_kind": i.license_kind,
                    "net_minor": i.net_minor, "refunded_minor": i.refunded_minor} for i in o.items]}
    if pay:
        d["payment"] = {"provider": pay.provider, "provider_order_id": pay.provider_order_id, "status": pay.status, "sandbox": pay.is_sandbox}
    return d


@router.post("/checkout", status_code=201)
def checkout(body: CheckoutIn, request: Request, user: m.User = Depends(current_user), db: Session = Depends(get_db)):
    rate_limit(request, "checkout", settings.checkout_rate_limit_per_minute)
    idem = request.headers.get("idempotency-key")
    order, pay, client = commerce.create_order(db, user, body.currency, body.coupon_code, idem, body.ref)
    db.commit()
    out = order_out(order, pay)
    out["client"] = client
    return out


@router.get("/orders")
def my_orders(user: m.User = Depends(current_user), db: Session = Depends(get_db)):
    return [order_out(o) for o in db.query(m.Order).filter_by(user_id=user.id).order_by(m.Order.id.desc())]


@router.get("/orders/{number}")
def my_order(number: str, user: m.User = Depends(current_user), db: Session = Depends(get_db)):
    o = db.query(m.Order).filter_by(number=number, user_id=user.id).first()
    if not o:
        raise HTTPException(404)
    inv = db.query(m.Invoice).filter_by(order_id=o.id).first()
    out = order_out(o, db.query(m.Payment).filter_by(order_id=o.id).order_by(m.Payment.id.desc()).first())
    out["invoice"] = {"number": inv.number, "legal_review_status": inv.legal_review_status} if inv else None
    return out


@router.post("/orders/{number}/resend-email")
def resend_order_email(number: str, request: Request, user: m.User = Depends(current_user), db: Session = Depends(get_db)):
    """Lost-link recovery: re-send the confirmation/library email for the caller's own paid order."""
    from .. import emails
    rate_limit(request, "resend_order", 5)
    o = db.query(m.Order).filter_by(number=number, user_id=user.id).first()
    if not o or o.status not in ("paid", "partially_refunded"):
        raise HTTPException(404)
    emails.order_paid(db, o)
    return {"ok": True}


# ---------------- payment webhooks ----------------
@router.post("/payments/webhooks/{provider}")
async def webhook(provider: str, request: Request, db: Session = Depends(get_db)):
    if provider not in ("sandbox", "razorpay"):
        raise HTTPException(404)
    raw = b""
    async for chunk in request.stream():
        raw += chunk
        if len(raw) > 1024 * 1024:  # provider events are a few kB
            raise HTTPException(413, "Webhook body too large")
    return await run_in_threadpool(_handle_webhook, provider, raw, {k.lower(): v for k, v in request.headers.items()}, db)  # database work off the event loop


def _handle_webhook(provider: str, raw: bytes, headers: dict, db: Session) -> dict:
    try:
        prov = get_provider(provider)
    except RuntimeError:  # provider not configured in this environment
        raise HTTPException(404)
    try:
        result = commerce.process_event(db, prov, raw, headers)
    except InvalidSignature:
        raise HTTPException(401, "Invalid signature")
    except Exception as e:
        db.rollback()
        if isinstance(e, (KeyError, ValueError)):
            raise HTTPException(400, "Malformed webhook")
        raise
    db.commit()
    return {"result": result}


@router.post("/payments/razorpay/confirm")
def razorpay_confirm(body: dict, user: m.User = Depends(current_user), db: Session = Depends(get_db)):
    st = commerce.confirm_checkout(db, user, str(body.get("razorpay_order_id", "")), str(body.get("razorpay_payment_id", "")), str(body.get("razorpay_signature", "")))
    db.commit()
    return {"order_status": st}


@router.post("/payments/sandbox/{provider_order_id}/{outcome}")
def sandbox_pay(provider_order_id: str, outcome: str, request: Request, user: m.User = Depends(current_user), db: Session = Depends(get_db)):
    """Dev/test only: the buyer 'completes' a sandbox payment. Builds a correctly signed sandbox webhook and
    runs it through the same verified webhook path. Disabled in production."""
    if settings.is_prod or settings.payment_provider != "sandbox":
        raise HTTPException(404)  # allowed in development, test and staging only
    import json
    import uuid
    from ..payments.sandbox import SandboxProvider, sign
    pay = db.query(m.Payment).filter_by(provider="sandbox", provider_order_id=provider_order_id).first()
    order = db.get(m.Order, pay.order_id) if pay else None
    if not pay or order.user_id != user.id:
        raise HTTPException(404)
    if outcome not in ("success", "fail"):
        raise HTTPException(400)
    body = json.dumps({"event_id": f"sbx_evt_{uuid.uuid4().hex[:12]}", "type": "payment.captured" if outcome == "success" else "payment.failed",
                       "order_id": pay.provider_order_id, "payment_id": f"sbx_pay_{uuid.uuid4().hex[:12]}", "amount": pay.amount_minor,
                       "currency": pay.currency, "reason": None if outcome == "success" else "sandbox: simulated failure"}).encode()
    res = commerce.process_event(db, SandboxProvider(), body, {"x-sandbox-signature": sign(body)})
    db.commit()
    return {"result": res}


# ---------------- library & downloads ----------------
@router.get("/library")
def library(user: m.User = Depends(current_user), db: Session = Depends(get_db)):
    out = []
    from sqlalchemy import func as _f
    used_by = {}
    for eid, fid, n in db.query(m.DownloadLog.entitlement_id, m.DownloadLog.file_id, _f.count(m.DownloadLog.id)).filter(m.DownloadLog.user_id == user.id, m.DownloadLog.result == "ok").group_by(m.DownloadLog.entitlement_id, m.DownloadLog.file_id):
        used_by.setdefault(eid, {})[fid] = n
    for e in db.query(m.Entitlement).filter_by(user_id=user.id).filter(m.Entitlement.revoked_at.is_(None)):
        p = db.get(m.Product, e.product_id)
        used_by_file = used_by.get(e.id, {})
        cur = delivered_version(p)
        out.append({"entitlement_id": e.id, "product": product_out(db, p), "license_kind": e.license_kind, "license_key": e.license_key,
                    "downloads_remaining": max(0, e.max_downloads - e.downloads_used), "max_downloads_per_file": e.max_downloads,
                    "files": [{"id": f.id, "filename": f.filename, "size_bytes": f.size_bytes, "sha256": f.sha256,
                               "downloads_remaining": max(0, e.max_downloads - used_by_file.get(f.id, 0))} for f in (cur.files if cur else [])]})
    return out


@router.get("/library/owns/{product_id}")
def owns(product_id: int, user: m.User = Depends(current_user), db: Session = Depends(get_db)):
    """Lets the product page say "already in your library" instead of failing at checkout."""
    return {"owned": db.query(m.Entitlement.id).filter_by(user_id=user.id, product_id=product_id).filter(m.Entitlement.revoked_at.is_(None)).first() is not None}


@router.post("/library/{entitlement_id}/files/{file_id}/link")
def download_link(entitlement_id: int, file_id: int, request: Request, user: m.User = Depends(current_user), db: Session = Depends(get_db)):
    e = db.get(m.Entitlement, entitlement_id)
    if not e or e.user_id != user.id:  # IDOR-safe: other users' entitlements look nonexistent
        raise HTTPException(404)
    _check_entitlement_file(db, e, file_id)
    return {"url": f"/api/downloads/{make_download_token(e.id, file_id, user.id)}", "expires_in": cfg("download.link_ttl_seconds")}


def _check_entitlement_file(db: Session, e: m.Entitlement, file_id: int) -> m.ProductFile:
    f = db.get(m.ProductFile, file_id)
    used = db.query(m.DownloadLog).filter_by(entitlement_id=e.id, file_id=file_id, result="ok").count()  # limit is PER FILE (multi-file products)
    if e.revoked_at or used >= e.max_downloads:
        raise HTTPException(403, "Download not permitted (revoked or limit reached)")
    p = db.get(m.Product, e.product_id)
    v = db.get(m.ProductVersion, f.version_id) if f else None
    if not f or v.product_id != p.id or v is not delivered_version(p):
        raise HTTPException(404)
    if not scan_ok(f.scan_status):
        raise HTTPException(423, "File has not passed malware scanning")
    return f


@router.get("/downloads/{token}")
def download(token: str, request: Request, db: Session = Depends(get_db)):
    t = read_download_token(token)
    ip = client_ip(request)
    if not t:
        rate_limit(request, "bad_download", 30)  # guessing tokens must not fill the log table
        db.add(m.DownloadLog(result="denied_token", ip=ip))
        db.commit()
        raise HTTPException(403, "Link invalid or expired")
    e = db.query(m.Entitlement).filter_by(id=t["e"]).with_for_update().first()
    if not e or e.user_id != t["u"]:
        raise HTTPException(403, "Link invalid or expired")
    try:
        f = _check_entitlement_file(db, e, t["f"])
    except HTTPException as ex:
        db.add(m.DownloadLog(entitlement_id=e.id, user_id=e.user_id, ip=ip, result=f"denied_{ex.status_code}"))
        db.commit()
        raise
    st = get_storage()
    try:  # storage health is checked BEFORE the download is counted: a missing/unreachable object must not burn the customer's quota
        if hasattr(st, "presign"):
            st.client.head_object(Bucket=st.bucket, Key=f.storage_key)
        else:
            st.open_path(f.storage_key)
    except Exception:  # noqa: BLE001 - FileNotFoundError (local) or ClientError/connection errors (S3)
        db.add(m.DownloadLog(entitlement_id=e.id, file_id=f.id, user_id=e.user_id, ip=ip, result="denied_storage_missing"))
        from ..audit import audit
        audit(db, None, "file.storage_unavailable", "file", f.id, sha256=f.sha256[:16])
        db.commit()
        raise HTTPException(503, "This file is temporarily unavailable. Your download was not counted; please try again later or contact support.")
    e.downloads_used += 1
    db.add(m.DownloadLog(entitlement_id=e.id, file_id=f.id, user_id=e.user_id, ip=ip, result="ok"))
    db.commit()
    prod = db.get(m.Product, e.product_id)
    if (prod.attributes or {}).get("watermark") and f.filename.lower().endswith(".pdf"):
        from fastapi.responses import Response
        buyer = db.get(m.User, e.user_id)
        item = db.get(m.OrderItem, e.order_item_id)
        order = db.get(m.Order, item.order_id)
        data = watermark_pdf(get_storage().read(f.storage_key), f"Licensed to {buyer.email} · order {order.number}")
        return Response(data, media_type=f.mime, headers={"Content-Disposition": f'attachment; filename="{f.filename}"', "X-Content-Type-Options": "nosniff",
                                                           "Cache-Control": "private, no-store", "X-Watermarked": "1"})
    st = get_storage()
    if hasattr(st, "presign"):  # S3-compatible: the file is private in the bucket; hand the browser a short-lived signed URL (authorisation + counting already done)
        from fastapi.responses import RedirectResponse
        return RedirectResponse(st.presign(f.storage_key, f.filename, min(cfg("download.link_ttl_seconds"), 300), f.mime), status_code=302,
                                headers={"Cache-Control": "private, no-store", "X-File-SHA256": f.sha256})
    return FileResponse(st.open_path(f.storage_key), media_type=f.mime, filename=f.filename,
                        headers={"X-Content-Type-Options": "nosniff", "Cache-Control": "private, no-store", "X-File-SHA256": f.sha256})


# ---------------- reviews / support ----------------
class ReviewIn(BaseModel):
    rating: int = Field(ge=1, le=5)
    body: str = Field(default="", max_length=4000)


@router.post("/products/{product_id}/reviews", status_code=201)
def post_review(product_id: int, body: ReviewIn, user: m.User = Depends(current_user), db: Session = Depends(get_db)):
    owned = db.query(m.Entitlement).filter_by(user_id=user.id, product_id=product_id, revoked_at=None).first()  # a refunded purchase no longer counts
    if not owned:
        raise HTTPException(403, "Only verified purchasers can review")
    if db.query(m.Review).filter_by(user_id=user.id, product_id=product_id).first():
        raise HTTPException(409, "Already reviewed")
    db.add(m.Review(user_id=user.id, product_id=product_id, rating=body.rating, body=body.body))
    db.commit()
    return {"ok": True}


class TicketIn(BaseModel):
    email: EmailStr
    subject: str = Field(min_length=1, max_length=200)
    body: str = Field(min_length=1, max_length=5000)
    order_number: str | None = None
    kind: str = "support"


@router.post("/support", status_code=201)
def support(body: TicketIn, request: Request, user: m.User | None = Depends(optional_user), db: Session = Depends(get_db)):
    rate_limit(request, "support", 10)
    order = db.query(m.Order).filter_by(number=body.order_number).first() if body.order_number else None
    if order and (not user or order.user_id != user.id):
        order = None
    shop_id = order.items[0].shop_id if order and order.items else None
    t = m.SupportTicket(user_id=user.id if user else None, email=body.email, subject=body.subject, body=body.body,
                        order_id=order.id if order else None, shop_id=shop_id, kind="dispute" if body.kind == "dispute" else "support")
    db.add(t)
    db.commit()
    if t.kind == "dispute":
        from .. import emails
        emails.admin_alert("New customer dispute", f"Dispute ticket #{t.id}: {t.subject}")
    return {"id": t.id}


class ComplaintIn(BaseModel):
    product_slug: str
    name: str = Field(min_length=1, max_length=100)
    email: EmailStr
    details: str = Field(min_length=1, max_length=5000)


@router.post("/copyright-complaints", status_code=201)
def complaint(body: ComplaintIn, request: Request, db: Session = Depends(get_db)):
    rate_limit(request, "complaint", 10)
    p = db.query(m.Product).filter_by(slug=body.product_slug).first()
    if not p or p.published_at is None:  # never reveals unpublished drafts
        raise HTTPException(404, "Product not found")
    db.add(m.CopyrightComplaint(product_id=p.id, complainant_name=body.name, complainant_email=body.email, details=body.details))
    db.commit()
    from .. import emails
    emails.admin_alert("New copyright complaint", f"A complaint was filed against “{p.title}” by {body.name}. Review it in Admin → Support.")
    return {"ok": True}


@router.get("/subscription-plans")
def plans(db: Session = Depends(get_db)):
    return [{"code": p.code, "audience": p.audience, "prices": p.prices} for p in db.query(m.SubscriptionPlan).filter_by(approved=True, is_active=True)]


@router.post("/subscriptions", status_code=201)
def subscribe(body: dict, user: m.User = Depends(current_user), db: Session = Depends(get_db)):
    """Only owner-approved plans can be subscribed. Paid recurring billing is not enabled until a provider and
    legal terms are approved (docs/PAYMENT_LEGAL_GATES.md); until then only zero-price plans activate."""
    p = db.get(m.SubscriptionPlan, str(body.get("plan_code", "")))
    if not p or not (p.approved and p.is_active):
        raise HTTPException(404, "Plan not available")
    if any(v > 0 for v in p.prices.values()):
        raise HTTPException(409, "Paid subscription billing is not enabled")
    if db.query(m.Subscription).filter_by(user_id=user.id, plan_code=p.code, status="active").first():
        raise HTTPException(409, "Already subscribed")
    db.add(m.Subscription(user_id=user.id, plan_code=p.code))
    db.commit()
    return {"ok": True}


@router.post("/license/verify")
def verify_license(body: dict, request: Request, db: Session = Depends(get_db)):
    """Software licence-key check for products with attributes.license_key. Reveals nothing about other buyers."""
    rate_limit(request, "license", 30)
    e = db.query(m.Entitlement).filter_by(license_key=str(body.get("key", ""))).first()
    if not e:
        return {"valid": False}
    p = db.get(m.Product, e.product_id)
    return {"valid": e.revoked_at is None, "product": p.title, "license_kind": e.license_kind, "version": p.current_version}


# ---------------- affiliates ----------------
@router.post("/affiliate", status_code=201)
def affiliate_join(user: m.User = Depends(current_user), db: Session = Depends(get_db)):
    a = db.query(m.Affiliate).filter_by(user_id=user.id).first()
    if not a:
        import secrets
        a = m.Affiliate(user_id=user.id, code=secrets.token_hex(4).upper())
        db.add(a)
        db.commit()
    return {"code": a.code, "rate_active": commerce.affiliate_bps(db) > 0}


@router.get("/affiliate/me")
def affiliate_me(user: m.User = Depends(current_user), db: Session = Depends(get_db)):
    """Earnings from the ledger (affiliate_payable). Payouts are not enabled until legal/provider gates close."""
    from sqlalchemy import func
    a = db.query(m.Affiliate).filter_by(user_id=user.id).first()
    if not a:
        raise HTTPException(404)
    oids = [o for (o,) in db.query(m.Order.id).filter_by(affiliate_id=a.id)]
    rows = db.query(m.LedgerEntry.currency, func.sum(m.LedgerEntry.amount_minor)).filter(
        m.LedgerEntry.account == "affiliate_payable", m.LedgerEntry.order_id.in_(oids or [0])).group_by(m.LedgerEntry.currency).all()
    return {"code": a.code, "rate_active": commerce.affiliate_bps(db) > 0, "orders": len(oids),
            "earned_minor": {c: -int(s) for c, s in rows}, "payouts_enabled": False}
