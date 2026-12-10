# Status — 2026-12-01 (v0.6.0, Phase 7 launch validation) · main = PRs #1–#5 merged · PR #6 open · working branch ccr-01cd93fc-zwura6
| Area | State |
|---|---|
| Auth, MFA (TOTP), RBAC, CSRF, rate limit (Redis-shared when `AMW_REDIS_URL` set, else per-process) | Done, tested |
| Category engine (25 families, DB-managed attrs/formats, en/hi/mr names) | Done, tested |
| Product authoring, versions, files, validation, PDF sample, bundles, licences, per-currency prices | Done, tested |
| Storefront (home, search/filter/sort, product, cart, checkout, library, help, legal drafts) | Done; browser-tested |
| Payments: provider abstraction, sandbox, signed idempotent webhooks, refunds, invoices (unreviewed), ledger, reconciliation | Done, tested. Razorpay adapter written, NOT verified against live/test API |
| Downloads: entitlements, signed expiring links, limits, scan gate | Done, tested |
| Discount campaigns (platform + seller, migration 0002) | Done, tested |
| Seller: register, KYC submit, shop, products, files, coupons, orders, analytics, settlements (sandbox), reviews | Done; browser-tested (register/KYC/shop/draft product); upload/analytics/orders UI present |
| Admin: overview from ledger, moderation, sellers, commission (owner-approval gate), settlements(sandbox), refunds, categories, complaints, audit, health, AI jobs | Done API; UI tabs: overview, moderation, sellers, commission, categories (new), ledger, audit |
| Factory import API/CLI (idempotent, staged versions, draft only) | Done, tested with synthetic fixture |
| AI: deterministic keyword/category/duplicate/copyright-flag/quality + human-approval jobs | Done. LLM provider (Claude/OpenAI) interface only — NOT wired; no translation/semantic search/support assistant |
| Subscriptions, affiliate, featured-listing fees | Tables only (plans need owner approval); no logic |
| Regional pricing by country,  | Product translations column + category names only; UI is English |
| Celery, shadcn/ui,  password reset/email verify, bulk upload, discount campaigns | NOT done |
| Seller extras: bulk ZIP+CSV upload, shop logo/banner (API), subscription plan approval gate | Done API, tested; no UI |
| Homepage CMS (hero copy en/hi/mr) | Done, browser-tested |
| Password reset (signed single-use code by email; console mailer in dev, SMTP when configured — SMTP path untested) + UI | Done, tested with console mailer |
| Personalised PDF watermark (attribute `watermark: true`; footer with buyer email + order no.) | Done, tested; deterrence only |
| Licence-key verification endpoint (`POST /api/license/verify`; keys revoked on refund) | Done, tested; no per-machine activation limits |
| Admin UI: product create (+file/cover upload), orders + refund, categories, homepage, moderation/publish | Done, browser-tested (create→review→publish→public) |
| SEO: robots.txt, sitemap.xml (published only), canonical + Product JSON-LD (no ratings unless real reviews) | Done, browser-tested. hreflang NOT done (UI language is cookie-based, not URL-based) |
| Affiliate programme (codes, `ref` at checkout, platform-funded commission from an owner-approved `affiliate` rate, ledger-based earnings, refund reversal, no self-referral; migration 0005). Payouts disabled | Done, tested; no UI yet |
| **Real ebook set (EB001–EB010)** imported as drafts via factory adapter (52 real files, hashes verified, covers/samples/page counts); set price ₹499 (list ₹2,000) owner-decided; author Sharayu Gaigole; publication blocked until owner clears blockers | Done on local DB; see docs/FACTORY_INTEGRATION_REPORT.md. Factory outputs live on UNMERGED branch ccr-0b0b0dcc-uue4vt |
| Razorpay Checkout button + signature-verified confirm + `order.paid` mapping; setup guide | Code done, mock-tested only; needs owner test keys (docs/RAZORPAY_SETUP.md) |
| Customer account, order/invoice page, category pages, shop page; admin Support/Coupons/System tabs | Done, browser-tested + axe a11y |
| Container CI (`marketplace-containers`): image builds, compose stack, health, migrations, smoke, S3, Redis, backup/restore | **Green on GitHub Actions** (images built, stack run, S3/Redis/PostgreSQL, migrations, smoke, backup/restore); not run on a VPS |
| **Phase 7:** real-book integrity tests (52 files = factory hashes), per-file download limits, premium storefront (bundle cover collage, hero with real covers, trust strip, deduped sections, tablet project), 21 more translated storefront strings in 10 languages | Done, browser-tested desktop/tablet/mobile + axe |
| **Production package** (`docker-compose.prod.yml`, `.env.production.example`, host nginx HTTPS block, deploy/verify/backup/restore/rollback scripts, docs/PRODUCTION_DEPLOYMENT.md) | Built and exercised in CI (`production-package`); **not deployed** — needs owner approval |
| Docker/CI/nginx/backup scripts | Written; backup/restore executed; CI executed and green on GitHub Actions; Docker images not built (no daemon available); `docker compose config` validates the compose file |
Next: owner decisions in QUESTIONS.md; wire Razorpay test mode; Redis rate limit + Celery; admin category/CMS UI; LLM provider; then production hardening.

