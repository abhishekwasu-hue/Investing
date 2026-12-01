# Launch checklist — selling the company-owned ebook set
Status key: ✅ done & verified · 🟡 done, awaiting external verification · ⛔ owner/external action required.
## Software (verified in this repo)
- ✅ Purchase flow (sandbox): discover → product → cart → checkout → pay → order page → library → authorised download; failed payment, duplicate/replayed/tampered webhooks, unauthorised and expired download links, refunds, factory duplicate import, version updates, seller/customer isolation (`TEST_REPORT.md`).
- ✅ Real EB001–EB010 files imported as drafts; set price ₹499 (list ₹2,000); author Sharayu Gaigole; no invented prices.
- ✅ Accessibility (axe WCAG A/AA, 0 critical/serious) and mobile layout checked on the main pages; screenshots in `screenshots/audit/`.
- ✅ Disabled by default (tested): affiliates, seller payouts/live settlements, paid subscriptions, featured-listing charges, paid AI, international settlements. They do not affect direct sales.
- 🟡 Razorpay: code complete, mock-tested → run `docs/RAZORPAY_SETUP.md` §4 with real test keys.
- ✅ Container images build and the full stack smoke test passes in GitHub Actions (`marketplace-containers`); 🟡 not yet run on the VPS.
## Owner actions (⛔)
1. Razorpay test keys + webhook secret; later KYC/activation and live keys.
2. Decide publication of the set; give USD price (if any) and imprint; approve each book (copyright declaration and licence-terms declaration) — then clear blockers in Admin (owner role) and publish.
3. EB006 finance review and EB010 legal/tax review (or remove those titles from the set).
4. Legal: terms, privacy, refund policy, licence text, GST/invoice format (all pages currently marked draft).
5. Hosting decision; antivirus (ClamAV) and `AMW_REQUIRE_CLEAN_SCAN=true`; SMTP for password-reset emails; managed S3-compatible storage (MinIO images are no longer published).
6. Merge the factory branch `ccr-0b0b0dcc-uue4vt` (or supply the `ebooks/` folder) so production imports use the owner's files.
7. Native-speaker review of non-English UI text (or hide languages until reviewed).
## Go-live runbook (only after the above; needs explicit approval)
1. Audit VPS read-only (see DEPLOYMENT.md) → choose ports; 2. deploy the compose project under its own name; 3. `import-factory-set` from the approved folder; 4. owner clears blockers; publish the set; 5. one real ₹ test purchase + refund; 6. enable backups cron and verify a restore; 7. monitor `/healthz`, Admin → System.
