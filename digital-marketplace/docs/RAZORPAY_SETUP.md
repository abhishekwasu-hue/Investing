# Razorpay test-mode setup (exact steps)
Sources: `research/RAZORPAY_VERIFICATION.md` (fetched official pages; items marked UNVERIFIED there are repeated below). Nothing here enables live payments.
## 1. What is already built (no code change needed)
Orders API create-order (amount in smallest unit, receipt ≤ 40 chars, HTTP Basic auth) · Standard Checkout button in the cart (loads `https://checkout.razorpay.com/v1/checkout.js`) · server-side check of `razorpay_signature = HMAC-SHA256(order_id|payment_id, key_secret)` using OUR stored order id · webhook endpoint `POST /api/payments/webhooks/razorpay` (header `X-Razorpay-Signature`, HMAC-SHA256 of the raw body with the webhook secret, `x-razorpay-event-id` used for replay protection, amount/currency cross-check) · refunds (`POST /v1/payments/:id/refund`, partial supported) · events handled: `payment.captured`, `order.paid` (= paid), `payment.failed`, others ignored. Tested with **mocked** Razorpay responses only (`tests/test_security.py`) — never against Razorpay's servers.
## 2. Get test credentials (owner action)
1. Create/log in to a Razorpay account (razorpay.com). Switch the Dashboard to **Test mode**.
2. Account & Settings → API Keys → **Generate Key** (Owner/Admin). Copy Key Id and Key Secret now (the secret is shown once). *Expected Key Id starts with `rzp_test_` — this prefix is UNVERIFIED in the docs; the app treats any other prefix as LIVE and refuses to use it unless `AMW_LIVE_PAYMENTS_ENABLED=true`, so a wrong assumption fails safe.*
3. Dashboard (Test mode) → Webhooks → add webhook: URL `https://<public-host>/api/payments/webhooks/razorpay`, choose a secret (random, ≥ 20 chars; different from the API secret), events: `order.paid`, `payment.failed` (and `payment.captured` if listed). Docs: a public URL on port 80/443 is required (no localhost). For laptop testing use a tunnel (docs suggest zrok; ngrok.io and loca.lt are blocked). Webhooks are optional for a local test because the Checkout callback also confirms the payment, but they are the authority in production.
## 3. Configure (never commit keys)
Put these in `deploy/.env` (git-ignored) or the shell — **no source change**:
```
AMW_PAYMENT_PROVIDER=razorpay
AMW_RAZORPAY_KEY_ID=rzp_test_xxxxxxxx
AMW_RAZORPAY_KEY_SECRET=...            # keep secret
AMW_RAZORPAY_WEBHOOK_SECRET=...        # the webhook secret from step 2.3
AMW_LIVE_PAYMENTS_ENABLED=false        # must stay false for test
AMW_ENV=development                    # production refuses sandbox provider but allows razorpay
```
Restart the API. In the cart, the button reads **"Pay securely with Razorpay (test mode)"**.
## 4. Test checklist (record results in TEST_REPORT.md)
- Success: use the mock bank page's **Success** button (test cards accept any CVV and a future expiry; India-specific card numbers and test UPI IDs were not retrievable — take them from the Dashboard's test-card page). Expect redirect to Library, order `paid`, entitlement created, one invoice record.
- Failure: mock bank **Failure** → order `failed`, no access.
- Duplicate webhook: Dashboard → resend the event → response `duplicate`, no second entitlement.
- Refund: Admin → Orders → Refund → status `refunded`/`partially_refunded`, access revoked, ledger balanced (Admin → Ledger).
- Close the Checkout window → message shown; order stays `pending`.
## 5. Known unverified points (confirm in the Dashboard or with Razorpay support)
INR/paise example (only the generic "smallest subunit" rule was fetched); refund amount unit; authorised-payment auto-refund window (3 vs 5 days across pages); auto-capture default (search snippet only — check Dashboard → capture settings, must be automatic for instant delivery); extra CSP domains beyond `checkout.razorpay.com`/`api.razorpay.com` (the app allows exactly those; if the modal's images/frames are blocked we add what the browser console reports); India KYC document list; whether licensed e-books are an allowed category; international-payments activation (Dashboard → International payments, needs KYC + site policy pages; no fixed approval time).
## 6. Going live (separate owner approval; not part of this task)
Complete KYC/activation → live keys → `AMW_LIVE_PAYMENTS_ENABLED=true` only after `docs/PAYMENT_LEGAL_GATES.md` items (GST invoice format, refund policy, T&C/Privacy pages reviewed) are closed. Seller payouts (Route) stay disabled.
