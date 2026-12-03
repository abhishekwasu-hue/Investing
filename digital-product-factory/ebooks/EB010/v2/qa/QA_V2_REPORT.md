# EB010 V2 QA report (template edition, 29 Nov 2026)

Reviews addressed: BUSINESS_V2_TUTORIAL_REVIEW, BUSINESS_FIXTURE_FOLLOWUP, FINAL_GATE_EVIDENCE_REVIEW (see reviews/).
Fact-check register (claim level, INCOMPLETE): ebooks/EB010/qa/FACT_CHECK_REGISTER_2026-11-29.md.
 Corrections: tutorial rewritten against the packaged worksheet cells with synthetic fixtures; workbook guards for zero, blank and boundary inputs; unverified vendor statements removed.

Legal and tax gate (external approval, separate): no tax or legal reviewer has checked the GST, invoice, privacy or disclaimer text. Package: ebooks/EB010/qa/SPECIALIST_REVIEW_PACKAGE_2026-11-29.md (not an approval).

AI-review fixes F1-F13 applied 2 Dec 2026 (see digital-marketplace/docs/ai-review/EB010_FIXES_APPLIED.md); rebuilt with ebooks/EB010/build_eb010.py. This is an AI review, not a lawyer or accountant review.

Status: build complete from the validated business template; NOT approved for sale or publication. Owner approval and human editorial review pending.

## Measured results
| Check | Result |
|---|---|
| PDF pages | 144 after the expansion (was 49). 1 front cover, 1 back cover, 2 TOC pages, 2 front-matter pages, 2 reference/glossary pages; 136 substantive pages (134 if the two-page diagram appendix is also excluded). Was 42 on the same method. See digital-marketplace/docs/ai-review/EB010_EXPANSION_REPORT.md |
| Words (PDF text) | 28643 (after the expansion; was 8634) |
| 'undefined' text in PDF | False |
| Orphaned labels (rule-based, end of page) | 0 |
| Stray ':::' artefacts in PDF text | 0 |
| EPUBCheck | NOT re-run after the 2 Dec 2026 fixes (no EPUBCheck jar available offline; running a downloaded jar was refused by the environment). Earlier build: 0 errors/0 warnings (EPUBCheck 5.4.0). Structural check after fixes: zip OK, all 30 XML/XHTML/SVG entries well-formed. |
| ZIP integrity (testzip) | OK (13 entries; only the guarded V2 worksheet is packaged) |
| Release manifest hashes | OK (10 checked, sha256sum -c) |
| Static prompt check (rule-based, NOT live model tests) | Static check was run on the original 9 prompts only; the expansion adds 12 more prompts (21 in the prompt library), which were NOT re-run through the static check |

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
See final/RELEASE_MANIFEST.sha256 for hashes of every release file in ebooks/EB010/v2/final/ (the manifest excludes itself).
