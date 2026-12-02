"""Writes ebooks/EBxxx/v2/qa/QA_V2_REPORT.md for each business book from measured results.
usage: python3 tools/write_business_qa.py <validation-table-file>   (the table printed by the rebuild script)"""
import sys, re, glob, os, hashlib, datetime
TODAY = datetime.date.today().isoformat()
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
    _pdf = glob.glob(f"ebooks/{b}/v2/final/{b}_V2_Premium_Ebook.pdf")[0]
    PDF_NAME = os.path.basename(_pdf); PDF_SHA = hashlib.sha256(open(_pdf, "rb").read()).hexdigest()
    static = Path(f"ebooks/{b}/v2/qa/static_prompt_check.md").read_text().strip().splitlines()[-1]
    rep = f"""# {b} V2 QA report (regenerated {TODAY} from the current build)

PDF checked: {PDF_NAME} · SHA-256 {PDF_SHA}
Test dates: validation table and EPUBCheck as recorded in ebooks/business_v2_validation_2026-11-29.md (latest run {TODAY}); workbook fixtures in ebooks/business_workbook_fixture_results_2026-11-29.md; page gate in ebooks/PAGE_AUDIT_2026-12-01.md.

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
- Page-by-page visual review at readable size: not complete. Short pages were adjudicated visually (ebooks/SHORT_PAGE_ADJUDICATION_2026-12-01.json); every page has not been reviewed (QUESTIONS Q37).
- Live prompt tests: no model endpoint available.
- Content review by a subject specialist: not performed. The text is the V2 expanded edition (chapters deepened and new chapters added for the 100-page minimum; see STATUS.md). Each chapter has objectives, takeaways, an assignment and colour boxes; appendices give visual guides, a tutorial and hypothetical case studies.
- Live tests of any AI prompt in the tutorial: not run (no model access; no credential requested).
- Tutorial spreadsheet tests: LibreOffice recalculation of the packaged template with synthetic inputs (ebooks/business_workbook_fixture_results_2026-11-29.md). Excel and Google Sheets were not tested directly.
- Vendor claims: only text verified in this review is stated. Google Sheets IF, COUNTIF, ARRAYFORMULA and ABS are confirmed on Google's function list; other functions were not confirmed there.
- Physical device review: not performed.
- Title: adopted by the owner on 2 Dec 2026 from the dated competitor research (ebooks/TITLE_RESEARCH_2026-12-02.md); exact-match store checks are done at upload.
- Prices: the owner set the INR price for the ten-book set (list ₹2,000; ₹499 after discount), 1 Dec 2026. USD price for the set: $29.99 list, $9.99 offer (owner, 2 Dec 2026). Per-book prices are not set.
- Author: Sharayu Gaigole, printed in the front matter (owner decision, 1 Dec 2026). Copyright © 2026 Sharayu Gaigole; published by the author (owner, 2 Dec 2026). Publication: authorised by the owner on 2 Dec 2026; upload needs the owner's store accounts.

## Files
See final/RELEASE_MANIFEST.sha256 for hashes of every release file in ebooks/{b}/v2/final/ (the manifest excludes itself).
"""
    Path(f"ebooks/{b}/v2/qa/QA_V2_REPORT.md").write_text(rep)
    print("wrote", b)
