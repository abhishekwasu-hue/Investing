"""Order creation, payment settlement of state, entitlements, ledger, refunds. All money in integer minor units."""
import secrets
import uuid
from datetime import datetime, timedelta, timezone

from fastapi import HTTPException
from sqlalchemy import func
from sqlalchemy.orm import Session

from .. import models as m
from ..audit import audit
from ..config import settings
from .bizconfig import cfg
from .catalog import is_on_sale
from ..money import apply_bps
from ..payments import get_provider
from ..payments.base import ProviderUnavailable


def utcnow():
    return datetime.now(timezone.utc)


class CommissionNotConfigured(Exception):
    pass


def commission_bps(db: Session, product: m.Product) -> int:
    """First-party products: 0 (direct revenue). Seller products: most specific APPROVED rule
    (shop > category > global); none -> checkout blocked (unapproved terms are never applied)."""
    if product.shop_id is None:
        return 0
    q = db.query(m.CommissionRule).filter_by(approved=True)
    for scope, col, val in (("shop", m.CommissionRule.shop_id, product.shop_id),
                            ("category", m.CommissionRule.category_id, product.category_id)):
        if val is not None:
            r = q.filter(m.CommissionRule.scope == scope, col == val).order_by(m.CommissionRule.id.desc()).first()
            if r:
                return r.rate_bps
    r = q.filter(m.CommissionRule.scope == "global").order_by(m.CommissionRule.id.desc()).first()
    if r:
        return r.rate_bps
    raise CommissionNotConfigured(product.id)


def price_of(product: m.Product, currency: str, license_kind: str, country: str | None = None) -> m.ProductPrice | None:
    """Country-specific price wins over the default (country NULL) price."""
    best = None
    for p in product.prices:
        if p.currency == currency and p.license_kind == license_kind:
            if country and p.country == country.upper():
                return p
            if p.country is None:
                best = p
    return best


def campaign_bps(db: Session, product: m.Product, at=None) -> int:
    """Highest active campaign percentage applying to this product (0 if none)."""
    at = at or utcnow()
    # one query per request/session (memoised on the session): [(bps, product_ids|None, shop_id, starts, ends)]
    cache = db.info.get("campaigns")
    if cache is None:
        cache = [(c.percent_bps, {i.product_id for i in c.items} or None, c.shop_id, c.starts_at, c.ends_at) for c in db.query(m.Campaign).filter(m.Campaign.is_active.is_(True)).all()]
        db.info["campaigns"] = cache
    best = 0
    for bps, pids, shop_id, starts, ends in cache:
        if starts <= at <= ends and ((pid_ok := (product.id in pids)) if pids is not None else (shop_id is not None and shop_id == product.shop_id)):
            best = max(best, bps)
    return best


COUPON_HOLD_MINUTES = 30


def validate_coupon(db: Session, code: str, currency: str, user_id: int) -> m.Coupon:
    c = db.query(m.Coupon).filter(func.lower(m.Coupon.code) == code.strip().lower()).first()
    if c and c.max_uses is not None:  # serialise buyers racing for the last use (unlimited coupons need no lock)
        db.refresh(c, with_for_update=True)
    now = utcnow()
    bad = (not c or not c.is_active or (c.max_uses is not None and c.used_count >= c.max_uses)
           or (c.valid_from and c.valid_from > now) or (c.valid_to and c.valid_to < now)
           or (c.kind == "fixed" and c.currency != currency))
    if not bad and c.max_uses is not None:  # other buyers who are paying right now hold their use for a short time
        held = db.query(m.Order).filter(m.Order.coupon_id == c.id, m.Order.status == "pending", m.Order.user_id != user_id,
                                        m.Order.created_at >= now - timedelta(minutes=COUPON_HOLD_MINUTES)).count()
        bad = c.used_count + held >= c.max_uses
    if bad:
        raise HTTPException(400, "Coupon is not valid")
    return c


def coupon_shares(coupon: m.Coupon, items: list[tuple[int | None, int]]) -> list[int]:
    """Discount per line for a valid coupon. items = (shop_id, price after campaign). Used by checkout AND the cart preview, so both always agree."""
    out = [0] * len(items)
    elig = [i for i, x in enumerate(items) if coupon.shop_id is None or x[0] == coupon.shop_id]
    if not elig:
        raise HTTPException(400, "Coupon does not apply to these items")
    base = sum(items[i][1] for i in elig)
    total_disc = min(base, apply_bps(base, coupon.value) if coupon.kind == "percent" else coupon.value)
    left = total_disc
    for n, i in enumerate(elig):  # proportional allocation, remainder on the last eligible line
        d = left if n == len(elig) - 1 else total_disc * items[i][1] // base
        out[i] = d
        left -= d
    return out