## Phase 8 (pre-production) — 2026-12-01
Done and tested locally: security hardening (hardened-env start-up guard, lockout, no-store API, sanitized 422s, pool-exhaustion 503, container hardening; docs/FINAL_SECURITY_AUDIT.md); ClamAV quarantine workflow (clamd INSTREAM client, clean/pending/infected/unscanned, admin review, rescan, purge; tested with a protocol-faithful fake clamd, real clamd only in CI job `clamav`); email framework (SMTP/console, verification, reset, order/payment/refund/delivery/seller/product/admin alerts, EmailLog; tested against Mailpit/fake); S3 storage path (presigned downloads, outage recovery; moto); business configuration engine + tax engine (admin UI "Business"; locked features); price-range filter, rating sort, resend receipt etc. from competitor review; load test at 10/25/50/100 users with N+1 and pool fixes (docs/PERFORMANCE_REPORT.md); factory governance blockers split (copyright / licence); legal review pack (drafts, pending professional review); Razorpay test-mode verification script (mock-tested only); private staging package (docs/STAGING_DEPLOYMENT.md; not deployed).
Tests: backend 116 passed / 11 skipped (skips = tests needing real clamd/S3/SMTP/factory folder in this environment), frontend unit 8 passed, Playwright 48 passed (desktop, tablet, mobile). CI results: see TEST_REPORT.md after the PR run.
NOT declared: production readiness. See docs/FINAL_LAUNCH_GATES.md.

## Phase 9 (security closure and staging readiness) — 2026-12-01
Done: container vulnerabilities closed with verification (0 fixable HIGH/CRITICAL in six images, enforced gate + SBOMs, remaining Debian items classified); multi-stage api/web images without pip/npm; patched nginx/postgres(Alpine)/redis/clamav images; ClamAV service in staging and production compose (fail closed); scanner hardening (archive policy against decompression bombs found by real-clamd testing, total scan deadline, signature freshness); all 11 skipped tests executed (142 passed, 0 skipped locally); factory branch merge-readiness report (not merged; draft PR for owner review); one-command staging validation passing on real containers; read-only VPS assessment script (not run); single owner checklist.
Not done / blocked on owner: VPS access and staging deployment approval, DNS/hostname, reviewer password, everything in docs/OWNER_CONFIGURATION_CHECKLIST.md B–C. **Production readiness is NOT declared.** Next milestone: owner review of the private staging website. No further phase is started automatically.

## Private staging preparation (2026-12-01, after Phase 9)
Done: Phase 9 verified (main `e48ffad`, 7/7 checks green). **Factory PR #9 squash-merged (`3b22c14`)** after scope/secret/conflict/publication checks and factory validations (113/113 workbook, 42/42 prompt static); marketplace integration tests on the real files on main: 142 passed, 0 skipped; real import → 11 drafts, 0 published, author Sharayu Gaigole, set ₹499 / ₹2,000 locked. Credential exposure review: **0 hits** in history, tree, 100 CI runs' logs, artifacts (only the assistant's own transcript holds the value) — rotation steps in docs/CREDENTIAL_SECURITY.md (owner action). VPS assessment script extended (named-app attribution, 80/443 ownership) — **not run: no VPS access from here**; one command for the owner in docs/VPS_ASSESSMENT.md. Guarded installer `scripts/staging_install.sh` + exact configuration in docs/PRIVATE_STAGING_CONFIGURATION.md; installer and validation tested end to end on real containers locally. Found and fixed: validation left a published test product and two usable super_admin test accounts — now archived/deactivated (verified: 0 published, 0 active users afterwards).
Not done: VPS facts, deployment (awaiting owner approval of the configuration), DNS/hostname. Production readiness NOT declared. Next milestone: owner review of the private staging site.

