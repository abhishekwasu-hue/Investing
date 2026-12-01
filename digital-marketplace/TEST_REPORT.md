# Test report — 2026-12-01 (launch-readiness pass; every number is from an executed run)
Environment: PostgreSQL 16.15, Redis, Python 3.13, Node 22, Chromium 1243 (Playwright 1.65.1, axe-core 4.11), plus GitHub Actions (ubuntu runners, Docker). Nothing here is a live Razorpay or production test.
| Suite | Passed | Failed | Skipped | Blocked |
|---|---|---|---|---|
| Backend pytest (`backend/tests`, 12 files; real PostgreSQL; with the real factory folder available) | 83 | 0 | 1 (`test_s3_storage` — needs an S3 endpoint locally) | 0 |
| Same suite without the factory folder | 80 | 0 | 4 (3 real-book tests + S3) | 0 |
| Same S3 test inside the CI container stack (moto S3, PostgreSQL, Redis) | 1 | 0 | 0 | 0 |
| Vitest (api + i18n registry) | 8 | 0 | 0 | 0 |
| Playwright desktop + tablet (820×1180) + mobile (14 flows × 3 projects, incl. real-ebook audit and axe a11y) | 42 | 0 | 0 | 0 |
| Alembic 0001→0005 up/down/up + `alembic check` | pass | | | |
| `marketplace-ci` on GitHub Actions (backend+alembic check+pytest on PG16; frontend tsc/vitest/build) | success on every PR head incl. final | | | |
| `marketplace-containers` (see below) | success on final head | | | |
## Phase 7 additions (all executed)
- Real EB001–EB010 integrity test: 52 files downloaded, SHA-256 equal to the factory release manifests; idempotent checkout; replayed payment; unauthorised/garbage/post-refund links rejected; refund balanced (`test_real_books.py`, see FACTORY_INTEGRATION_REPORT.md).
- `marketplace-containers` job `production-package` runs the PRODUCTION compose + `prod_deploy.sh`, `verify_deploy.sh` (8 checks), loopback-only publishing check, `prod_backup.sh` → `prod_restore.sh` into a scratch DB (users and categories verified; live-DB overwrite refused), second deploy and `prod_rollback.sh`. Measured idle memory in CI: web 75 MiB, api 79, db 33, redis 4, nginx 5 (≈0.2 GB).
- Defects found and fixed: per-purchase download limit (now per file); `verify_deploy.sh` judged the stack before containers were ready after rollback (now waits).
## Container workflow (GitHub Actions, final head) — what actually ran
Docker images for backend and frontend built; compose stack (PostgreSQL 16, Redis, S3-compatible store, api, web, nginx) started; `/healthz` healthy through nginx; frontend served with CSP; migrations at 0005 and 25 categories seeded; register/login smoke; backend tests `test_s3_storage` + `test_core` run inside the api container against real PostgreSQL/S3/Redis; `pg_dump` → `pg_restore` into a second database with data verified. Image pulls that failed on the way and were replaced: `minio/minio` (Docker Hub), `quay.io/minio/minio` (401), `adobe/s3mock` (HTTP 500 on PutObject) → `motoserver/moto`. Not covered by this workflow: ClamAV, real object storage, HTTPS/certbot, the 10-book real files.
## Launch audit (real EB001–EB010 files, local throw-away DB; set published locally only to exercise the buyer flow)
Verified in desktop and mobile browsers: home; category page; search + no-result state; product page (₹499 / ₹2,000 / 75% off, author, 10 covers, 10 sample links, no USD, no internal blockers); login redirect; registration; cart; checkout; **failed sandbox payment → no library access**; successful payment; library (set + 10 books, 52 files); **download of EB002 premium PDF whose SHA-256 equals the factory release-manifest hash**; account page; order/invoice page ("not a tax invoice" notice); admin overview, products, orders, ledger ("balanced"), support, coupons, system; seller dashboard; help ticket from a guest reaching the admin queue. axe-core WCAG A/AA: 0 critical/serious violations on home, category, search, product, cart, library, account, order, help, admin overview/products/orders/support/coupons/system, seller. No horizontal overflow on any checked page. Screenshots: `screenshots/audit/{desktop,mobile}-*.png` (18 pages each) plus earlier `screenshots/*.png`.
## Edge cases covered by automated tests
Failed payment; duplicate/replayed/tampered webhook (amount mismatch); unauthorised/forged/expired download links, limit reached; refund full/partial with ledger reversal; duplicate factory import; version staging and promotion; tampered release file; customer and seller data isolation (IDOR); Razorpay signature/confirm/`order.paid` (mocked API); watermark; password reset; gates default off; country price; affiliate (disabled by default); backup + corrupted-backup detection; performance smoke (5,000 products: list 67 ms, search 68 ms p50, in-process, not a load test).
## NOT tested / blocked (exact)
Live or test-mode calls to Razorpay (no keys); India test card/UPI numbers; ClamAV antivirus; HTTPS/certbot; deployment on the VPS (not touched); load/penetration testing; the real factory files in CI (they are not on main); human editorial quality of the books; legal/tax correctness of invoices and pages; native-speaker correctness of non-English UI text.
## Earlier failures that were found and fixed (kept for honesty)
pg_dump major mismatch; unpinned pypdf 7; E2E rate-limit throttling (now configurable); alembic check vs FTS index; MinIO image withdrawal; s3mock 500; env-dependent rate-limit test; a11y contrast; leaked internal attribute on public page.

## Phase 8 local results (2026-12-01)
Backend `pytest`: 116 passed, 11 skipped (need real clamd / S3 / SMTP / factory folder). Frontend vitest: 8 passed. Playwright (desktop, tablet, mobile): 48 passed. Alembic upgrade/downgrade/upgrade and `alembic check` clean through 0006. Load-test numbers: docs/PERFORMANCE_REPORT.md. CI results are added below after the PR run.
