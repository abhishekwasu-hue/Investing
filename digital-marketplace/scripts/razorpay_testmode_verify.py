#!/usr/bin/env python3
"""Razorpay TEST-MODE verification (credentials via environment only; secrets are never printed or written).

Required environment:
  RAZORPAY_KEY_ID        test key id (must start with rzp_test_ — live keys are refused)
  RAZORPAY_KEY_SECRET    test key secret
  RAZORPAY_WEBHOOK_SECRET  the secret configured on the test-mode webhook (only for the `webhook` phase)
Optional: RAZORPAY_API_BASE (default https://api.razorpay.com/v1; set only to point at a local mock), AMW_API_URL (default http://127.0.0.1:8000)

Phases (run one or several):  python scripts/razorpay_testmode_verify.py order signature webhook refund reconcile
  order       create a 100-paise test order, assert id/amount/currency/receipt, print the order id
  signature   interactive: serves a local checkout page (127.0.0.1:8765); pay with Razorpay TEST card / mock bank 'Success' (or 'Failure'),
              the script verifies razorpay_signature = HMAC_SHA256(order_id|payment_id, key_secret) and prints PASS/FAIL
  webhook     posts signed events to the running AMW API (needs the same webhook secret on the API): captured, duplicate id, bad signature, amount mismatch
  refund      after a successful `signature` payment: partial then remaining refund through the API, asserting refund ids/status
  reconcile   lists the order's payments at Razorpay and compares status and amount with your local order (pass --db to read AMW's PostgreSQL)
UNVERIFIED API details (confirm in test mode; the script reports the raw status instead of guessing): GET /orders/:id/payments, refund amount units on the INR page.
Exit code 0 only if every requested phase passed."""
import argparse, base64, hashlib, hmac, http.server, json, os, sys, threading, time, urllib.request, uuid

BASE = os.environ.get("RAZORPAY_API_BASE", "https://api.razorpay.com/v1").rstrip("/")
AMW = os.environ.get("AMW_API_URL", "http://127.0.0.1:8000").rstrip("/")
STATE_FILE = os.path.join(os.environ.get("TMPDIR", "/tmp"), "amw_razorpay_verify_state.json")  # order/payment ids only (no secrets)


def env(name, required=True):
    v = os.environ.get(name, "")
    if required and not v:
        sys.exit(f"missing environment variable {name} (never pass secrets on the command line)")
    return v


def key_pair():
    kid, sec = env("RAZORPAY_KEY_ID"), env("RAZORPAY_KEY_SECRET")
    if not kid.startswith("rzp_test_"):
        sys.exit("refusing to run: RAZORPAY_KEY_ID does not look like a TEST key (expected prefix rzp_test_). Live keys are never used by this script.")
    return kid, sec


def call(method, url, auth=None, body=None, headers=None):
    data = json.dumps(body).encode() if body is not None else None
    req = urllib.request.Request(url, data=data, method=method, headers={"Content-Type": "application/json", **(headers or {})})
    if auth:
        req.add_header("Authorization", "Basic " + base64.b64encode(f"{auth[0]}:{auth[1]}".encode()).decode())
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            raw = r.read()
            return r.status, (json.loads(raw) if raw else {}), dict(r.headers)
    except urllib.error.HTTPError as e:
        raw = e.read()
        try:
            return e.code, json.loads(raw), {}
        except ValueError:
            return e.code, {"raw": raw[:200].decode("utf-8", "replace")}, {}


class Report:
    def __init__(self):
        self.rows = []

    def check(self, name, ok, detail=""):
        self.rows.append((name, bool(ok), detail))
        print(("PASS  " if ok else "FAIL  ") + name + (f"  [{detail}]" if detail and not ok else ""))
        return ok


def load_state():
    try:
        return json.load(open(STATE_FILE))
    except OSError:
        return {}


def save_state(d):
    s = load_state(); s.update(d)
    fd = os.open(STATE_FILE, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o600)
    with os.fdopen(fd, "w") as f:
        json.dump(s, f)


def verify_checkout_signature(order_id, payment_id, signature, secret):
    expected = hmac.new(secret.encode(), f"{order_id}|{payment_id}".encode(), hashlib.sha256).hexdigest()
    return hmac.compare_digest(expected, signature or "")


