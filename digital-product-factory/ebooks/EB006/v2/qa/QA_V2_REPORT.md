# EB006 V2 QA report (template edition, 29 Nov 2026)

Reviews addressed: BUSINESS_V2_TUTORIAL_REVIEW, BUSINESS_FIXTURE_FOLLOWUP, FINAL_GATE_EVIDENCE_REVIEW (see reviews/).
Fact-check register (claim level, INCOMPLETE): ebooks/EB006/qa/FACT_CHECK_REGISTER_2026-11-29.md.
 Corrections: tutorial rewritten against the packaged worksheet cells with synthetic fixtures; workbook guards for zero, blank and boundary inputs; unverified vendor statements removed.

Finance specialist gate (external approval, separate): no accountant has reviewed the reconciliation or aging method. Specialist package: ebooks/EB006/qa/SPECIALIST_REVIEW_PACKAGE_2026-11-29.md (not an approval).

Status: build complete from the validated business template; NOT approved for sale or publication. Owner approval and human editorial review pending.

## Measured results
| Check | Result |
|---|---|
| PDF pages | 49 |
| Words (PDF text) | 7985 |
| 'undefined' text in PDF | False |
| Orphaned labels (rule-based, end of page) | 0 |
| Stray ':::' artefacts in PDF text | 0 |
| EPUBCheck 5.4.0 | 0 errors/0 warnings (fatal 0) |
| ZIP integrity (testzip) | OK (13 entries) |
| Release manifest hashes | OK (10 checked) |
| Static prompt check (rule-based, NOT live model tests) | Total prompts checked (static): 9; pass (static): 9; review: 0 |

## Not done for this book
- Page-by-page visual review at readable size: not performed for this book in this pass (EB001 V2.1 had a dedicated review).
- Live prompt tests: no model endpoint available.
- Content review by a subject specialist: not performed. Chapter text is the V1 manuscript. The V2 template adds objectives, takeaways, assignments, colour boxes, a visual-guide appendix (three original diagrams), Appendix A tutorial and Appendix B hypothetical case studies.
- Live tests of any AI prompt in the tutorial: not run (no model access; no credential requested).
- Tutorial spreadsheet tests: LibreOffice recalculation of the packaged template with synthetic inputs (ebooks/business_workbook_fixture_results_2026-11-29.md). Excel and Google Sheets were not tested directly.
- Vendor claims: only text verified in this review is stated. Google Sheets IF, COUNTIF, ARRAYFORMULA and ABS are confirmed on Google's function list; other functions were not confirmed there.
- Physical device review: not performed.
- Commercial title and imprint checks: not performed for this book (see series notes for children's titles only).
- Prices: not set (pending independent India and Global research).
- Author name and publishing imprint: not printed (owner decision pending).

## Files
See final/RELEASE_MANIFEST.sha256 for hashes of every release file in ebooks/EB006/v2/final/ (the manifest excludes itself).

## Update 2026-12-02 (history above is kept unchanged)
Rebuilt after the AI editorial and finance-accuracy review (fixes F1-F14 applied; see docs/ai-review/EB006_FIXES_APPLIED.md in the marketplace repo). This AI review is not an accountant review; the book must not be described as professionally reviewed. The "NOT approved for sale" line above is history: the owner decides whether the AI review replaces external review. Reader-facing text no longer contains internal status wording or the imprint placeholder; the author name is printed. EPUBCheck was not re-run in this pass (no EPUBCheck available offline); EPUB XML well-formedness checked only. PDF pages: 49 (the 100-page owner minimum is not met; not padded).

## Update 2026-12-03 (expansion; history above is kept unchanged)
Rebuilt V2 with 17 chapters and Appendices A to D: 160 pages, A5, body font unchanged (shared theme.css not modified). Static prompt check: 25 of 25 pass (static only; no live model was run). Workbook tests 113/113. EPUB: 33 XML parts well-formed (xmllint), mimetype correct; EPUBCheck not run. Marketplace importer tests: 10 passed. This is not an accountant review.
