# Questions for owner (provisional defaults in brackets; work continues meanwhile)
1. Commission rate(s) for sellers [none active; seller checkout blocked until you approve a rate].
2. Refund policy for digital goods [no automatic refunds; admin-initiated only].
3. GST/TCS/TDS treatment and invoice format [tax = 0, invoices flagged "not_reviewed"; needs CA/legal review].
4. Razorpay account/Route eligibility and international payments [sandbox only].
5. Which factory ebooks (EB001–EB010) are owner-approved and where do exports live? [none exist in repo yet; integration tested with a labelled synthetic fixture].
6. VPS audit access for deployment [not touched].
7. Default download limit per purchase [5] and link lifetime [5 min].
8. Hosted ClamAV / object storage (paid services) [local disk, unscanned].
9. Native-speaker review of ALL non-English UI strings (hi, mr, es, fr, de, pt, ar, zh, ja in lib/i18n.ts, lib/i18n_world.ts) [machine-drafted by the assistant, live in the language switcher; `reviewed` flag in LANGS is false until a native speaker signs off].
10. AI provider choice + API key and monthly budget (paid service) [adapters ready, provider "none"].
11. Email provider (SMTP/SES) for password reset and notifications [console mailer in dev; production refuses to start mailing without SMTP]. Email verification at signup not implemented.
12. Affiliate commission rate and payout terms [rule scope "affiliate" is inactive until the owner role approves a rate; payouts disabled].
13. Featured-listing fees and customer subscription pricing [not built: need approved prices and billing provider].
14. Publish the ten-book set? Owner must clear publication blockers (approval, copyright declaration and licence-terms declaration per book, human editorial review, EB006 finance review, EB010 legal/tax review) [drafts only; nothing public].
15. USD price for the set and publishing imprint [OPEN in factory COMMERCIAL_TERMS; no international price shown].
16. Merge factory branch ccr-0b0b0dcc-uue4vt (real EB001–EB010 files) into main, or supply the ebooks/ folder [read-only use so far].
17. Razorpay test keys + webhook secret (docs/RAZORPAY_SETUP.md), then KYC/live activation [sandbox only].
18. Hosting target + antivirus + SMTP + managed S3-compatible storage (MinIO public images withdrawn) [local/CI test-grade only].
19. VPS audit/deploy approval (instructions in docs/DEPLOYMENT.md; nothing executed on the VPS).
20. Approve production deployment to the Hostinger VPS (read-only audit first per docs/PRODUCTION_DEPLOYMENT.md §0): hostname/DNS, free loopback port, Docker present?, backup destination off-VPS [package ready; nothing run on the VPS].
21. SMTP provider and sender domain (SPF/DKIM/DMARC) [console/Mailpit only; paid service needs approval].
22. ClamAV host and capacity (needs >= 3 GiB free RAM or a separate scanner host) [production requires clean-scan mode].
23. Object-storage provider choice (research/STORAGE_PROVIDERS.md) [local disk; nothing activated].
24. Enable tax (GST) and its rate/label after CA confirmation [tax off by default; engine tested].
25. Professional legal review of docs/LEGAL_REVIEW_PACK.md; grievance officer name [drafts only].
26. Private staging host, hostname and reviewer credentials; approval to deploy staging on the VPS [package ready, not deployed].
27. Guest checkout (competitor review shows it is common) [not built: account required; owner decision].

## Phase 9 consolidation
All open owner items are now in ONE document: docs/OWNER_CONFIGURATION_CHECKLIST.md (A staging · B first sale · C public launch · D optional). Needed next, only these: (28) permission to run the read-only VPS assessment and the VPS RAM result; (29) approval + hostname + reviewer password for private staging; (30) factory branch merge decision (docs/FACTORY_MERGE_READINESS.md — squash? LFS?). Items 21–27 above are not needed for staging.

## After Phase 9 (private staging)
Resolved: 16 (Factory merge — done, `3b22c14`), 30 (merge decision — done). Open and needed for staging only: (A) run the VPS assessment command (docs/VPS_ASSESSMENT.md) and send the output; (B) your staging domain/hostname (`staging.<your-domain>`) and DNS A record; (C) approve docs/PRIVATE_STAGING_CONFIGURATION.md (or state changes); (D) choose the reviewer password when the installer asks; (E) **rotate the exposed Anthropic key** (docs/CREDENTIAL_SECURITY.md) — not done by me.

## After AI reviews (2026-12-02)
(a) Approve rebuilding EB006/EB010 with the listed fixes. (b) Supply legal fields (entity name, address, CIN/GSTIN, support e-mail/phone, grievance officer, governing-law city, retention periods, seller economics). (c) Confirm the strict grievance clock (24h acknowledge / 7 days resolve). (d) EB010 F2: add primary-verified DPDP dates or keep no-dates wording. (e) Razorpay account + KYC + live keys (owner only).

## After book rebuild (2026-12-02)
Both books are 49 pages against your 100-page minimum: extend the content (real new material) or relax the minimum? Run EPUBCheck on EB006/EB010 EPUBs (or allow me a way to run it). Clear publication blockers only after you decide.

## After expansion (2026-12-03)
Resolved: 100-page minimum (EB006 137, EB010 136 substantive pages). Open: EPUBCheck on both EPUBs; whether to run the independent Opus 5.5 review required by your instruction (needs the model to be available/authorised — I cannot confirm); native-speaker check of the Hindi/Marathi sample phrases; release authorisation.

## After the set expansion (2026-12-08)
1) Run EPUBCheck on all ten EPUBs: `java -jar epubcheck.jar <file>.epub` (the sandbox forbids running it). 2) Read the books you plan to sell most prominently — AI-assisted, not professionally reviewed. 3) Decide when to clear publication blockers (the set is the sale unit). 4) Do not sell anything from ebooks/EBxxx/final/ (old V1 files).

## 2026-12-10 (company details)
Resolved: imprint (none; author only), company as owner of the project only. Waiting: current-account details (owner, later). Still open from the previous list: registered-office address wording, GSTIN status, support e-mail/phone, grievance officer, governing-law city, brand name (AMW Digital Marketplace or new), domain/VPS for staging.
