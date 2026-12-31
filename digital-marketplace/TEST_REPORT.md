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

## Phase 8 CI results (PR #7)
First CI run on the PR failed in four places that local tests could not see (all fixed, all root causes): (1) container job still asserted migration 0005; (2) production/staging jobs set insecure cookies, which the new hardening guard correctly refused; (3) staging `htpasswd` was mode 600 so the nginx worker could not read it (every request 500); (4) clamd refused to start with `LogFile /dev/stdout`; (5) the private-storage Docker volume was root-owned so the non-root API could not save uploads (503 in a production-mode container); (6) web container could not write the Next.js data cache; (7) real-clamd EICAR assertion assumed substring matching. After fixes: backend, frontend, containers, production-package, staging-package (sandbox purchase→download→refund smoke inside the staging stack, basic auth 401, noindex, encrypted backup/restore) and clamav (real daemon) all green. Resource figures: docs/FINAL_SECURITY_AUDIT.md (ClamAV) and the staging job (api ≈104 MiB, web ≈75 MiB, nginx ≈5 MiB at idle). Final green run recorded in the PR.

## Phase 9 results (2026-12-01)
**Backend, every service attached (local): 142 passed, 0 skipped** (PostgreSQL 16 *Alpine* — the image now used in all stacks — plus moto S3 server, real ClamAV 1.5.5 container, Mailpit container, factory branch files). Frontend unit 8 passed (unchanged code). The default `backend` CI job runs without the optional services, so it reports skips; the services run in other CI jobs (below).
### The 11 skipped tests, classified (none removed, none edited to pass)
| Tests | Class | Why skipped by default | Now |
|---|---|---|---|
| `test_clamd_real.py` ×3 (now 5 tests incl. archive attacks and freshness) | external service (free) | needs a ClamAV daemon (~1 GiB RAM) | **run**: local container + CI job `clamav` |
| `test_email.py::test_smtp_delivery_to_mailpit` | external service (free) | needs an SMTP sink | **run**: local Mailpit; CI job `containers` |
| `test_s3_integration.py` ×3, `test_s3_storage.py` ×1 | external service (free) | needs an S3-compatible endpoint | **run**: moto server locally; CI job `containers` |
| `test_real_books.py` ×3 | missing fixture | the real EB001–EB010 files live on the unmerged factory branch | **run** against the branch head extracted to a temp dir (52 files, hashes equal); in CI only after the factory merge decision (then set `FACTORY_EBOOKS_DIR=digital-product-factory/ebooks`) |
No test was credential-dependent, none exposed an implementation defect, none is "legitimately optional" beyond needing its service. Paid services and production credentials were not used.
### New tests this phase
`test_scan_hardening.py` (10: clean archives, ratio bomb, declared limits/entries/nesting, forged headers and CRC, total deadline, stale signatures fail closed, signature date parsing, 8 concurrent uploads, bulk-upload limits, encrypted ZIP), `test_vps_script.py` (3: script has no mutating commands, never prints secrets/env, port detection correct), extended `test_clamd_real.py`.
### Real-container validation (not unit tests)
`scripts/staging_validate.sh` on the staging stack built from the final images: all checks PASS (password wall, noindex, `/api/auth/me` never throttled, login flood → 429, deploy checklist, ClamAV rejects ZIP-wrapped EICAR, admin MFA required, Secure+HttpOnly cookies, sandbox purchase → hash-verified download → refund → ledger balanced, scanner stopped → fail closed, memory limits on all six containers, loopback-only publishing). 6 storefront pages render in Chromium against the containerised web image; browser console shows only the expected logged-out 401s and a missing `favicon.ico` (cosmetic).
### Image security (Trivy 0.58.1 + SBOM, fresh `--no-cache --pull` builds)
Zero fixable HIGH/CRITICAL in api, web, nginx, postgres, redis, clamav; the CI job `image-security` enforces it and passed on GitHub Actions. Details and the classified no-fix items: docs/CONTAINER_VULNERABILITY_REPORT.md.
### Bugs found only by running real containers (fixed)
htpasswd unreadable by nginx; private-file volume read-only for the non-root API; Next.js cache directory not writable; clamd `LogFile /dev/stdout`; no scanner service in staging/production compose; nginx throttling `/api/auth/me`; ZIP bombs scored "clean" by real clamd.

### CI evidence for the final commit (GitHub Actions, all green)
backend, frontend, containers, image-security, clamav, production-package, staging-package. `image-security`: fresh `--no-cache --pull` builds, zero fixable HIGH/CRITICAL in api, web, nginx, postgres, redis, clamav; api image 426 MB, web image 869 MB. `clamav` job: real clamd 1.5.5 — 150 MB scan 5.8 s (≈26 MB/s), 300 MB zero-bomb: raw clamd says *clean* after 25 s, application policy rejects it in 0.00 s. `staging-package`: `staging_validate.sh` passed (all PASS lines), ClamAV memory peak since container start 1,666,244,608 B (limit 3 GiB), idle container memory api 105 MiB, web 49 MiB, db 37 MiB, redis 4 MiB, nginx 5 MiB.
Two CI-only failures on the way (fixed, not masked): ClamAV limit of 1.5 GiB too small for the signature update test; the vendor healthcheck uses `localhost` which resolved to IPv6 on the runner.

## Private staging preparation results (2026-12-01)
- Factory PR #9 head verification: scope 0 files outside `digital-product-factory/`; 0 secret-pattern matches in tree and all 56 commits; no conflicts; `business_workbook_tests.py` 113/113; `static_prompt_check.py` 42/42.
- After merge (`3b22c14`), with `FACTORY_EBOOKS_DIR=digital-product-factory/ebooks`: `test_real_books.py` + `test_factory_adapter.py` + `test_gates.py` **13 passed**; full backend suite with all services **142 passed, 0 skipped**; real CLI import into a clean DB: 11 products all draft, 0 published, author Sharayu Gaigole, 52 files, set INR 49,900 / 200,000 paise price-locked.
- `scripts/staging_install.sh` (dry run, real run on a clean config) and `staging_validate.sh`: pass on real containers locally, twice from scratch; after validation: 0 published products, 0 active test users. Block 3 (draft import into the hardened api image): 11 drafts, 0 published.
- Credential scan: git history (all refs), working tree, /tmp artifacts, 100 recent CI runs (889 log files), 6 CI artifacts (108 files): 0 hits. CI now runs the backend tests with the real Factory files and on factory path changes.
- Not tested: anything on the VPS (no access), HTTPS/DNS, real host proxy.

## Visual review capture (2026-12-01)
222 screenshots (74 screens × desktop/tablet/mobile) from the running app; all 18 route templates + robots/sitemap covered; expected HTTP statuses; 0 uncaught JS errors; horizontal overflow measured from image widths: `/library` on tablet and mobile (finding B1). No automated test changes. Details: docs/VISUAL_REVIEW.md.

## Full audit (2026-12-31)
Backend 177 passed / 10 skipped (need real ClamAV, S3, SMTP); vitest 9; browser flows at three screen sizes all pass (details and the first-run failures: docs/OPUS_FULL_AUDIT.md section 5); npm audit 0; pip-audit 1 (Pillow, no fixed release, affected function unused).
