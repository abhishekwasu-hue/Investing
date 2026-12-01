# Acceptance tests
Mapped to master prompt §19; results in TEST_REPORT.md. Backend: `backend/tests/` (test_core, test_marketplace, test_factory, test_backup_restore) against real PostgreSQL 16. Frontend: `frontend/lib/api.test.ts` (Vitest), `frontend/e2e/purchase.spec.ts` (Playwright desktop + mobile, includes horizontal-overflow checks).
Run: `cd backend && python -m pytest -q` · `cd frontend && npx vitest run && npx playwright test` (needs running API + web and `scripts/e2e_prepare.py`).
