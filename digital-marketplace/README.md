# AMW Digital Marketplace
Digital-only multi-vendor marketplace (FastAPI + PostgreSQL + Next.js). Status: STATUS.md · Tests: TEST_REPORT.md · Plan: MARKETPLACE_PLAN.md · Prompt: prompts/MASTER_IMPLEMENTATION_V1.md
## Run locally (no Docker)
```
createdb amw_dev   # PostgreSQL 16, user amw/amw (or set AMW_DATABASE_URL)
cd backend && pip install -r requirements.txt
alembic upgrade head && python -m app.cli init-db          # schema + roles + 25 categories
python -m app.cli create-admin you@example.com super_admin  # then enrol MFA at /admin
uvicorn app.main:app --port 8000
cd ../frontend && npm ci && BACKEND_URL=http://localhost:8000 npm run build && BACKEND_URL=http://localhost:8000 npm start   # http://localhost:3000
```
Tests: `cd backend && python -m pytest -q` (needs PostgreSQL db `amw_test`); `cd frontend && npx vitest run`; E2E: `python scripts/e2e_prepare.py` then `npx playwright test`.
Docker: `cd deploy && cp .env.example .env && docker compose up --build` (untested). Payments are sandbox-only; see docs/PAYMENT_LEGAL_GATES.md.

## Useful settings (env prefix `AMW_`)
`DATABASE_URL`, `SECRET_KEY`, `REDIS_URL` (shared rate limits), `PAYMENT_PROVIDER` (sandbox|razorpay), `LIVE_PAYMENTS_ENABLED`/`LIVE_SETTLEMENTS_ENABLED` (keep false), `REQUIRE_CLEAN_SCAN`, `AI_PROVIDER` (none|anthropic|openai_compatible) + `AI_API_KEY`, `AI_MODEL`, `AI_*_MICRO_USD_PER_MTOK`, `AI_DAILY_BUDGET_MICRO_USD`, `LOGIN_RATE_LIMIT_PER_MINUTE`. Factory contract: docs/FACTORY_CONTRACT.md. Task queue: TASK_QUEUE.md. Perf smoke: `python scripts/perf_smoke.py 5000`.
