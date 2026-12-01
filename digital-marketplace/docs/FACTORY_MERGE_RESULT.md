# Factory merge result and Marketplace integration tests (2026-12-01)
Owner authorisation received for PR #9 under conditions; all conditions were checked on the final PR head before merging.
## Conditions → evidence
| Condition | Result |
|---|---|
| Diff stays within `digital-product-factory/` | PR head `ffb4b1b`, 887 files, **0 outside**; merged result vs previous main: 887 files, +148,048/−10, **0 outside** |
| No secrets / sensitive information | tree and all 56 commits: **0** matches for Anthropic/OpenAI/AWS/GitHub/Razorpay/Slack/Google/Hugging Face key patterns and private-key blocks; 0 `.env`/key files; 0 e-mail addresses |
| No merge conflicts | `git merge-tree`: clean; GitHub `mergeable=true` |
| No unapproved publication | factory STATUS: "Publication: NOT READY for any book"; no claims of live/published books; marketplace import yields 0 published products |
| Required CI checks | `main` has **no branch protection and no required checks**, and the marketplace workflows are path-filtered, so no check ran on the PR. Equivalent verification was done instead (this table) and the marketplace CI now also runs on `digital-product-factory/ebooks/**` changes |
| Factory validation checks (re-run on the PR head) | `tools/business_workbook_tests.py` **113/113 pass**; `tools/static_prompt_check.py` **42/42** pass (static; live model tests not run — no credential) |
| Squash merge, no LFS, no history rewrite | squash commit **`3b22c14`** ("Digital Product Factory EB001-EB010 (#9)"); the source branch `ccr-0b0b0dcc-uue4vt` still exists unchanged at `ffb4b1b` (history preserved there); no LFS; nothing force-pushed |
| Existing Factory files, approval gates, drafts, author, pricing preserved | 885 files added, 2 modified (`STATUS.md`, `ebooks/PORTFOLIO.md` — as on the branch); no file removed; see integration results below |
## Marketplace integration tests on the files now on `main` (`FACTORY_EBOOKS_DIR=digital-product-factory/ebooks`)
| Test | Result |
|---|---|
| `test_real_books.py` (3) + `test_factory_adapter.py` + `test_gates.py` | **13 passed**: importer builds EB001–EB010 drafts + the set, every release-manifest hash verified, 52 real files byte-equal to the factory hashes through purchase → download, tampered file blocks the book, pending books cannot be published |
| Full backend suite with all services (PostgreSQL 16 Alpine, moto S3, real ClamAV, Mailpit, factory files) | **142 passed, 0 skipped** |
| Real import into a clean throw-away database (CLI `import-factory-set`) and read-back | **11 products (10 books + set), all `draft`, 0 published, `published_at` empty**; author **Sharayu Gaigole** on all; 52 files; blockers present (5 per book, 6 for EB006 and EB010: +finance/legal specialist reviews; 3 on the set: factory approval, publication authorisation, imprint); set: kind `bundle`, **INR 49,900 paise = ₹499, compare-at 200,000 paise = ₹2,000, `price_locked`**, no USD, no per-book prices |
| Staging stack validation | passes; leaves 0 published products and 0 active test accounts (cleanup added this phase) |
## Not changed / still true
EB001–EB010 stay unpublished drafts. Clearing blockers is an owner-role action in Admin → Products; nothing was cleared. EB006/EB010 specialist reviews, human editorial review, USD price and imprint remain open owner items. Repository size grew by ~87 MB (no LFS by owner decision; revisit if rebuilds of PDFs/ZIPs are committed often).
