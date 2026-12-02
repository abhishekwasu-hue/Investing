# EB005 V2 QA report (regenerated 2026-12-02 from the current build)

PDF checked: EB005_V2_Premium_Ebook.pdf · SHA-256 156748ad449b46e0090721b90fdff52970f746ba438897697b1147d9763a1120
Test dates: validation table and EPUBCheck as recorded in ebooks/business_v2_validation_2026-11-29.md (latest run 2026-12-02); workbook fixtures in ebooks/business_workbook_fixture_results_2026-11-29.md; page gate in ebooks/PAGE_AUDIT_2026-12-01.md.

Reviews addressed: BUSINESS_V2_TUTORIAL_REVIEW, BUSINESS_FIXTURE_FOLLOWUP, FINAL_GATE_EVIDENCE_REVIEW (see reviews/).
Fact-check register (claim level, INCOMPLETE): ebooks/EB005/qa/FACT_CHECK_REGISTER_2026-11-29.md.
 Corrections: tutorial rewritten against the packaged worksheet cells with synthetic fixtures; workbook guards for zero, blank and boundary inputs; unverified vendor statements removed.

Pagination: the earlier drop from 54 to 36 pages was caused by unwrapped inline code forcing Chromium shrink-to-fit (body text 6.8 pt). Fixed in the shared theme; body text measured 10.2 pt on 29 Nov 2026 (55 pages).

Status: build complete from the validated business template; NOT approved for sale or publication. Owner approval and human editorial review pending.

## Measured results
| Check | Result |
|---|---|
| PDF pages | 105 |
| Words (PDF text) | 19377 |
| 'undefined' text in PDF | False |
| Orphaned labels (rule-based, end of page) | 0 |
| Stray ':::' artefacts in PDF text | 0 |
| EPUBCheck 5.4.0 | 0 errors/0 warnings (fatal 0) |
| ZIP integrity (testzip) | OK (13 entries) |
| Release manifest hashes | OK (10 checked) |
| Static prompt check (rule-based, NOT live model tests) | Total prompts checked (static): 11; pass (static): 11; review: 0 |

## Not done for this book
- Page-by-page visual review at readable size: not complete. Short pages were adjudicated visually (ebooks/SHORT_PAGE_ADJUDICATION_2026-12-01.json); every page has not been reviewed (QUESTIONS Q37).
- Live prompt tests: no model endpoint available.
- Content review by a subject specialist: not performed. The text is the V2 expanded edition (chapters deepened and new chapters added for the 100-page minimum; see STATUS.md). Each chapter has objectives, takeaways, an assignment and colour boxes; appendices give visual guides, a tutorial and hypothetical case studies.
- Live tests of any AI prompt in the tutorial: not run (no model access; no credential requested).
- Tutorial spreadsheet tests: LibreOffice recalculation of the packaged template with synthetic inputs (ebooks/business_workbook_fixture_results_2026-11-29.md). Excel and Google Sheets were not tested directly.
- Vendor claims: only text verified in this review is stated. Google Sheets IF, COUNTIF, ARRAYFORMULA and ABS are confirmed on Google's function list; other functions were not confirmed there.
- Physical device review: not performed.
- Commercial title and imprint checks: not performed for this book (see series notes for children's titles only).
- Prices: the owner set the INR price for the ten-book set (list ₹2,000; ₹499 after discount), 1 Dec 2026. USD and per-book prices are not set.
- Author: Sharayu Gaigole, printed in the front matter (owner decision, 1 Dec 2026). Publishing imprint: not printed (owner decision pending). Publication: not authorised.

## Files
See final/RELEASE_MANIFEST.sha256 for hashes of every release file in ebooks/EB005/v2/final/ (the manifest excludes itself).
