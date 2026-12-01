# Razorpay verification (researched 2026-12-01)

Legend: V = page fetched, S = search snippet only, U = could not access (404 / not retrievable).
Caveat: many fetched pages resolved to the US-region doc variant (USD examples). Region-neutral facts are marked as such; INR-specific statements are UNVERIFIED unless noted.

| # | Fact | URL | Status | Finding |
|---|------|-----|--------|---------|
| 1 | Orders endpoint | https://razorpay.com/docs/api/orders/ | V | `POST /v1/orders` |
| 1 | Auth | https://razorpay.com/docs/api/orders/create/ | V | HTTP Basic, key_id:key_secret |
| 1 | Amount unit | same | V (US variant) | Integer in smallest currency subunit (USD cents shown). INR = paise is the same rule but INR page not fetched -> INR example UNVERIFIED |
| 1 | Required fields | same | V | `amount`, `currency` |
| 1 | Receipt | same | V | Optional, max 40 chars, must be unique per order, ASCII recommended |
| 2 | Script URL | https://razorpay.com/docs/us/payments/payment-gateway/web-integration/standard/integration-steps | V | `https://checkout.razorpay.com/v1/checkout.js` |
| 2 | Required options | same | V | `key`, `amount` (subunits), `currency`, `name`, `order_id`; `handler` OR `callback_url` not mandatory (handler recommended; callback_url bypasses handler) |
| 2 | Success payload | same | V | `razorpay_payment_id`, `razorpay_order_id`, `razorpay_signature` |
| 2 | Signature formula | same | V | `hmac_sha256(order_id + "|" + razorpay_payment_id, key_secret)` hex, compare to `razorpay_signature`; use order_id from your own server/DB, not the one returned by Checkout |
| 3 | Webhook signature header | https://razorpay.com/docs/webhooks/validate-test/ | V | `X-Razorpay-Signature` |
| 3 | Algorithm / secret | same | V | HMAC SHA256 over RAW request body, keyed with the webhook secret (the one set on the webhook, not API key secret) |
| 3 | Event-id header | https://razorpay.com/docs/webhooks/best-practices/ | V | `x-razorpay-event-id`, unique per event, use for dedupe; at-least-once delivery |
| 3 | Retry | same | V | Non-2xx = failure; exponential backoff for 24h from event creation; then webhook disabled (re-enable in Dashboard); respond within 5 s; ordering not guaranteed |
| 3 | Event names | https://razorpay.com/docs/webhooks/ | V (partial) | `order.paid`, `payment.failed`, `payment.authorized` confirmed; `payment.captured` seen only in validate-test page text (mentioned in out-of-order example) - payload page 404 |
| 4 | Capture default | https://razorpay.com/docs/us/payments/payments/capture-settings | S | Auto-capture for all payments is default; Dashboard capture settings apply to Orders-API payments; per-order override via `payment.capture` (automatic/manual) in order create; uncaptured authorized payments auto-refunded (window differs across pages: 3 days vs 5 days -> UNVERIFIED) |
| 4 | Order without order_id | https://razorpay.com/docs/payments/payment-gateway/web-integration/standard/troubleshooting-faqs/ | V | Payments without order_id cannot be captured, auto-refunded |
| 5 | Refund endpoint | https://razorpay.com/docs/api/refunds/ | V | `POST /v1/payments/:id/refund`; also GET /v1/refunds/:id, GET /v1/payments/:id/refunds, PATCH /v1/refunds/:id (notes) |
| 5 | Partial refunds | same | V | Supported; payment must be `captured` |
| 5 | Amount unit | same | V: not stated on page | UNVERIFIED (expected paise) |
| 5 | Speed | same | V | normal and instant (own endpoints/idempotent variants); "optimum" not on this page |
| 6 | Test keys | https://razorpay.com/docs/payments/dashboard/account-settings/api-keys/ | V | Dashboard in Test mode -> Account & Settings -> API Keys -> Generate Key (Owner/Admin); no website needed for test; secret shown once. `rzp_test_` prefix: not stated -> UNVERIFIED |
| 6 | Test cards | https://razorpay.com/docs/payments/payments/test-card-details/ | V (US variant) | Any CVV, future expiry; mock bank page has Success / Failure buttons. Actual India card numbers NOT retrieved |
| 6 | Test UPI | test-upi-details | U (404) | UNVERIFIED |
| 6 | Webhook config in test | https://razorpay.com/docs/webhooks/validate-test/ | V | Switch Dashboard to Test mode, set URL/secret; test events fire for test transactions, same payload as live; OTP `754081` in test mode for webhook edits |
| 6 | Localhost | same | V | Public URL needed -> tunnel required (docs suggest zrok; ngrok.io and loca.lt are blacklisted); webhook URLs only ports 80/443 (https://razorpay.com/docs/webhooks/ V) |
| 7 | CSP | troubleshooting-faqs URL above | V | Lists `checkout.razorpay.com` and `api.razorpay.com` for script/frame/connect; no further detail (extra domains e.g. for UPI/3DS frames UNVERIFIED) |
| 8 | Intl payments (IN merchants) | search: razorpay.com/docs/payments/international-payments/ | S | Dashboard -> Account & Settings -> International payments (Activate/Request); needs active account, KYC done, T&C/Privacy/Refund/Shipping pages on site; approval by banking partners; no fixed SLA in official text |
| 8 | KYC docs | https://razorpay.com/docs/us/payments/business-types-kyc-documents | S (US only) | India document list NOT retrieved |
| 8 | Digital goods / e-books | search only | S | No official statement found that licensed e-books are restricted; prohibited lists mention unauthorized copies of copyrighted media. Confirm with Razorpay support |

## Unverified
- INR paise example and the India-region Orders page (only US variant fetched).
- `rzp_test_` / `rzp_live_` key prefix (not on key-generation page).
- Test UPI IDs (success/failure) and India test card numbers.
- `payment.captured` payload/event page (payments webhook page 404).
- Refund amount unit; "optimum" speed option.
- Authorized-payment auto-refund window (3 vs 5 days).
- India KYC/activation document list and restricted-category status for digital goods/e-books.
- Exact backoff schedule; extra CSP domains.
