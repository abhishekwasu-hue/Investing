"""Substantive page audit for EB001-EB010 premium PDFs, using the same page classification as
tools/page_ledger.py (owner definition: excludes covers, everything before the first chapter heading,
references/glossary and near-blank pages; short pages count provisionally pending visual adjudication). Strict count = included pages with >=120 words.
usage: python3 tools/page_audit.py [out.md]"""
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from page_ledger import classify
out = ["| Book | Rendered pages | Substantive (owner definition) | Short pages still pending visual adjudication | Strict (≥120 words) | Gate (≥100) |", "|---|---|---|---|---|---|"]
for b in [f"EB{n:03d}" for n in range(1, 11)]:
    f, sha, n, rows, inc = classify(b)
    strict = sum(1 for r in rows if "| yes | text page |" in r); prov = sum(1 for r in rows if "provisional" in r)
    out.append(f"| {b} | {n} | {inc} | {prov} | {strict} | {('PASS' if prov == 0 else 'PASS (provisional)') if inc >= 100 else f'FAIL (short by {100-inc})'} |")
txt = "\n".join(out); print(txt)
if len(sys.argv) > 1:
    open(sys.argv[1], "w").write("# Substantive page audit (tools/page_audit.py)\n\n" + __doc__.split("usage")[0] + "\nPer-page detail: ebooks/EBxxx/qa/PAGE_LEDGER_2026-12-01.md.\n\n" + txt + "\n")