## Complete visual review (2026-12-01)
22 unique pages (18 templates; 14 admin tabs) captured with real Playwright screenshots at 3 sizes — 222 PNGs — from the latest main with real EB001–EB010 data and sandbox accounts (local throw-away DB; nothing published/deployed). Deliverables in `screenshots/complete-visual-review/` (PDF, ZIP, XLSX, HTML gallery) — see docs/VISUAL_REVIEW.md. Findings: 3 defects (library overflow on tablet/mobile, favicon 404, /admin shown to non-staff), 8 incomplete items, 5 placeholder items — not fixed.

## Visual-review defects fixed (2026-12-02)
B1 library overflow, B2 favicon, B3 /admin shell for non-staff — fixed in the frontend and verified in a browser at 390/820/1920 px. The 222 review screenshots predate the fix.

## AI-prepared reviews and legal texts (2026-12-02)
Owner decision: AI work replaces external specialists. Done: EB006 and EB010 AI reviews (docs/ai-review/, both "ready after listed fixes", fixes F1-F14 / F1-F13 NOT yet applied to the books, books not rebuilt); 7 full legal pages (terms, privacy, refunds, licences, copyright, seller agreement, support and AI-content) with `[[FIELD]]` fill-ins; 70 translation corrections. Not done: applying book fixes and rebuilding PDF/EPUB/DOCX/zip; filling legal fields (owner data); Razorpay live account/KYC (owner only); publication blockers still uncleared; none of this is professional certification. Books must not be marketed as lawyer- or accountant-reviewed.

## Book fixes applied (2026-12-02)
EB006 (F1-F14) and EB010 (F1-F12; F13 no change needed) AI-review fixes applied and release files rebuilt (RELEASE_MANIFEST hashes 10/10 each, workbook tests 113/113, importer tests 10 passed). Both books remain unpublished drafts. NOT done: EPUBCheck could not be run (run on both EPUBs before sale); both PDFs are 49 A5 pages vs the owner's 100-page minimum (no padding); store-listing disclaimer line (EB006 F9) lives outside the repo; no lawyer/accountant review exists — the books say so and must not be marketed as professionally reviewed. Factory STATUS/QUESTIONS still say "specialist review blocked" (unchanged on purpose: an AI review is not that review).

## Books expanded to the 100-page minimum (2026-12-03)
EB006: 49 -> 160 A5 pages (137 substantive chapter pages; 7 new chapters, 2 new appendices, extended chapters; fictional running case). EB010: 49 -> 144 pages (136 substantive; 14 new chapters in Parts V-VI). Method and counts: docs/ai-review/EB006_EXPANSION_REPORT.md, EB010_EXPANSION_REPORT.md. Verified: manifest hashes 10/10 each, workbook tests 113/113, importer tests 10 passed, no forbidden leftovers. Still: no EPUBCheck, no live prompt tests, no professional review (AI-assisted; books say so), Hindi/Marathi samples in Roman script only (draft), books remain unpublished drafts. The owner's Opus-review instruction could not be honoured (model not verified available); recorded, not claimed.

## All ten books at or above the 100-page minimum (2026-12-08)
EB001 116 (unchanged except the imprint placeholder removed), EB002 134, EB003 156, EB004 139, EB005 165, EB006 160, EB007 154, EB008 134, EB009 134, EB010 145 A5 pages (substantive pages: 116–146 for the nine expanded books; counts and method in docs/ai-review/EBxxx_EXPANSION_REPORT.md). Verified together: manifest hashes OK for all ten, workbook tests 113/113, static prompt checks pass for every book, importer tests 13 passed, no internal text or compliance claims left in reader-facing manuscripts. Existing claims in EB002/003/004/005/007/008/009 were audited and softened/removed where unverifiable. Still open: EPUBCheck (cannot run in the sandbox), live prompt tests, professional review (none — AI-assisted, the books say so), visual check of every page, Hindi/Marathi sample phrases (Roman script drafts), publication blockers/authorisation, V1 files under ebooks/EBxxx/final/ are stale and must never be sold.

## Operating company (2026-12-10)
Northbound Technologies Private Limited (CIN U62013ME2026PTC477968, incorporated 8 Dec 2026) will operate the Marketplace. Name and CIN entered in the legal pages; address, GSTIN, grievance officer, support contacts and book imprint still open (docs/COMPANY_DETAILS.md).