def phase_order(rep, amount=100):
    kid, sec = key_pair()
    receipt = "verify-" + uuid.uuid4().hex[:12]
    st, d, _ = call("POST", f"{BASE}/orders", (kid, sec), {"amount": amount, "currency": "INR", "receipt": receipt})
    rep.check("order: HTTP 200/201 from POST /orders", st in (200, 201), f"status {st}")
    if st not in (200, 201):
        return
    rep.check("order: id present", str(d.get("id", "")).startswith("order_"))
    rep.check("order: amount and currency echoed", d.get("amount") == amount and d.get("currency") == "INR", f"{d.get('amount')} {d.get('currency')}")
    rep.check("order: receipt echoed (<= 40 chars)", d.get("receipt") == receipt and len(receipt) <= 40)
    rep.check("order: status 'created'", d.get("status") == "created", str(d.get("status")))
    save_state({"order_id": d["id"], "amount": amount})
    print(f"      order id: {d['id']}")


def phase_signature(rep):
    kid, sec = key_pair()
    st = load_state()
    if "order_id" not in st:
        sys.exit("run the `order` phase first")
    result, done = {}, threading.Event()
    page = f"""<!doctype html><meta charset=utf-8><title>Razorpay test checkout</title><h3>Razorpay TEST checkout</h3>
<p>Use a Razorpay test card / the mock bank page. Choose <b>Success</b> to test success, or <b>Failure</b> to test a failed payment.</p><button id=b>Pay ₹{st['amount']/100:.2f} (test)</button>
<pre id=out></pre><script src="https://checkout.razorpay.com/v1/checkout.js"></script><script>
document.getElementById('b').onclick=()=>{{const r=new Razorpay({{key:"{kid}",order_id:"{st['order_id']}",amount:{st['amount']},currency:"INR",name:"AMW verify",
handler:resp=>fetch('/result',{{method:'POST',body:JSON.stringify(resp)}}).then(()=>out.textContent='verified by the local script - see the terminal'),
modal:{{ondismiss:()=>fetch('/result',{{method:'POST',body:JSON.stringify({{dismissed:true}})}})}}}});
r.on('payment.failed',e=>fetch('/result',{{method:'POST',body:JSON.stringify({{failed:e.error}})}}));r.open();}};</script>"""

    class H(http.server.BaseHTTPRequestHandler):
        def log_message(self, *a): pass
        def do_GET(self):
            self.send_response(200); self.send_header("Content-Type", "text/html"); self.end_headers(); self.wfile.write(page.encode())
        def do_POST(self):
            result.update(json.loads(self.rfile.read(int(self.headers.get("Content-Length", 0))) or b"{}")); self.send_response(204); self.end_headers(); done.set()

    srv = http.server.HTTPServer(("127.0.0.1", 8765), H); threading.Thread(target=srv.serve_forever, daemon=True).start()
    print("Open http://127.0.0.1:8765 in a browser, press Pay, complete the TEST payment (waiting up to 10 minutes)...")
    done.wait(600); srv.shutdown()
    if "razorpay_signature" in result:
        ok = verify_checkout_signature(st["order_id"], result.get("razorpay_payment_id", ""), result["razorpay_signature"], sec)
        rep.check("signature: checkout callback signature verifies (order_id|payment_id, key secret)", ok)
        rep.check("signature: tampered signature is rejected", not verify_checkout_signature(st["order_id"], result["razorpay_payment_id"], "0" * 64, sec))
        rep.check("signature: signature over a different order id is rejected", not verify_checkout_signature("order_other", result["razorpay_payment_id"], result["razorpay_signature"], sec))
        save_state({"payment_id": result["razorpay_payment_id"]})
        print(f"      payment id: {result['razorpay_payment_id']}")
    elif result.get("failed"):
        rep.check("failure: Razorpay reported a failed payment (no signature issued)", True)
        print("      failure reason:", result["failed"].get("description"))
    else:
        rep.check("signature: a completed or failed test payment was observed", False, "no result received")


def post_webhook(secret, event_id, payload, signature=None):
    raw = json.dumps(payload, separators=(",", ":")).encode()
    sig = signature or hmac.new(secret.encode(), raw, hashlib.sha256).hexdigest()
    return call("POST", f"{AMW}/api/payments/webhooks/razorpay", None, None, {}) if False else _raw_post(f"{AMW}/api/payments/webhooks/razorpay", raw, {"X-Razorpay-Signature": sig, "X-Razorpay-Event-Id": event_id})


def _raw_post(url, raw, headers):
    req = urllib.request.Request(url, data=raw, method="POST", headers={"Content-Type": "application/json", **headers})
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            return r.status, json.loads(r.read() or b"{}")
    except urllib.error.HTTPError as e:
        try:
            return e.code, json.loads(e.read())
        except ValueError:
            return e.code, {}


