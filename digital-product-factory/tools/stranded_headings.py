"""Lists pages where a chapter or appendix heading sits at the bottom of a page with no body text after it.
usage: python3 tools/stranded_headings.py EB002 [EB003 ...]"""
import glob, re, sys
from pypdf import PdfReader
for b in sys.argv[1:]:
    f = glob.glob(f"ebooks/{b}/v2/final/*Premium*Ebook.pdf")[0]
    T = [(p.extract_text() or "") for p in PdfReader(f).pages]
    out = []
    for i, t in enumerate(T, 1):
        if i <= 3: continue
        lines = [l for l in t.splitlines() if l.strip()]
        for k, l in enumerate(lines):
            if re.match(r"^(Chapter \d+\s*[:]|Appendix[: ]|Appendix [A-Z]\s*[:])", l):
                body = [x for x in lines[k + 1:] if not re.match(r"^(PART|.*Version 2\.\d|\d+$)", x.strip())]
                if len(body) <= 2: out.append(i)
    print(b, "pages", len(T), "stranded headings:", out or "none")