def affiliate_bps(db: Session) -> int:
    """Approved affiliate rate (rule scope 'affiliate'); 0 when no approved terms exist."""
    r = db.query(m.CommissionRule).filter_by(scope="affiliate", approved=True).order_by(m.CommissionRule.id.desc()).first()
    return r.rate_bps if r else 0


def create_order(db: Session, user: m.User, currency: str, coupon_code: str | None, idem: str | None, ref: str | None = None) -> tuple[m.Order, m.Payment | None, dict]:
    if idem:
        ex = db.query(m.Order).filter_by(user_id=user.id, idempotency_key=idem).first()
        if ex:
            pay = db.query(m.Payment).filter_by(order_id=ex.id).order_by(m.Payment.id.desc()).first()
            # a retried request must still be payable: hand the browser the same payment details again
            again = pay is not None and pay.provider != "free" and ex.status in ("pending", "failed")
            return ex, pay, get_provider(pay.provider).client_payload(pay.provider_order_id, pay.amount_minor, pay.currency) if again else {}
    if currency not in cfg("currency.supported"):
        raise HTTPException(400, "Unsupported currency")
    cart = db.query(m.CartItem).filter_by(user_id=user.id).all()
    if not cart:
        raise HTTPException(400, "Cart is empty")
    owned = {e.product_id for e in db.query(m.Entitlement).filter_by(user_id=user.id).filter(m.Entitlement.revoked_at.is_(None))}
    lines = []
    for ci in cart:
        p = db.get(m.Product, ci.product_id)
        if not is_on_sale(p):
            raise HTTPException(400, f"Product {ci.product_id} is not available")
        if p.id in owned:
            raise HTTPException(400, f"'{p.title}' is already in your library")
        pr = price_of(p, currency, ci.license_kind, user.country)
        if not pr:
            raise HTTPException(400, f"'{p.title}' has no {ci.license_kind} price in {currency}")
        try:
            bps = commission_bps(db, p)
        except CommissionNotConfigured:
            raise HTTPException(409, f"'{p.title}': marketplace commission terms are not approved yet")
        lines.append((p, ci.license_kind, pr.amount_minor, bps))
    subtotal = sum(x[2] for x in lines)
    camp = [apply_bps(x[2], campaign_bps(db, x[0])) for x in lines]  # campaign discount per line
    coupon, discounts = None, [0] * len(lines)
    if coupon_code:
        coupon = validate_coupon(db, coupon_code, currency, user.id)
        discounts = coupon_shares(coupon, [(x[0].shop_id, x[2] - camp[i]) for i, x in enumerate(lines)])
    discounts = [d + c for d, c in zip(discounts, camp)]  # item discount = campaign + coupon share
    disc_total = sum(discounts)
    taxes = [apply_bps(x[2] - d, cfg("tax.rate_bps")) if cfg("tax.enabled") else 0 for x, d in zip(lines, discounts)]  # tax-exclusive; 0 unless the owner enabled tax
    tax_total = sum(taxes)
    total = subtotal - disc_total + tax_total
    aff = db.query(m.Affiliate).filter_by(code=ref.upper(), is_active=True).first() if ref else None
    if aff and aff.user_id == user.id:
        aff = None  # no self-referral
    abps = affiliate_bps(db) if aff else 0
    order = m.Order(affiliate_id=aff.id if aff and abps else None, number=f"AMW-{uuid.uuid4().hex[:10].upper()}", user_id=user.id, currency=currency, subtotal_minor=subtotal,
                    discount_minor=disc_total, tax_minor=tax_total, total_minor=total, coupon_id=coupon.id if coupon else None,
                    idempotency_key=idem)
    for (p, lk, amt, bps), d, tx in zip(lines, discounts, taxes):
        net = amt - d
        com = apply_bps(net, bps)
        order.items.append(m.OrderItem(product_id=p.id, shop_id=p.shop_id, title_snapshot=p.title, version_snapshot=p.current_version,
                                       license_kind=lk, list_price_minor=amt, discount_minor=d, net_minor=net,
                                       tax_minor=tx, commission_bps=bps, commission_minor=com, seller_net_minor=net - com if p.shop_id else 0,
                                       affiliate_minor=min(apply_bps(net, abps), com) if p.shop_id else apply_bps(net, abps)))
    db.add(order)
    db.flush()
    if total == 0:  # free items: no payment involved
        pay = m.Payment(order_id=order.id, provider="free", provider_order_id=f"free_{order.number}", status="succeeded",
                        amount_minor=0, currency=currency, is_sandbox=False)
        db.add(pay)
        db.flush()
        fulfil_paid(db, order, pay)
        return order, pay, {}
    prov = get_provider()
    try:
        res = prov.create_order(order_number=order.number, amount_minor=total, currency=currency)
    except ProviderUnavailable:
        raise HTTPException(503, "The payment service is not responding. Nothing was charged; please try again in a moment.")
    pay = m.Payment(order_id=order.id, provider=prov.name, provider_order_id=res["provider_order_id"], amount_minor=total,
                    currency=currency, is_sandbox=prov.is_sandbox)
    db.add(pay)
    db.flush()
    return order, pay, res["client"]


