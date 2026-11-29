"""Writes ebooks/EBxxx/v2/qa/QA_V2_REPORT.md for each business book from measured results.
usage: python3 tools/write_business_qa.py <validation-table-file>   (the table printed by the rebuild script)"""
import sys, re, glob, os
from pathlib import Path
table = Path(sys.argv[1]).read_text().splitlines()
rows = {}
for l in table:
    m = re.match(r"\| (EB\d{3}) \|", l)
    if m: rows[m.group(1)] = [c.strip() for c in l.strip().strip('|').split('|')]
for b, c in rows.items():
    static = Path(f"ebooks/{b}/v2/qa/static_prompt_check.md").read_text().strip().splitlines()[-1]
    rep = f"""# {b} V2 QA report (template edition, 29 Nov 2026)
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
- Content review by a subject specialist: not performed. Chapter text is the V1 manuscript; the V2 template adds objectives, takeaways, assignments and colour boxes only.
- Physical device review: not performed.
- Commercial title and imprint checks: not performed for this book (see series notes for children's titles only).
- Prices: not set (pending independent India and Global research).
- Author name and publishing imprint: not printed (owner decision pending).

## Files
See final/RELEASE_MANIFEST.sha256 for hashes of every file in ebooks/{b}/v2/final/.
"""
    Path(f"ebooks/{b}/v2/qa/QA_V2_REPORT.md").write_text(rep)
    print("wrote", b)
