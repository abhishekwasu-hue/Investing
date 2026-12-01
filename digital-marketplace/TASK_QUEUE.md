# Task queue (priority order) — updated 2026-12-01
Legend: [x] done · [~] partial · [ ] pending · [B] blocked (see QUESTIONS.md)
## Done
[x] Backend core, schema+migration 0001, payments sandbox, ledger, downloads, seller/admin, factory import, AI helpers, Redis rate limit, storefront/seller/admin UI, E2E, backup/restore, docs
## Pending
1. [~] PR #1 open; CI green on 0cf5470 — merge after final checks
2. [B] Docker build/compose smoke test — no Docker daemon in this environment
3. [x] Discount campaigns + migration 0002
4. [ ] Homepage CMS (admin-set hero/featured collections) + featured toggle UI
5. [x] UI i18n hi/mr storefront (needs native review)
6. [x] LLM adapters + reviewable jobs (mock-tested; live provider [B] needs key)
7. [ ] Bulk product upload (CSV + zip) for sellers
8. [ ] Subscriptions: plan approval gating + sandbox subscribe flow
9. [ ] Seller shop logo/banner upload; review management UI; download analytics per product
10. [ ] Security pass: dependency audit (pip-audit/npm audit), security headers/CSP, performance smoke test
11. [B] Razorpay test-mode verification (needs test keys) · [B] ClamAV/S3 (paid/infra) · [B] legal/tax gates · [B] real factory ebooks · [B] password reset/email (needs email service)