def _ledger(db, txn, etype, account, amount, order, item=None, shop=None):
    if amount:
        db.add(m.LedgerEntry(txn_id=txn, entry_type=etype, account=account, order_id=order.id, order_item_id=item.id if item else None,
                             shop_id=shop, currency=order.currency, amount_minor=amount))


def fulfil_paid(db: Session, order: m.Order, pay: m.Payment) -> None:
    """Idempotent: only the first call on a pending order has effect."""
    if order.status == "paid" or order.status in ("refunded", "partially_refunded"):
        return
    order.status, order.paid_at = "paid", utcnow()
    for it in order.items:
        txn = f"sale:{it.id}"
        _ledger(db, txn, "sale", "gateway_clearing", it.net_minor + it.tax_minor, order, it, it.shop_id)
        if it.tax_minor:
            _ledger(db, txn, "sale", "tax_payable", -it.tax_minor, order, it, None)
        if it.shop_id is None:
            _ledger(db, txn, "sale", "direct_revenue", -it.net_minor, order, it)
        else:
            _ledger(db, txn, "sale", "platform_commission", -it.commission_minor, order, it, it.shop_id)
            _ledger(db, txn, "sale", "seller_payable", -it.seller_net_minor, order, it, it.shop_id)
        if it.affiliate_minor:  # platform-funded; reduces platform revenue, never the seller's share
            _ledger(db, txn, "sale", "platform_commission" if it.shop_id else "direct_revenue", it.affiliate_minor, order, it, None)
            _ledger(db, txn, "sale", "affiliate_payable", -it.affiliate_minor, order, it, None)
        prod = db.get(m.Product, it.product_id)
        targets = [prod]
        if prod.kind == "bundle":
            targets += [db.get(m.Product, b.item_id) for b in db.query(m.BundleItem).filter_by(bundle_id=prod.id)]
        for t in targets:
            if not db.query(m.Entitlement).filter_by(order_item_id=it.id, product_id=t.id).first():
                db.add(m.Entitlement(user_id=order.user_id, product_id=t.id, order_item_id=it.id, license_kind=it.license_kind,
                                     max_downloads=cfg("download.max_per_file"),
                                     license_key=("AMW-" + secrets.token_hex(8).upper()) if (t.attributes or {}).get("license_key") else None))
        if it.shop_id:
            shop = db.get(m.Shop, it.shop_id)
            db.add(m.Notification(user_id=shop.seller.user_id, kind="sale", message=f"New sale: {it.title_snapshot}"))
    if order.coupon_id:
        db.query(m.Coupon).filter_by(id=order.coupon_id).update({"used_count": m.Coupon.used_count + 1})  # counted by the database: parallel payments cannot overwrite each other
    db.query(m.CartItem).filter(m.CartItem.user_id == order.user_id, m.CartItem.product_id.in_([i.product_id for i in order.items])).delete()  # items added after checkout stay
    if not db.query(m.Invoice).filter_by(order_id=order.id).first():
        db.add(m.Invoice(order_id=order.id, number=order.number.replace("AMW-", "INV-"),
                         data={"currency": order.currency, "subtotal_minor": order.subtotal_minor, "discount_minor": order.discount_minor,
                               "tax_minor": order.tax_minor, "total_minor": order.total_minor,
                               "lines": [{"title": i.title_snapshot, "net_minor": i.net_minor} for i in order.items]},
                         legal_review_status="not_reviewed"))
    audit(db, order.user_id, "order.paid", "order", order.id, payment_id=pay.id)
    from .. import emails
    emails.order_paid(db, order)


