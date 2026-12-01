# Test report — 2026-12-01 (all numbers from executed runs)
Environment: PostgreSQL 16.15 (local), Python 3.13, Node 22, Chromium 1243 (Playwright 1.65.1), uvicorn + `next start` on localhost.
| Suite | Passed | Failed | Skipped | Blocked |
|---|---|---|---|---|
| Backend pytest (`backend/tests`, 6 files incl. security abuse cases, LLM mock, bulk upload) | 67 | 0 | 0 | 0 |
| Vitest (api + i18n registry) | 8 | 0 | 0 | 0 |
| Playwright desktop 1280×800 (customer purchase, admin MFA, seller onboarding, category UI, Marathi i18n, homepage CMS, admin product create→publish, wishlist+review gate, SEO, English-only dashboards, global languages/RTL) | 11 | 0 | 0 | 0 |
| Playwright mobile (Pixel 7, same 11 flows) | 11 | 0 | 0 | 0 |
| Alembic upgrade→downgrade→upgrade→check | pass | | | |
Earlier failed runs (fixed): e2e DB prepared without storage root (download 404); login rate limit (10/min) throttled the E2E suite — now configurable via `AMW_LOGIN_RATE_LIMIT_PER_MINUTE`; locator hit a hidden <option>; e2e used the reserved `.test` email domain (validator rejected it); search input role; admin tab rendered stale data from the previous tab.
## §19 coverage map
Registration/auth, MFA, CSRF, rate limit: test_core. Admin product creation, moderation, publication-approval enforcement: test_core/test_marketplace. Seller submission + isolation: test_marketplace. Search/filter/sort: test_core. Cart/checkout/coupons/currency: test_core. Successful & failed sandbox payment, duplicate/replayed/tampered webhooks: test_core. Unauthorised/IDOR/expired/limit downloads, authorised download: test_core. Refund (full/partial, ledger reversal, revocation): test_core/test_marketplace. Commission & settlement ledger: test_marketplace. Factory import, duplicates, versions, rejection, price/author preservation, path traversal: test_factory. Mobile layout (no horizontal overflow on home/search/product/checkout/library/admin): Playwright mobile. Backup & restore (with corruption detection): test_backup_restore.
## NOT tested / blocked
Docker image builds & compose (Docker daemon not used); S3/MinIO storage; ClamAV; Razorpay live/test-mode API (no credentials; adapter unverified against live API); Celery/Redis (not wired); performance/load and penetration tests; real factory ebook (none exist yet — a labelled synthetic fixture was used); legal/tax correctness.
Screenshots: `screenshots/{desktop,mobile}-*.png`.

Note: the full-page seller screenshot shows the sticky header mid-page — a screenshot-stitching artefact, not a layout bug.

Dependency audits (2026-12-01): `pip-audit -r requirements.txt` → no known vulnerabilities; `npm audit` → 0 vulnerabilities. GitHub Actions `marketplace-ci` green on 0cf5470, d5b1e69, 27b1cb5, 4f8d539 and 8351d73 (PR #1 → main 0ca017a; PR #2 → main 1429b3b). CI also caught an unpinned-dependency break (pypdf 7), fixed and pinned (backend incl. alembic check + pytest on PG16; frontend tsc/vitest/build). Failed earlier runs were a real pg_dump/server version mismatch, fixed.

## Performance smoke (in-process, local PostgreSQL 16, 5,000 synthetic published products — `scripts/perf_smoke.py`)
Before GIN index / SQL sort: search p50 290 ms, price-sort p50 238 ms. After migration 0003 + SQL ordering: list p50 67 ms, search p50 68 ms (p95 83), category 56, price filter 80, price-sort 77, detail 32, home 49, categories 32. Single client, no network, no concurrency — NOT a load test; production capacity is unmeasured.

Migration chain 0001→0005 verified on PostgreSQL 16 (upgrade, downgrade to base, upgrade, `alembic check` clean). `docker compose config` validates deploy/docker-compose.yml (syntax only; images not built).
