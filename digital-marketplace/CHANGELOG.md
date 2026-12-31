# Changelog
## 0.1.0 — 2026-12-01
Initial implementation: backend (auth/MFA, catalog/category engine, purchase + sandbox payments, ledger, refunds, downloads, seller + admin, factory import, AI helpers), Next.js storefront/seller/admin UI, Alembic migration 0001, backup/restore scripts, Docker/CI files, tests.

## 0.1.1
Redis-backed shared rate limiting (local fallback), configurable login limit, admin categories UI + `GET /api/admin/categories`, seller and category browser E2E tests.

## 0.2.0
Campaigns (0002), GIN full-text search (0003), LLM adapters + reviewable AI jobs, UI i18n en/hi/mr, CSP + abuse-case tests, bulk upload, shop branding, subscription-plan gating, homepage CMS, seller UI additions, perf smoke, CI fixes. PR #1 merged.

## 0.3.0
Password reset, PDF watermark, country pricing (0004), licence verification, admin product/order UI, wishlist/review UI, pinned requirements, configurable register/login limits. PR #2 merged.

## 0.4.0
Global UI languages (es, fr, de, pt, ar RTL, zh, ja), English-only dashboards, extensible i18n registry, affiliate programme (0005).

## 0.5.0
Factory adapter + real ebook set drafts, publication blockers, Razorpay Checkout flow, account/order/category/shop pages, admin support/coupons/system, accessibility fixes, container CI, launch docs.

## 0.6.0 (Phase 8)
Hardening, malware-scan quarantine, email framework, S3 readiness, business configuration + tax engine, UX improvements, performance fixes (eager loading, pool config), staging package, Razorpay verification script, legal review pack, launch gates. Migration 0006.

## 0.7.0 (Phase 9)
Runtime images rebuilt (multi-stage, no pip/npm), patched third-party images, CI security gate + SBOM, ClamAV in staging/production compose with ConcurrentDatabaseReload=no, archive policy and signature freshness in the scanner, nginx auth-limit fix, staging validation + fail-closed scripts, VPS read-only assessment, owner checklist, factory merge-readiness report.

## 0.7.1
Factory content merged (`digital-product-factory/`); guarded staging installer, host-proxy example for staging, VPS assessment attribution of named apps and port-80/443 ownership, staging validation now cleans up its test product and accounts, backend CI runs the real Factory files.

## 0.7.2
Visual review artefacts and scripts (seed, capture, build); no application code changed.

## 0.8.0 (full audit)
Real client IP behind the proxy, uploads off the event loop, reviewed `live_version` for buyers (migration 0007), suspended sellers off sale, refund/settlement/coupon/cart corrections, provider-outage handling, stricter login lockout, account suspension, review moderation, ledger list, copyright form, 404/error pages, return after sign-in, complete search results and sitemap. See docs/OPUS_FULL_AUDIT.md.

## 0.9.0 (UX audit)
Storefront, seller and admin screens reworked for phones and clarity (docs/UX_AUDIT.md): compact header, foldable filters, coupon preview in the cart (`GET /api/cart?coupon=`, rate limited), payment confirmation, library with covers, own dialogs and messages, grouped admin menu with to-do counts, readable settings. New `GET /api/library/owns/{id}`; category product counts; order, complaint and audit lists carry names. No database change.
