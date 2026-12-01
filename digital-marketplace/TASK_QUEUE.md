# Task queue (priority order) — updated 2026-12-01
Legend: [x] done · [~] partial · [ ] pending · [B] blocked (see QUESTIONS.md)
## Done
[x] Backend core, schema+migration 0001, payments sandbox, ledger, downloads, seller/admin, factory import, AI helpers, Redis rate limit, storefront/seller/admin UI, E2E, backup/restore, docs
## Pending
1. [ ] Open PR; get GitHub Actions CI green (never executed yet); merge when green
2. [ ] Docker: build images + compose smoke test (if daemon available)
3. [ ] Discount campaigns (time-boxed % off per product/shop) + migration 0002
4. [ ] Homepage CMS (admin-set hero/featured collections) + featured toggle UI
5. [ ] UI i18n hi/mr (separate from product content translations), localized number/date
6. [ ] LLM provider interface (Anthropic) with cost tracking, daily limits, retries, mock-tested; listing generation/translation as reviewable AI jobs
7. [ ] Bulk product upload (CSV + zip) for sellers
8. [ ] Subscriptions: plan approval gating + sandbox subscribe flow
9. [ ] Seller shop logo/banner upload; review management UI; download analytics per product
10. [ ] Security pass: dependency audit (pip-audit/npm audit), security headers/CSP, performance smoke test
11. [B] Razorpay test-mode verification (needs test keys) · [B] ClamAV/S3 (paid/infra) · [B] legal/tax gates · [B] real factory ebooks · [B] password reset/email (needs email service)
