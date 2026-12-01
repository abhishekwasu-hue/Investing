"""Per-page ledger for each premium PDF (reviewer decision Q31, 1 Dec 2026).
For every page: number, size in mm, word count, image presence, content type, included in the
substantive count (owner definition) or not, the reason, and the chapter or appendix anchor.
Extraction is screening only; the visual-review column is filled only after a person or a rendered
check has looked at the page. usage: python3 tools/page_ledger.py"""
import glob, hashlib, re
from pypdf import PdfReader
EXCL = {"contents": "contents", "copyright and disclaimer": "front matter", "about this edition": "front matter",
        "how to read the colour system": "front matter"}
def classify(b):
    """Returns (pdf_path, sha256, page_count, rows, included) using the owner page definition."""
    f = glob.glob(f"ebooks/{b}/v2/final/*Premium*Ebook.pdf")[0]
    sha = hashlib.sha256(open(f, "rb").read()).hexdigest()
    r = PdfReader(f); n = len(r.pages); anchor = "front matter"; in_back = False; rows = []; inc = 0
    for i, p in enumerate(r.pages, 1):
        t = p.extract_text() or ""; low = t.lower()[:250]
        w_mm = round(float(p.mediabox.width) * 25.4 / 72, 1); h_mm = round(float(p.mediabox.height) * 25.4 / 72, 1)
        words = len(t.split()); img = len(p.images) > 0
        m = re.search(r"(Chapter \d+|Appendix [A-Z:]+[^\n]{0,30})", t[:300])
        if m and i > 2: anchor = m.group(1).replace("", ":").strip()
        if i > n / 2 and (re.match(r"\s*(references|glossary)", t.strip().lower()) or "references\naccessed" in low): in_back = True
        if i == 1 or i == n: kind, ok, why = "cover", "no", "cover excluded"
        elif in_back: kind, ok, why = "references/glossary", "no", "back matter excluded"
        elif any(k in low for k in EXCL): kind = next(v for k, v in EXCL.items() if k in low); ok, why = "no", f"{kind} excluded"
        elif words < 45 and not img: kind, ok, why = "near-blank", "no", "fewer than 45 words and no image"
        else: kind, ok, why = "body", "yes", ("text page" if words >= 120 else "diagram, table, box or short section page")
        if ok == "yes": inc += 1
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
