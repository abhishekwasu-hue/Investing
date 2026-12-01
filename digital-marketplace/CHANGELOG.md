# Changelog
## 0.1.0 — 2026-12-01
Initial implementation: backend (auth/MFA, catalog/category engine, purchase + sandbox payments, ledger, refunds, downloads, seller + admin, factory import, AI helpers), Next.js storefront/seller/admin UI, Alembic migration 0001, backup/restore scripts, Docker/CI files, tests.

## 0.1.1
Redis-backed shared rate limiting (local fallback), configurable login limit, admin categories UI + `GET /api/admin/categories`, seller and category browser E2E tests.
