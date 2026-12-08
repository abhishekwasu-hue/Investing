# Task queue (priority order) — updated 2026-12-01
Legend: [x] done · [~] partial · [ ] pending · [B] blocked (see QUESTIONS.md)
## Done
[x] Backend core, schema+migration 0001, payments sandbox, ledger, downloads, seller/admin, factory import, AI helpers, Redis rate limit, storefront/seller/admin UI, E2E, backup/restore, docs
## Launch-readiness pass (2026-12-01) — see docs/FUNCTIONAL_AUDIT.md
[x] repo verification · [x] functional audit + fixes · [x] browser/a11y/screenshot review · [x] real EB001–EB010 draft import · [x] E2E purchase edge cases · [x] Razorpay credential-free integration + guide · [x] container CI green · [x] gated features verified off · [x] launch docs
Next exact action: owner supplies Razorpay test keys → run RAZORPAY_SETUP §4; owner decisions in QUESTIONS 14–19.
## Phase 7 (2026-12-01)
[x] state verification · [x] real-book integrity + versioning + isolation tests · [x] storefront polish + tablet + translations · [x] production package + CI job · [x] readiness levels documented
Next exact action: owner decisions QUESTIONS 14–20 and Razorpay test keys.
## Pending
(Also done: affiliates 0005, global languages, English-only dashboards.)
(PR #2 merged to main 1429b3b. Added since: password reset, PDF watermark, country pricing 0004, licence verify, admin product/orders UI, wishlist + review UI.)
0. [x] Homepage CMS (hero copy per language, admin UI, settings.manage-gated)
1. [x] PR #1 merged to main (0ca017a) after green CI. Continue on branch ccr-01cd93fc-zwura6 → next PR
2. [B] Docker build/compose smoke test — no Docker daemon in this environment
3. [x] Discount campaigns + migration 0002
4. [ ] Homepage CMS (admin-set hero/featured collections) + featured toggle UI
5. [x] UI i18n hi/mr storefront (needs native review)
6. [x] LLM adapters + reviewable jobs (mock-tested; live provider [B] needs key)
7. [x] Bulk product upload (ZIP+CSV, API; no UI yet)
8. [~] Subscriptions: approval gating + free-plan activation done; paid recurring billing [B] needs provider/legal approval
9. [x] Shop logo/banner, review reply UI, bulk-upload UI, per-product download analytics
10. [~] Security: pip-audit + npm audit clean, CSP, abuse-case tests done; in-process perf smoke done (search 290→68 ms via GIN, migration 0003); real load test pending
11. [B] Razorpay test-mode verification (needs test keys) · [B] ClamAV/S3 (paid/infra) · [B] legal/tax gates · [B] real factory ebooks · [B] password reset/email (needs email service)
12. [x] Phase 8 items 1-9, 11, 13 implemented and tested locally (see STATUS.md)
13. [~] Phase 8 CI: jobs clamav / staging-package / Trivy first run pending; fill placeholders in FINAL_SECURITY_AUDIT.md
14. [B] Owner items 21-27 in QUESTIONS.md; Razorpay test keys; staging deployment approval
15. [x] Phase 9: container vulnerability closure + gate, ClamAV validation + bomb policy, skipped tests executed, factory merge-readiness, staging validated in real containers, VPS assessment script, owner checklist
16. [B] Run scripts/vps_readonly_assessment.sh (needs owner authorisation) → staging deploy approval → owner review of the private staging site (next milestone; no automatic new phase)

17. [x] Verify Phase 9 main + CI; Factory PR #9 merged; integration tests on real Factory files (142 passed); credential exposure review (no repo/CI exposure); staging installer + exact configuration prepared and tested locally
18. [B] VPS assessment output (owner runs one command) → owner approves configuration → run Block 1/2 → owner reviews the private staging site (next milestone)
19. [x] Complete visual review delivered (docs/VISUAL_REVIEW.md). [ ] Owner decision: fix B1–B3 (library overflow, favicon, /admin shell for non-staff) before staging?
20. [x] B1–B3 fixed (library overflow, favicon, /admin for non-staff).
21. [x] AI reviews EB006/EB010, legal texts, translation review. [ ] Apply book fixes + rebuild + rerun workbook tests + update release manifests (needs go-ahead). [B] Razorpay live (owner).
22. [x] EB006/EB010 fixes applied + rebuilt. [ ] EPUBCheck on both EPUBs; [ ] decide on the 100-page minimum (49 pages now); [B] publication blockers (owner).
23. [x] EB006/EB010 expanded past 100 pages. [ ] EPUBCheck both EPUBs; [ ] Opus review decision; [B] publication blockers (owner).
24. [x] All ten books >= 100 pages, rebuilt and verified together. [ ] EPUBCheck all ten EPUBs (owner machine); [B] publication blockers (owner).
