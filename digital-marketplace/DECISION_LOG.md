# Decision log
| Date | Decision | Rationale |
|---|---|---|
| 2026-12-01 | Modular monolith: FastAPI + SQLAlchemy 2 + PostgreSQL 16; Next.js 16 | Per master prompt; versions checked via npm/pip registries |
| 2026-12-01 | Money as integer minor units; banker's rounding for commission | No floats in finance |
| 2026-12-01 | No default commission; seller checkout blocked until owner-level approval | "Do not activate unapproved commercial terms" |
| 2026-12-01 | JWT in HttpOnly cookie + double-submit CSRF; Bearer also accepted | CSRF-safe cookies; API clients |
| 2026-12-01 | Factory new versions of published products are staged until promoted | Don't ship unreviewed content to live buyers |
| 2026-12-01 | Local-disk storage default, S3Storage implemented but untested | No paid infra without approval |
| 2026-12-01 | Redis-backed rate limit with local fallback | Multi-worker safety without failing open |
| 2026-12-01 | Plain Tailwind components instead of shadcn/ui | Avoid generator/tooling dependency; same accessibility checks via Playwright |
