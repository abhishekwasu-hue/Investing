"""Substantive page audit for EB001-EB010 premium PDFs.
Owner definition (gate): rendered A5 pages excluding covers (first and last page), blank or near-blank pages
(fewer than 45 words and no image), table-of-contents pages, and reference/glossary pages.
Strict measure (reported alongside): pages from the owner measure that also carry at least 120 words of text.
Front matter (about, copyright) is excluded from both, to be conservative.
usage: python3 tools/page_audit.py [out.md]"""
import glob, sys, re
from pypdf import PdfReader
EXCL = ("contents", "references", "glossary", "copyright and disclaimer", "about this edition", "how to read the colour system")
rows = []
for b in [f"EB{n:03d}" for n in range(1, 11)]:
    f = glob.glob(f"ebooks/{b}/v2/final/*Premium*Ebook.pdf")[0]
    r = PdfReader(f); n = len(r.pages); owner = strict = 0
    in_back = False
    for i, p in enumerate(r.pages, 1):
        if i == 1 or i == n: continue
        t = p.extract_text() or ""; low = t.lower()[:250]
        if i > n / 2 and (re.search(r"^\s*(references|glossary)", t.strip().lower()) or "references\naccessed" in low): in_back = True
        if any(k in low for k in EXCL) or in_back: continue
        words = len(t.split()); has_img = len(p.images) > 0 or "/XObject" in str(p.get("/Resources", {}))
        if words < 45 and not has_img: continue
        owner += 1
        if words >= 120: strict += 1
    rows.append((b, n, owner, strict))
out = ["| Book | Rendered pages | Substantive (owner definition) | Strict (≥120 words) | Gate (≥100, owner definition) |", "|---|---|---|---|---|"]
for b, n, o, s in rows: out.append(f"| {b} | {n} | {o} | {s} | {'PASS' if o >= 100 else f'FAIL (short by {100-o})'} |")
txt = "\n".join(out)
print(txt)
if len(sys.argv) > 1:
    open(sys.argv[1], "w").write("# Substantive page audit (tools/page_audit.py)\n\n" + __doc__.split("usage")[0] + "\n" + txt + "\n")
