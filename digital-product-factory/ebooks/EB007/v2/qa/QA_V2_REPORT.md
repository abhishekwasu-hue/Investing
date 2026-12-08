# EB007 V2 QA report (template edition, 29 Nov 2026)

Reviews addressed: BUSINESS_V2_TUTORIAL_REVIEW, BUSINESS_FIXTURE_FOLLOWUP, FINAL_GATE_EVIDENCE_REVIEW (see reviews/).
Fact-check register (claim level, INCOMPLETE): ebooks/EB007/qa/FACT_CHECK_REGISTER_2026-11-29.md.
 Corrections: tutorial rewritten against the packaged worksheet cells with synthetic fixtures; workbook guards for zero, blank and boundary inputs; unverified vendor statements removed.

Reorder policy: order-up-to rule documented in ebooks/EB007/qa/REORDER_POLICY_RESEARCH_2026-11-29.md. The owner must confirm the order cycle and safety stock per item.

Status: build complete from the validated business template; NOT approved for sale or publication. Owner approval and human editorial review pending.

## Measured results
| Check | Result |
|---|---|
| PDF pages | 154 (was 48); substantive 144 (pp 6-149), chapters only 135; method in docs/ai-review/EB007_EXPANSION_REPORT.md |
| Words (PDF text) | 27828 |
| 'undefined' text in PDF | False |
| Orphaned labels (rule-based, end of page) | 0 |
| Stray ':::' artefacts in PDF text | 0 |
| EPUBCheck | NOT run after the 8 Dec 2026 expansion (not available in the sandbox); EPUB zip valid and all 37 XML parts well-formed |
| ZIP integrity (testzip) | OK (13 entries) |
| Release manifest hashes | OK (10 checked) |
| Static prompt check (rule-based, NOT live model tests) | Total prompts checked (static): 27; pass (static): 27; review: 0 |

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
See final/RELEASE_MANIFEST.sha256 for hashes of every release file in ebooks/EB007/v2/final/ (the manifest excludes itself).


## Expansion update (8 Dec 2026)
The book was expanded with Chapters 11 to 22 and Appendix C (see docs/ai-review/EB007_EXPANSION_REPORT.md). Built with the per-book copies build_eb007.py and build_extras_eb007.py; every new number comes from qa/eb007_expansion_calcs.py (assertions). Workbook unchanged; business_workbook_tests 113/113. AI-assisted, not reviewed by a lawyer, accountant or other licensed professional. Superseded earlier lines above: the author line is now printed (Author: Sharayu Gaigole.), and the imprint placeholder and tracking-sheet sentence are removed by the per-book builder.
