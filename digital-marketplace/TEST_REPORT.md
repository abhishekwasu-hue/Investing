# Test report — 2026-12-01 (all numbers from executed runs)
Environment: PostgreSQL 16.15 (local), Python 3.13, Node 22, Chromium 1243 (Playwright 1.65.1), uvicorn + `next start` on localhost.
| Suite | Passed | Failed | Skipped | Blocked |
|---|---|---|---|---|
| Backend pytest (`backend/tests`, incl. Redis-backed rate limit) | 42 | 0 | 0 | 0 |
| Vitest (`frontend/lib/api.test.ts`) | 3 | 0 | 0 | 0 |
| Playwright desktop 1280×800 (customer purchase, admin MFA, seller onboarding, category UI) | 4 | 0 | 0 | 0 |
| Playwright mobile (Pixel 7, same 4 flows) | 4 | 0 | 0 | 0 |
| Alembic upgrade→downgrade→upgrade→check | pass | | | |
Earlier failed runs (fixed): e2e DB prepared without storage root (download 404); login rate limit (10/min) throttled the E2E suite — now configurable via `AMW_LOGIN_RATE_LIMIT_PER_MINUTE`; locator hit a hidden <option>; e2e used the reserved `.test` email domain (validator rejected it); search input role; admin tab rendered stale data from the previous tab.
## §19 coverage map
Registration/auth, MFA, CSRF, rate limit: test_core. Admin product creation, moderation, publication-approval enforcement: test_core/test_marketplace. Seller submission + isolation: test_marketplace. Search/filter/sort: test_core. Cart/checkout/coupons/currency: test_core. Successful & failed sandbox payment, duplicate/replayed/tampered webhooks: test_core. Unauthorised/IDOR/expired/limit downloads, authorised download: test_core. Refund (full/partial, ledger reversal, revocation): test_core/test_marketplace. Commission & settlement ledger: test_marketplace. Factory import, duplicates, versions, rejection, price/author preservation, path traversal: test_factory. Mobile layout (no horizontal overflow on home/search/product/checkout/library/admin): Playwright mobile. Backup & restore (with corruption detection): test_backup_restore.
## NOT tested / blocked
Docker image builds & compose (Docker daemon not used); S3/MinIO storage; ClamAV; Razorpay live/test-mode API (no credentials; adapter unverified against live API); Celery/Redis (not wired); performance/load and penetration tests; real factory ebook (none exist yet — a labelled synthetic fixture was used); legal/tax correctness.
Screenshots: `screenshots/{desktop,mobile}-*.png`.

Note: the full-page seller screenshot shows the sticky header mid-page — a screenshot-stitching artefact, not a layout bug.