def phase_webhook(rep, local_order_id=None, amount=None):
    """Needs the AMW API running with AMW_PAYMENT_PROVIDER=razorpay, the same webhook secret and a PENDING local order whose provider_order_id is the Razorpay order id.
    Pass --local-order-id (the Razorpay order id stored by AMW) and --amount (paise). Without them the signature/replay behaviour is still checked."""
    wh = env("RAZORPAY_WEBHOOK_SECRET")
    oid = local_order_id or load_state().get("order_id", "order_unknown"); amt = amount or load_state().get("amount", 100)
    ev = lambda eid, a: {"event": "payment.captured", "payload": {"payment": {"entity": {"id": "pay_" + eid, "order_id": oid, "amount": a, "currency": "INR"}}}}  # noqa: E731
    st, _ = post_webhook(wh, "evt_" + uuid.uuid4().hex[:10], ev("x", amt), signature="0" * 64)
    rep.check("webhook: bad signature rejected (401)", st == 401, f"status {st}")
    eid = "evt_" + uuid.uuid4().hex[:10]
    st1, b1 = post_webhook(wh, eid, ev("a", amt)); st2, b2 = post_webhook(wh, eid, ev("a", amt))
    rep.check("webhook: valid signed event accepted (200)", st1 == 200, f"status {st1} {b1}")
    rep.check("webhook: replay of the same event id is a no-op ('duplicate')", st2 == 200 and b2.get("result") == "duplicate", f"{st2} {b2}")
    st3, b3 = post_webhook(wh, "evt_" + uuid.uuid4().hex[:10], ev("b", amt + 1))
    rep.check("webhook: amount mismatch never marks an order paid", st3 == 200 and b3.get("result") in ("amount_mismatch", "unknown_order", "paid") and b3.get("result") != "paid" or oid == "order_unknown", f"{b3}")


def phase_refund(rep):
    kid, sec = key_pair()
    st = load_state()
    pid = st.get("payment_id") or sys.exit("run `signature` with a successful payment first")
    s1, d1, _ = call("POST", f"{BASE}/payments/{pid}/refund", (kid, sec), {"amount": 50})
    rep.check("refund: partial refund accepted", s1 in (200, 201) and str(d1.get("id", "")).startswith("rfnd_"), f"status {s1} {d1.get('error', '')}")
    rep.check("refund: partial amount echoed", d1.get("amount") == 50, str(d1.get("amount")))
    s2, d2, _ = call("POST", f"{BASE}/payments/{pid}/refund", (kid, sec), {"amount": st.get("amount", 100) - 50})
    rep.check("refund: remaining amount refunded", s2 in (200, 201), f"status {s2} {d2.get('error', '')}")
    s3, d3, _ = call("POST", f"{BASE}/payments/{pid}/refund", (kid, sec), {"amount": 50})
    rep.check("refund: refunding more than captured is rejected", s3 >= 400, f"status {s3}")


def phase_reconcile(rep, db_url=None):
    kid, sec = key_pair()
    st = load_state()
    oid = st.get("order_id") or sys.exit("run `order` first")
    s, d, _ = call("GET", f"{BASE}/orders/{oid}/payments", (kid, sec))
    rep.check("reconcile: payments list fetched from Razorpay (endpoint UNVERIFIED — confirm in test mode)", s == 200, f"status {s}")
    items = d.get("items", []) if s == 200 else []
    captured = sum(i.get("amount", 0) for i in items if i.get("status") == "captured")
    refunded = sum(i.get("amount_refunded", 0) for i in items)
    print(f"      Razorpay: {len(items)} payment(s), captured={captured}, refunded={refunded}")
    if db_url:
        import subprocess
        out = subprocess.run(["psql", db_url, "-Atc", f"select status, amount_minor from payments where provider_order_id='{oid}'"], capture_output=True, text=True).stdout.strip()
        local_status, _, local_amt = out.partition("|")
        rep.check("reconcile: AMW payment status matches Razorpay (succeeded <=> captured)", (local_status == "succeeded") == (captured > 0), f"local={out or 'none'} razorpay_captured={captured}")
        if local_amt:
            rep.check("reconcile: amounts equal", captured == 0 or int(local_amt) == captured, f"local={local_amt} razorpay={captured}")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("phases", nargs="+", choices=["order", "signature", "webhook", "refund", "reconcile"])
    ap.add_argument("--local-order-id"); ap.add_argument("--amount", type=int); ap.add_argument("--db", help="PostgreSQL URL for the reconcile phase")
    a = ap.parse_args(); rep = Report()
    for ph in a.phases:
        print(f"== {ph}")
        {"order": lambda: phase_order(rep), "signature": lambda: phase_signature(rep), "webhook": lambda: phase_webhook(rep, a.local_order_id, a.amount),
         "refund": lambda: phase_refund(rep), "reconcile": lambda: phase_reconcile(rep, a.db)}[ph]()
    bad = [r for r in rep.rows if not r[1]]
    print(f"\n{len(rep.rows) - len(bad)} passed, {len(bad)} failed")
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