def process_event(db: Session, provider, raw: bytes, headers: dict) -> str:
    from sqlalchemy.exc import IntegrityError
    ev = provider.verify_webhook(raw, headers)  # raises InvalidSignature
    try:
        with db.begin_nested():
            db.add(m.WebhookEvent(provider=provider.name, event_id=ev.event_id, event_type=ev.type, payload=ev.raw or {}))
            db.flush()
    except IntegrityError:
        return "duplicate"
    pay = db.query(m.Payment).filter_by(provider=provider.name, provider_order_id=ev.provider_order_id).with_for_update().first()
    if not pay:
        return "unknown_order"
    if ev.amount_minor != pay.amount_minor or ev.currency != pay.currency:
        audit(db, None, "payment.amount_mismatch", "payment", pay.id, got=ev.amount_minor)
        from .. import emails
        emails.admin_alert("Payment amount mismatch", f"Webhook amount {ev.amount_minor} {ev.currency} did not match payment {pay.id}. The order was NOT marked paid.")
        return "amount_mismatch"
    order = db.get(m.Order, pay.order_id)
    if ev.type == "payment.captured":
        if pay.status != "succeeded":
            pay.status, pay.provider_payment_id = "succeeded", ev.provider_payment_id
            fulfil_paid(db, order, pay)
        return "paid"
    if ev.type == "payment.failed":
        if pay.status == "created":
            pay.status, pay.failure_reason = "failed", (ev.failure_reason or "")[:255]
            if order.status == "pending":
                order.status = "failed"
                from .. import emails
                emails.payment_failed(db, order)
        return "failed"
    return "ignored"


def confirm_checkout(db: Session, user: m.User, provider_order_id: str, payment_id: str, signature: str) -> str:
    """Razorpay Checkout callback. Signature is verified against OUR stored provider order id, then fulfilment runs through the same
    idempotent path as the webhook (whichever arrives first wins; the other is a no-op)."""
    from ..payments.razorpay import RazorpayProvider
    prov = get_provider("razorpay")
    pay = db.query(m.Payment).filter_by(provider="razorpay", provider_order_id=provider_order_id).with_for_update().first()
    order = db.get(m.Order, pay.order_id) if pay else None
    if not pay or order.user_id != user.id:
        raise HTTPException(404, "Payment not found")
    if not RazorpayProvider.verify_checkout_signature(pay.provider_order_id, payment_id, signature):
        audit(db, user.id, "payment.bad_checkout_signature", "payment", pay.id)
        db.commit()
        raise HTTPException(400, "Invalid payment signature")
    if pay.status != "succeeded":
        pay.status, pay.provider_payment_id = "succeeded", payment_id
        fulfil_paid(db, order, pay)
    return order.status


