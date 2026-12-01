# Handover
Code map: docs/ARCHITECTURE.md. Gates that must stay closed until verified: `AMW_LIVE_PAYMENTS_ENABLED`, `AMW_LIVE_SETTLEMENTS_ENABLED`, commission approval, tax = 0, invoices "not_reviewed", legal pages marked draft. Research caveats: research/SOURCES.md tags each claim V/S/U — Razorpay India pages and Indian legal pointers are largely unverified. Pitfalls: rate limiter is per-process; storage is local disk by default; `current_version` controls what buyers download (new factory versions are staged until promoted). Factory repo contains research only — no approved ebook exists to import yet.

## Resume point
Branch ccr-01cd93fc-zwura6 (main contains PR #1). Read TASK_QUEUE.md "Pending". Local services for E2E: PostgreSQL 16 (`pg_ctlcluster 16 main start`; dbs amw_test/amw_e2e/amw_mig/amw_perf, user amw/amw), `scripts/e2e_prepare.py`, uvicorn :8000 with AMW_LOGIN_RATE_LIMIT_PER_MINUTE=100, `next start` :3000, CHROMIUM_PATH=/opt/pw-browsers/chromium-1243/chrome-linux64/chrome. A new container needs `pip install -r backend/requirements.txt pytest` and `npm ci`.

## Launch-readiness resume point (2026-12-01)
Open PR #5 on branch ccr-01cd93fc-zwura6 (merge when `marketplace-ci` AND `marketplace-containers` are green). Real factory files: `git archive origin/ccr-0b0b0dcc-uue4vt digital-product-factory/ebooks | tar -x -C <scratch>` then `python -m app.cli import-factory-set <scratch>/digital-product-factory/ebooks`. Audit e2e: `FACTORY_EBOOKS_DIR=<that folder> python scripts/e2e_prepare.py` (local DB only; it also publishes the set locally), start API/web, `npx playwright test e2e/launch_audit.spec.ts` (writes screenshots/audit/). Never publish the set on a shared system without the owner clearing blockers.

## Phase 7 resume point
PR #6 (branch ccr-01cd93fc-zwura6): merge when `marketplace-ci` and `marketplace-containers` (both jobs) are green. Real-book tests: `FACTORY_EBOOKS_DIR=<scratch>/digital-product-factory/ebooks python -m pytest tests/test_real_books.py`. Audit screenshots (desktop/tablet/mobile) regenerate with `e2e/launch_audit.spec.ts`. Production runbook: docs/PRODUCTION_DEPLOYMENT.md.

## Phase 8 handover
Start with docs/FINAL_LAUNCH_GATES.md, then STAGING_DEPLOYMENT.md, FINAL_SECURITY_AUDIT.md, BUSINESS_CONFIGURATION.md. Open owner decisions: QUESTIONS.md 14-27. Migrations: 0006 adds email verification, email_logs and scan columns (43 tables).

## Phase 9 handover
Read docs/OWNER_CONFIGURATION_CHECKLIST.md first, then CONTAINER_VULNERABILITY_REPORT.md, FINAL_SECURITY_AUDIT.md (Phase 9 sections), STAGING_DEPLOYMENT.md. To validate a staging stack: `cd deploy && STAGING_PASSWORD=… ../scripts/staging_validate.sh`. To check images: `scripts/image_security_gate.sh <api> <web> <outdir> [extra images]`. Local real-container work in the sandbox needs `dockerd` started manually, `--network host` builds with the proxy CA, and retries on Docker Hub 429. Do not add a `.trivyignore`; fix or document. The factory branch `ccr-0b0b0dcc-uue4vt` is untouched; a draft PR exists for review only.

## Private staging handover
Read docs/PRIVATE_STAGING_CONFIGURATION.md (exact commands), docs/VPS_ASSESSMENT.md (the one command to run), docs/CREDENTIAL_SECURITY.md (rotation), docs/FACTORY_MERGE_RESULT.md. `scripts/staging_install.sh` defaults to a dry run and refuses without `AMW_CONFIRM_DEPLOY=yes`, enough RAM (2200 MiB available), disk, a free port, and safe staging settings. Do not deploy before the owner approves the configuration.

## Visual review handover
Open `screenshots/complete-visual-review/AMW_Marketplace_Visual_Gallery.html` or the PDF. To regenerate: seed (`scripts/review_seed.py`, env AMW_DATABASE_URL must contain `amw_review`), start API + `next start`, run `scripts/visual_review_capture.cjs` (from `frontend/`, needs a fresh Next.js fetch cache), then `scripts/visual_review_build.py`.
