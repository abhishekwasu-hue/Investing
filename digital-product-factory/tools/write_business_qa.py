"""Writes ebooks/EBxxx/v2/qa/QA_V2_REPORT.md for each business book from measured results.
usage: python3 tools/write_business_qa.py <validation-table-file>   (the table printed by the rebuild script)"""
import sys, re, glob, os
NOTE = {
    'EB005': '\nPagination: the earlier drop from 54 to 36 pages was caused by unwrapped inline code forcing Chromium shrink-to-fit (body text 6.8 pt). Fixed in the shared theme; body text measured 10.2 pt on 29 Nov 2026 (55 pages).\n',
    'EB006': '\nFinance specialist gate (external approval, separate): no accountant has reviewed the reconciliation or aging method. Specialist package: ebooks/EB006/qa/SPECIALIST_REVIEW_PACKAGE_2026-11-29.md (not an approval).\n',
    'EB007': '\nReorder policy: order-up-to rule documented in ebooks/EB007/qa/REORDER_POLICY_RESEARCH_2026-11-29.md. The owner must confirm the order cycle and safety stock per item.\n',
    'EB010': '\nLegal and tax gate (external approval, separate): no tax or legal reviewer has checked the GST, invoice, privacy or disclaimer text. Package: ebooks/EB010/qa/SPECIALIST_REVIEW_PACKAGE_2026-11-29.md (not an approval).\n',
}
from pathlib import Path
table = Path(sys.argv[1]).read_text().splitlines()
rows = {}
for l in table:
    m = re.match(r"\| (EB\d{3}) \|", l)
    if m: rows[m.group(1)] = [c.strip() for c in l.strip().strip('|').split('|')]
for b, c in rows.items():
    static = Path(f"ebooks/{b}/v2/qa/static_prompt_check.md").read_text().strip().splitlines()[-1]
    rep = f"""# {b} V2 QA report (template edition, 29 Nov 2026)

Reviews addressed: BUSINESS_V2_TUTORIAL_REVIEW, BUSINESS_FIXTURE_FOLLOWUP, FINAL_GATE_EVIDENCE_REVIEW (see reviews/).\nFact-check register (claim level, INCOMPLETE): ebooks/{b}/qa/FACT_CHECK_REGISTER_2026-11-29.md.\n Corrections: tutorial rewritten against the packaged worksheet cells with synthetic fixtures; workbook guards for zero, blank and boundary inputs; unverified vendor statements removed.
{NOTE.get(b, '')}
Status: build complete from the validated business template; NOT approved for sale or publication. Owner approval and human editorial review pending.

## Measured results
| Check | Result |
|---|---|
| PDF pages | {c[1]} |
| Words (PDF text) | {c[2]} |
| 'undefined' text in PDF | {c[3]} |
| Orphaned labels (rule-based, end of page) | {c[4]} |
| Stray ':::' artefacts in PDF text | {c[5]} |
| EPUBCheck 5.4.0 | {c[6]} |
| ZIP integrity (testzip) | {c[7]} |
| Release manifest hashes | {c[8]} |
| Static prompt check (rule-based, NOT live model tests) | {static} |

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
See final/RELEASE_MANIFEST.sha256 for hashes of every release file in ebooks/{b}/v2/final/ (the manifest excludes itself).
"""
    Path(f"ebooks/{b}/v2/qa/QA_V2_REPORT.md").write_text(rep)
    print("wrote", b)
