"""Per-page ledger for each premium PDF (reviewer decision Q31, 1 Dec 2026).
For every page: number, size in mm, word count, image presence, content type, included in the
substantive count (owner definition) or not, the reason, and the chapter or appendix anchor.
Extraction is screening only; the visual-review column is filled only after a person or a rendered
check has looked at the page. usage: python3 tools/page_ledger.py"""
import glob, hashlib, re
from pypdf import PdfReader
HEAD = re.compile(r"^(Chapter \d+\s*[:\ue092]|Appendix [A-Z]\s*[:\ue092]|Appendix: )", re.M)

import json, os
ADJ_FILE = "ebooks/SHORT_PAGE_ADJUDICATION_2026-12-01.json"
def _adj(b, sha):
    """Visual adjudication of short pages, applied only when the PDF hash matches the reviewed file."""
    if not os.path.exists(ADJ_FILE): return None
    a = json.load(open(ADJ_FILE)).get(b)
    return a if a and a.get("sha256") == sha else None

def classify(b):
    """Returns (pdf_path, sha256, page_count, rows, included).
    Owner definition, with these rules (revised 1 Dec 2026 after review 0fd2782):
    - anchors change only on a chapter or appendix HEADING line (start of line, followed by a colon),
      so cross-references such as "(Chapter 7)" do not move the anchor;
    - every page before the first chapter heading is front matter and excluded (contents pages, which list three or
      or more chapter headings, are never taken as the first chapter heading);
    - back matter (references, glossary) is excluded: a page that starts with it is excluded, and when the
      heading appears mid-page, that page is classified normally and every later page is excluded;
    - pages with fewer than 45 words and no image are near-blank and excluded;
    - pages with 45-119 words are included provisionally and flagged for visual adjudication;
    - pages with 120 or more words are included as text pages."""
    f = glob.glob(f"ebooks/{b}/v2/final/*Premium*Ebook.pdf")[0]
    sha = hashlib.sha256(open(f, "rb").read()).hexdigest()
    r = PdfReader(f); n = len(r.pages); anchor = None; in_back = False; rows = []; inc = 0
    for i, p in enumerate(r.pages, 1):
        t = p.extract_text() or ""; low = t.lower()[:250]
        w_mm = round(float(p.mediabox.width) * 25.4 / 72, 1); h_mm = round(float(p.mediabox.height) * 25.4 / 72, 1)
        words = len(t.split()); img = len(p.images) > 0
        heads = HEAD.findall(t)
        toc_page = anchor is None and len(heads) >= 3   # contents page lists several chapter headings: not a chapter start
        if heads and i > 2 and not toc_page:
            m = [x for x in HEAD.finditer(t)][-1]
            line = t[m.start():].split("\n")[0]
            anchor = line.replace("\ue092", ":").strip()[:60]
        back_heading_here = i > n / 2 and bool(re.search(r"^(References|Glossary)\s*$", t, re.M))
        if i > n / 2 and re.match(r"\s*(references|glossary)", t.strip().lower()): in_back = True
        if i == 1 or i == n: kind, ok, why = "cover", "no", "cover excluded"
        elif in_back: kind, ok, why = "references/glossary", "no", "back matter excluded"
        elif anchor is None: kind, ok, why = "front matter", "no", "before the first chapter heading"
        elif words < 45 and not img: kind, ok, why = "near-blank", "no", "fewer than 45 words and no image"
        elif words < 120:
            a = _adj(b, sha)
            if a and i in a["exclude"]: kind, ok, why = "short page", "no", "visual review: too little content to count"
            elif a and i in a["confirmed"]: kind, ok, why = "body", "yes", "short page: confirmed substantive by visual review"
            else: kind, ok, why = "body", "yes", "short page: provisional, visual adjudication pending"
        else: kind, ok, why = "body", "yes", "text page"
        if ok == "yes": inc += 1
        if back_heading_here: in_back = True
        rows.append(f"| {i} | {w_mm}×{h_mm} | {words} | {'yes' if img else 'no'} | {kind} | {ok} | {why} | {anchor if kind=='body' else ''} | pending |")
    return f, sha, n, rows, inc

def strict_count(b):
    f = glob.glob(f"ebooks/{b}/v2/final/*Premium*Ebook.pdf")[0]
    _, _, n, rows, _ = classify(b)
    return sum(1 for r in rows if "| yes | text page |" in r)

if __name__ == "__main__":
  for b in [f"EB{n:03d}" for n in range(1, 11)]:
    f, sha, n, rows, inc = classify(b)
    out = f"ebooks/{b}/v2/qa/PAGE_LEDGER_2026-12-01.md" if b == "EB001" else f"ebooks/{b}/qa/PAGE_LEDGER_2026-12-01.md"
    open(out, "w").write(f"# {b} page ledger (1 Dec 2026)\n\nPDF: {f.split('/')[-1]} · SHA-256 {sha}\nPages: {n} · Included (owner definition): {inc}\n\n"
        "Extraction screening only. 'Visual review' records a readable-size check of the rendered page; 'pending' means not yet done.\n\n"
        "| Page | Size (mm) | Words | Image | Type | Included | Reason | Anchor | Visual review |\n|---|---|---|---|---|---|---|---|---|\n" + "\n".join(rows) + "\n")
    print(b, n, inc)
