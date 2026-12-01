# Email setup (provider-independent)
Backends: **console** (development/test: messages are kept in memory only — nothing is sent) and **SMTP** (any provider that offers SMTP: SES, SendGrid, Postmark, Mailgun, a mail server). Delivery runs in a background thread pool, never blocks or fails the order/payment transaction, and every attempt is logged in `email_logs` (type, masked recipient, `sent|failed|not_configured`). In hardened environments (production/staging) without SMTP, mails are logged as `not_configured` — never silently dropped as "sent".
## Messages implemented (all transactional)
| Event | Message kind | Recipient | Tested |
|---|---|---|---|
| Registration | `verify_email` (3-day signed link, bound to the address) | customer | ✔ |
| Password reset | `password_reset` (1-hour single-use code) | customer | ✔ |
| Payment received | `order_confirmation` (items, total, receipt link; states the record is not a tax invoice until reviewed) | customer | ✔ |
| Files available | `product_delivery` (library link) | customer | ✔ |
| Payment failed | `payment_failed` | customer | ✔ |
| Refund | `refund` (full/partial amount) | customer | ✔ |
| Seller applies / is decided | `seller_registration`, `seller_decision` | seller (+ admin alert) | ✔ |
| Product approved / rejected / published | `product_decision` | seller | ✔ |
| Copyright complaint, dispute ticket, payment amount mismatch | `admin_alert` | `AMW_ADMIN_ALERT_EMAIL` | ✔ |
"Order confirmation" and "payment confirmation" are one message because an order is only confirmed by a verified payment.
## Local testing without real mail
1. Unit/integration tests use the in-memory backend (`tests/test_email.py`).
2. SMTP path: Mailpit (`axllent/mailpit`) is a local SMTP sink with a web inbox. `docker compose -f deploy/docker-compose.yml --profile dev up -d mailpit` → set `AMW_SMTP_HOST=localhost AMW_SMTP_PORT=1025 AMW_SMTP_STARTTLS=false` → open http://localhost:8025. CI runs the same test against Mailpit (`test_smtp_delivery_to_mailpit`). No external service is contacted and no real customer is emailed.
## Production configuration (owner action: choose a provider; paid plans need approval)
```
AMW_SMTP_HOST=smtp.<provider>      AMW_SMTP_PORT=587   AMW_SMTP_STARTTLS=true   # or 465 with AMW_SMTP_SSL=true
AMW_SMTP_USER=<smtp user>          AMW_SMTP_PASSWORD=<secret, only in .env.production>
AMW_MAIL_FROM="AMW Digital <no-reply@your-domain>"   AMW_PUBLIC_URL=https://shop.your-domain
AMW_ADMIN_ALERT_EMAIL=<owner/ops mailbox>
```
DNS for deliverability (your domain, provider-specific values): SPF, DKIM, DMARC records; use a dedicated sending subdomain if the provider advises. Verify with a test message to your own mailbox. Bounce/complaint handling is the provider's webhook/dashboard (not implemented here). Email sending limits and prices are provider-specific and were not researched (no paid service is recommended).
