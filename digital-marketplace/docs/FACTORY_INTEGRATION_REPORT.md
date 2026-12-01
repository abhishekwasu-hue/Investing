# Factory integration report — EB001–EB010 (2026-12-01)
## Where the real outputs are
`main` contains only factory research/status. The built books are on branch **`origin/ccr-0b0b0dcc-uue4vt`** (another session's work: `digital-product-factory/ebooks/EBxxx/v2/final/`, 1,037 files). That branch is **not merged** and was only read (via `git archive` into a scratch folder); nothing from it was copied into this repository. Owner action: merge or otherwise publish that branch, or give the marketplace importer a folder containing the `ebooks/` tree.
## What was imported (real files, local development database)
`python -m app.cli import-factory-set <…/digital-product-factory/ebooks>` — every book's `RELEASE_MANIFEST.sha256` is verified before import (a mismatching or missing file aborts that book).
| Book | Version | Deliverables imported | PDF pages (read from file) | Size |
|---|---|---|---|---|
| EB001 AI for Small Business Owners | 2.1 | 7 (premium PDF, EPUB, DOCX, prompt library PDF, workbook PDF, XLSX toolkit, 90-day planner PDF) | 116 | 2.0 MB |
| EB002 The One-Person AI Company | 2.0 | 5 (PDF, EPUB, DOCX, prompt library MD, workbook PDF) | 56 | 0.8 MB |
| EB003 100 Practical AI Workflows for Business | 2.0 | 5 | 99 | 1.0 MB |
| EB004 AI Marketing Playbook | 2.0 | 5 | 50 | 0.7 MB |
| EB005 AI-Powered Sales & Customer Service | 2.0 | 5 | 48 | 0.8 MB |
| EB006 AI for Accounting & Business Finance | 2.0 | 5 | 49 | 0.7 MB |
| EB007 AI Automation for Retail Businesses | 2.0 | 5 | 48 | 0.7 MB |
| EB008 AI Productivity for Entrepreneurs | 2.0 | 5 | 44 | 0.7 MB |
| EB009 AI Business Automation Without Coding | 2.0 | 5 | 47 | 0.7 MB |
| EB010 AI Implementation Guide for Indian MSMEs | 2.0 | 5 | 48 | 0.8 MB |
Total 52 files, 8.9 MB. Each book also got its front cover, back cover and free-sample PDF as previews. Not imported as deliverables: the aggregate `*_Complete_Product_Package.zip` (duplicates), internal manuscripts/QA/fact-check/research files. Titles come from `ebooks/PORTFOLIO.md`; description = the first real paragraph of each book's own manuscript.
## Result
- 10 draft products + 1 draft **bundle** "Business E-book Set (EB001–EB010)"; 10 import records, 11 audit entries; re-running the import produced 10× `duplicate` (idempotent, no new rows).
- **Author** for all: Sharayu Gaigole (owner decision recorded in `COMMERCIAL_TERMS_2026-12-01.md`). **Price:** the set only — list ₹2,000, selling ₹499 INR (compare-at 200000 / amount 49900 paise, price-locked). **No per-book price, no USD price** was invented; individual books have no price and cannot be bought.
- Everything stays **draft**. Publication is blocked by explicit blockers (cleared only by the owner role, each clearance audited): factory approval pending owner; human editorial review pending; live AI-prompt tests not run; copyright/licence declaration pending owner; + EB006 "accountant/finance specialist review (external)"; + EB010 "lawyer and accountant review (external)"; + for the set: publication authorisation and imprint not given.
## Verified end-to-end (local throw-away DB; the set was marked published there only to exercise the buyer flow — never on a shared/public system)
Product page shows ₹499 / ₹2,000 / 75% off, author, "What's included (10 titles)" with the 10 real covers, real page counts and 10 free-sample links, **no USD price**; purchase with failed then successful sandbox payment; library lists the set and all 10 books with 52 files; the downloaded EB002 PDF's SHA-256 equals the factory release-manifest hash.
## Missing / open (exact)
1. Owner authorisation to publish; USD price; imprint (`COMMERCIAL_TERMS` OPEN items).
2. Copyright/licence declaration for each book (importer will not assert it).
3. Human editorial review, live prompt tests (factory QA: not done); EB006 finance and EB010 legal/tax specialist reviews.
4. Fact-check registers are marked INCOMPLETE in the factory.
5. The factory branch merge (above). The set has no designed cover image of its own (page shows a collage of the 10 covers).
6. Antivirus scanning of the 52 files (stored `unscanned` until ClamAV is configured).

## Phase 7 re-verification (2026-12-01, same factory branch head `ffb4b1b`, unchanged)
`backend/tests/test_real_books.py` (runs only when `FACTORY_EBOOKS_DIR` points at the real folder; skipped otherwise) against a throw-away PostgreSQL DB:
- import → 10 drafts + 1 draft set; second import → 10× `duplicate`, 11 products total; all 52 stored files are owner-only (mode 0600) in private storage outside any web root.
- version update: a new manifest version of EB002 imports as `new_version`; author/price untouched; set price still ₹499 / ₹2,000.
- full buy of the set in sandbox (idempotent checkout key → one order; replayed payment event → no second fulfilment; total ₹499, discount 0, tax 0) → library with 11 entitlements → **all 52 real files downloaded and SHA-256 equal to both our stored hash and the factory `RELEASE_MANIFEST.sha256`** → other customer gets 404 on links and orders, garbage token 403, no login 401 → refund ₹499 → previously issued link refused (403), library empty, ledger balanced, revenue 0.
- Defect found by this test and fixed: the download limit counted per purchase, so a 7-file book (EB001) could not be fully downloaded with a limit of 5; it is now **per file**.
- Previews: each book's factory-made sample PDF (and back cover) are imported as previews; the marketplace can also generate its own sample from any PDF (`POST /api/admin/products/{id}/pdf-sample`, covered by `test_pdf_sample_preview`).
