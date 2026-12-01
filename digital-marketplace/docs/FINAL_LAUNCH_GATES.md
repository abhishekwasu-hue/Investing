# Final launch gates (updated in Phase 9, 2026-12-01)
Three readiness levels. **Production readiness is NOT declared** — gates marked ⛔ depend on people, money or external validation, not on code.
## Level 1 — Development readiness ✅
Code, tests and docs complete for the approved scope: 116 backend tests + 8 frontend unit + Playwright flows (desktop/tablet/mobile), migrations 0001–0006 verified up/down/up, CI green. Evidence: TEST_REPORT.md.
## Level 2 — Sandbox / private-staging readiness ✅ (package) · ⛔ (deployment)
| Gate | State | Evidence / owner action |
|---|---|---|
| Full purchase → download → refund with real EB001–EB010 files (sandbox payments) | ✅ | test_real_books.py, launch_audit e2e |
| Container images, production and staging stacks, backup/restore (incl. encrypted), rollback | ✅ in CI | workflow `marketplace-containers` |
| Real antivirus integration (ClamAV): EICAR, ZIP/nested, bombs, freshness, fail-closed, concurrency | ✅ real clamd, in CI and locally | FINAL_SECURITY_AUDIT.md (Phase 9 scanner validation) |
| Container vulnerabilities: zero fixable HIGH/CRITICAL in api, web, nginx, postgres, redis, clamav; SBOMs; enforced CI gate | ✅ | CONTAINER_VULNERABILITY_REPORT.md; the unfixable Debian items are classified there |
| Private staging stack validated end-to-end in real containers | ✅ | `scripts/staging_validate.sh`; STAGING_DEPLOYMENT.md |
| VPS read-only assessment script | ✅ ready, **not run** (needs your authorisation) | `scripts/vps_readonly_assessment.sh` |
| Factory branch merge-readiness | ✅ report + draft PR, **not merged** | FACTORY_MERGE_READINESS.md |
| S3-compatible storage path (presigned delivery, outage recovery) | ✅ against moto | test_s3_integration.py; real provider untested |
| SMTP path | ✅ against Mailpit | test_email.py |
| Load behaviour measured | ✅ sandbox host | PERFORMANCE_REPORT.md (not the VPS) |
| Private staging on the VPS | ⛔ owner approval + VPS audit | STAGING_DEPLOYMENT.md |
## Level 3 — Production readiness ⛔
| # | Gate | Who | Status |
|---|---|---|---|
| 1 | Razorpay test run with real test keys (docs/RAZORPAY_SETUP.md; `scripts/razorpay_testmode_verify.py`) then KYC/activation and live keys | owner | ⛔ keys not provided |
| 2 | Owner publication decision for the ten-book set: clear blockers (factory approval, human editorial review, live prompt tests, copyright and licence declarations; EB006 finance and EB010 legal/tax specialist reviews), USD price (if any), imprint | owner + specialists | ⛔ all ten books are drafts |
| 3 | Legal: terms, privacy, refund, licensing, copyright-complaint, seller, support and AI-content policies reviewed by advocates (drafts in LEGAL_REVIEW_PACK.md); grievance officer appointed; tax invoice format and GST position confirmed by a CA; payments/RBI counsel on the money flow | owner + professionals | ⛔ |
| 4 | Hosting decision, VPS capacity audit (run the assessment script; stack ≈1.4 GiB typical incl. ClamAV ≈1.06 GiB, ≈2.2 GiB during a ClamAV signature update, ceiling 5.5 GiB), DNS/TLS, off-VPS backups, restore rehearsal on the VPS | owner/ops | ⛔ |
| 5 | Antivirus running with `AMW_REQUIRE_CLEAN_SCAN=true` | ops | ⛔ (production refuses to start without it unless explicitly acknowledged) |
| 6 | SMTP provider + DNS records (SPF/DKIM/DMARC) | owner | ⛔ (paid services need approval) |
| 7 | Object storage decision (local disk is adequate at launch scale; managed storage optional) | owner | ⛔ optional |
| 8 | Independent penetration test; real-VPS load test | owner | ⛔ recommended |
| 9 | Native-speaker review of non-English UI text, or hide unreviewed languages | owner | ⛔ |
| 10 | Factory branch `ccr-0b0b0dcc-uue4vt` merged into main (inspected: 56 commits, 887 files, all inside `digital-product-factory/`, 885 added / 2 modified, 0 files elsewhere — a conflict-free, scope-confined merge) or the approved `ebooks/` folder supplied | owner | ⛔ not merged by me (owner-guarded) |
| 11 | Staging sign-off by the owner, then written approval to deploy production | owner | ⛔ |
## Features that stay disabled (and do not block direct sales — tested)
Affiliate commissions · seller payouts / live settlements · paid subscriptions · featured-listing charges · paid AI integrations · international seller settlements · tax (off until a CA confirms). Switching any of them on needs a separate decision; the dashboard shows the locked ones with the reason.
## Minimum path to a first public sale of company-owned products
Gates 1, 2, 3 (at least terms/privacy/refund + invoice format), 4, 5, 6, 11 — in that order of lead time (legal and specialist reviews are the long poles).

Single owner document with every remaining decision, split into staging / first sale / public launch / optional: **docs/OWNER_CONFIGURATION_CHECKLIST.md**.