def refund_order(db: Session, order: m.Order, amount_minor: int | None, reason: str, actor: m.User) -> m.Refund:
    """Refund up to the remaining paid amount; allocated across items in order; ledger is reversed proportionally."""
    if order.status not in ("paid", "partially_refunded"):
        raise HTTPException(409, "Order is not refundable")
    pay = db.query(m.Payment).filter_by(order_id=order.id, status="succeeded").first()
    already = sum(i.refunded_minor for i in order.items)
    remaining = order.total_minor - already
    amount = remaining if amount_minor is None else amount_minor
    if amount <= 0 or amount > remaining:
        raise HTTPException(400, "Invalid refund amount")
    pid = f"refund:{uuid.uuid4().hex[:12]}"
    left = amount
    for it in order.items:
        gross = it.net_minor + it.tax_minor
        cap = gross - it.refunded_minor
        r = min(cap, left)
        if r <= 0:
            continue
        left -= r
        prior = it.refunded_minor
        it.refunded_minor += r
        tax_rev = (it.tax_minor * it.refunded_minor // gross) - (it.tax_minor * prior // gross) if it.tax_minor else 0  # tax share of this refund
        net_part = r - tax_rev
        net_prior, net_after = prior - (it.tax_minor * prior // gross if it.tax_minor else 0), it.refunded_minor - (it.tax_minor * it.refunded_minor // gross if it.tax_minor else 0)
        # share of the commission returned so far, computed on the running total: several partial refunds add up to exactly the original commission
        com = (it.commission_minor * net_after // it.net_minor) - (it.commission_minor * net_prior // it.net_minor) if it.shop_id and it.net_minor else 0
        seller = net_part - com
        aff_rev = (it.affiliate_minor * net_after // it.net_minor) - (it.affiliate_minor * net_prior // it.net_minor) if it.affiliate_minor and it.net_minor else 0
        _ledger(db, pid, "refund", "gateway_clearing", -r, order, it, it.shop_id)
        if tax_rev:
            _ledger(db, pid, "refund", "tax_payable", tax_rev, order, it, None)
        if it.shop_id is None:
            _ledger(db, pid, "refund", "direct_revenue", net_part, order, it)
        else:
            _ledger(db, pid, "refund", "platform_commission", com, order, it, it.shop_id)
            _ledger(db, pid, "refund", "seller_payable", seller, order, it, it.shop_id)
        if aff_rev:
            _ledger(db, pid, "refund", "platform_commission" if it.shop_id else "direct_revenue", -aff_rev, order, it, None)
            _ledger(db, pid, "refund", "affiliate_payable", aff_rev, order, it, None)
        if it.refunded_minor == gross:
            for e in db.query(m.Entitlement).filter_by(order_item_id=it.id):
                e.revoked_at = utcnow()
    prov_id = None
    if pay.provider != "free" and amount:
        try:
            prov_id = get_provider(pay.provider).refund(provider_payment_id=pay.provider_payment_id or pay.provider_order_id, amount_minor=amount,
                                                        idempotency_key=f"{order.number}-{already}-{amount}")  # same refund retried = same key
        except ProviderUnavailable:
            raise HTTPException(503, "The payment service did not confirm the refund. Nothing was recorded; retry the same refund — it cannot be paid twice.")
    rf = m.Refund(order_id=order.id, payment_id=pay.id, amount_minor=amount, reason=reason, provider_refund_id=prov_id, created_by=actor.id)
    db.add(rf)
    order.status = "refunded" if amount == remaining else "partially_refunded"
    audit(db, actor.id, "order.refund", "order", order.id, amount=amount)
    db.flush()
    from .. import emails
    emails.refund(db, order, amount, order.status == "refunded")
    return rf


def seller_balance(db: Session, shop_id: int, currency: str, before=None) -> int:
    """Unsettled amount owed to the shop = -(sum of seller_payable entries not yet settled)."""
    q = db.query(func.coalesce(func.sum(m.LedgerEntry.amount_minor), 0)).filter_by(shop_id=shop_id, account="seller_payable", currency=currency)
    if before is not None:  # hold period: earnings count only when old enough; refunds and settlements always count (money already returned is never paid out)
        q = q.filter((m.LedgerEntry.entry_type != "sale") | (m.LedgerEntry.created_at <= before))
    s = q.scalar()
    return -int(s)


def settle_shop(db: Session, shop_id: int, currency: str, actor: m.User) -> m.Settlement | None:
    if settings.live_settlements_enabled is False:
        sandbox = True
    else:
        raise HTTPException(409, "Live settlements are not implemented/approved")
    db.query(m.Shop).filter_by(id=shop_id).with_for_update().one()  # two parallel runs must not pay the same balance twice
    hold = cfg("payout.hold_days")
    bal = seller_balance(db, shop_id, currency, before=utcnow() - timedelta(days=hold) if hold else None)
    if bal <= 0 or bal < cfg("payout.min_minor"):
        return None
    st = m.Settlement(shop_id=shop_id, currency=currency, amount_minor=bal, status="sandbox_paid", is_sandbox=sandbox)
    db.add(st)
    db.flush()
    txn = f"settle:{st.id}"
    for acct, amt in (("seller_payable", bal), ("settlement_cash", -bal)):
        db.add(m.LedgerEntry(txn_id=txn, entry_type="settlement", account=acct, shop_id=shop_id, currency=currency,
                             amount_minor=amt, settlement_id=st.id))
    audit(db, actor.id, "settlement.sandbox", "shop", shop_id, amount=bal)
    return st
