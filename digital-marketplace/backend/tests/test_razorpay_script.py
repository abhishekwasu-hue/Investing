"""Exercises scripts/razorpay_testmode_verify.py end to end against a LOCAL MOCK of the Razorpay REST API and a live in-process AMW API.
This validates the script's logic and our webhook/refund handling — it does NOT contact Razorpay."""
import hashlib, hmac, http.server, importlib.util, json, os, threading, time
from pathlib import Path

import pytest
import uvicorn
from conftest import create_published

SCRIPT = Path(__file__).resolve().parents[2] / "scripts" / "razorpay_testmode_verify.py"


class MockRazorpay(http.server.BaseHTTPRequestHandler):
    orders, refunds = {}, {}
    def log_message(self, *a): pass
    def _send(self, code, obj):
        raw = json.dumps(obj).encode(); self.send_response(code); self.send_header("Content-Type", "application/json"); self.end_headers(); self.wfile.write(raw)
    def _auth(self):
        return self.headers.get("Authorization", "").startswith("Basic ")
    def do_POST(self):
        body = json.loads(self.rfile.read(int(self.headers.get("Content-Length", 0))) or b"{}")
        if not self._auth():
            return self._send(401, {"error": {"description": "auth"}})
        if self.path.endswith("/orders"):
            oid = f"order_MOCK{len(self.orders) + 1:04d}"
            self.orders[oid] = {"id": oid, "amount": body["amount"], "currency": body["currency"], "receipt": body.get("receipt"), "status": "created"}
            return self._send(200, self.orders[oid])
        if "/payments/" in self.path and self.path.endswith("/refund"):
            pid = self.path.split("/payments/")[1].split("/")[0]
            done = sum(r["amount"] for r in self.refunds.get(pid, []))
            if done + body["amount"] > 100:  # the mock payment captured 100 paise
                return self._send(400, {"error": {"description": "refund exceeds captured amount"}})
            r = {"id": f"rfnd_MOCK{len(self.refunds.get(pid, [])) + 1}", "amount": body["amount"], "payment_id": pid}
            self.refunds.setdefault(pid, []).append(r)
            return self._send(200, r)
        self._send(404, {})
    def do_GET(self):
        if "/orders/" in self.path and self.path.endswith("/payments"):
            return self._send(200, {"items": [{"id": "pay_MOCK1", "status": "captured", "amount": 100, "amount_refunded": 0}]})
        self._send(404, {})


@pytest.fixture(scope="module")
def mock_server():
    srv = http.server.HTTPServer(("127.0.0.1", 0), MockRazorpay)
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    yield f"http://127.0.0.1:{srv.server_address[1]}/v1"
    srv.shutdown()


def load_script(monkeypatch, base, api=""):
    for k, v in (("RAZORPAY_KEY_ID", "rzp_test_mock"), ("RAZORPAY_KEY_SECRET", "mock_secret"), ("RAZORPAY_WEBHOOK_SECRET", "mock_whsec"), ("RAZORPAY_API_BASE", base), ("AMW_API_URL", api or "http://127.0.0.1:1"), ("TMPDIR", os.environ.get("TMPDIR", "/tmp"))):
        monkeypatch.setenv(k, v)
    spec = importlib.util.spec_from_file_location("rzp_verify", SCRIPT); mod = importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
    mod.STATE_FILE = f"/tmp/amw_rzp_state_{os.getpid()}_{time.time_ns()}.json"
    return mod


def test_live_keys_are_refused(monkeypatch, mock_server):
    mod = load_script(monkeypatch, mock_server)
    monkeypatch.setenv("RAZORPAY_KEY_ID", "rzp_live_abc")
    with pytest.raises(SystemExit) as e:
        mod.key_pair()
    assert "TEST key" in str(e.value)


def test_order_signature_refund_reconcile_phases_against_mock(monkeypatch, mock_server, capsys):
    mod = load_script(monkeypatch, mock_server)
    rep = mod.Report()
    mod.phase_order(rep)
    assert all(ok for _, ok, _ in rep.rows) and len(rep.rows) == 5
    st = mod.load_state(); assert st["order_id"].startswith("order_MOCK") and st["amount"] == 100
    # signature maths: same formula as the app and Razorpay docs; tampering/different order rejected
    sig = hmac.new(b"mock_secret", f"{st['order_id']}|pay_MOCK1".encode(), hashlib.sha256).hexdigest()
    assert mod.verify_checkout_signature(st["order_id"], "pay_MOCK1", sig, "mock_secret")
    assert not mod.verify_checkout_signature(st["order_id"], "pay_MOCK1", "0" * 64, "mock_secret") and not mod.verify_checkout_signature("order_x", "pay_MOCK1", sig, "mock_secret")
    mod.save_state({"payment_id": "pay_MOCK1"})
    rep2 = mod.Report(); mod.phase_refund(rep2); mod.phase_reconcile(rep2)
    assert all(ok for _, ok, _ in rep2.rows), rep2.rows
    out = capsys.readouterr().out
    assert "mock_secret" not in out and "rzp_test_mock" not in out  # secrets never printed


def test_webhook_phase_against_the_real_amw_api_with_razorpay_provider(client, ah, ch, category, monkeypatch, mock_server, db):
    """AMW (provider=razorpay, pointed at the mock API) creates a real order; the script then drives signed webhooks into the running API."""
    from app import models as m
    from app.config import settings
    from app.main import app
    for k, v in (("payment_provider", "razorpay"), ("razorpay_key_id", "rzp_test_mock"), ("razorpay_key_secret", "mock_secret"), ("razorpay_webhook_secret", "mock_whsec"), ("razorpay_api_base", mock_server)):
        monkeypatch.setattr(settings, k, v)
    pid = create_published(client, ah, category, inr=100)
    client.post("/api/cart", headers=ch, json={"product_id": pid})
    o = client.post("/api/checkout", headers=ch, json={"currency": "INR"}).json()
    provider_order = o["payment"]["provider_order_id"]
    assert provider_order.startswith("order_MOCK") and MockRazorpay.orders[provider_order]["amount"] == 100
    server = uvicorn.Server(uvicorn.Config(app, host="127.0.0.1", port=0, log_level="error"))
    t = threading.Thread(target=server.run, daemon=True); t.start()
    while not server.started:
        time.sleep(0.05)
    port = server.servers[0].sockets[0].getsockname()[1]
    try:
        mod = load_script(monkeypatch, mock_server, f"http://127.0.0.1:{port}")
        rep = mod.Report()
        mod.phase_webhook(rep, local_order_id=provider_order, amount=100)
        assert [name for name, ok, _ in rep.rows if not ok] == [], rep.rows
    finally:
        server.should_exit = True; t.join(5)
    db.expire_all()
    assert db.query(m.Order).filter_by(number=o["number"]).one().status == "paid"  # the script's captured event really paid the order
    assert db.query(m.Entitlement).count() == 1 and db.query(m.WebhookEvent).count() == 2  # captured + the amount-mismatch attempt; replay deduplicated
