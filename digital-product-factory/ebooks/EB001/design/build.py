"""EB001 build: Markdown manuscript -> DOCX, EPUB, PDF, sample PDF, bonus PDF, covers, ZIP.
Run from ebooks/EB001: python3 design/build.py
"""
import glob, os, re, subprocess, zipfile, hashlib, shutil, asyncio
from pathlib import Path
DES_DIR = None

ROOT = Path(__file__).resolve().parent.parent
DES = Path(__file__).resolve().parent
MS = ROOT / "manuscript"; DES = ROOT / "design"; OUT = ROOT / "final" / "EB001"
TMP = DES / "_build"; TMP.mkdir(parents=True, exist_ok=True); OUT.mkdir(parents=True, exist_ok=True)
TITLE = "AI for Small Business Owners"; SUB = "A Practical Guide to Using AI in Everyday Business"

def strip_yaml(t):
    return re.sub(r"^---\n.*?\n---\n", "", t, count=1, flags=re.S)

front = strip_yaml((MS / "00-front-matter.md").read_text())
# Front matter first chunk ("About this book") goes before chapters; the rest is copyright.
chapters = sorted(glob.glob(str(MS / "ch*.md")))
refs = (MS / "16-references-glossary.md").read_text()
def _labels(t):
    t = re.sub(r"^\*\*(Prompt[^*]*)\*\*\s*$", lambda m: "#### " + m.group(1).rstrip(":"), t, flags=re.M)
    return re.sub(r"^(\*\*(?:When|Steps|Check|Measure):\*\*)", r"\n\1", t, flags=re.M)
body_md = front + "\n\n" + "\n\n".join(_labels(Path(c).read_text()) for c in chapters) + "\n\n" + refs
(TMP / "combined.md").write_text(body_md)
shutil.copy(TMP / "combined.md", OUT / "EB001_manuscript.md")

# ---- CSS shared by PDF / EPUB
CSS = """
:root{--ink:#1d2433;--muted:#5b6475;--accent:#1F4E79;--green:#1b7f4b;--red:#b3261e;--paper:#fff;--soft:#f3f6fa}
@page{size:A5;margin:18mm 16mm 20mm 16mm}
*{box-sizing:border-box}
body{font-family:Georgia,"Times New Roman",serif;color:var(--ink);line-height:1.55;font-size:10.5pt;background:var(--paper);margin:0}
h1{font-family:"Helvetica Neue",Arial,sans-serif;color:var(--accent);font-size:22pt;margin:0 0 14pt;border-bottom:3px solid var(--accent);padding-bottom:8pt;page-break-before:always}
h1.first{page-break-before:avoid}
h2{font-family:"Helvetica Neue",Arial,sans-serif;color:var(--accent);font-size:13pt;margin:18pt 0 6pt;page-break-after:avoid;break-after:avoid}
h3{font-family:"Helvetica Neue",Arial,sans-serif;font-size:11pt;margin:12pt 0 4pt;page-break-after:avoid;break-after:avoid}
h4{font-family:"Helvetica Neue",Arial,sans-serif;font-size:9.5pt;margin:10pt 0 3pt;color:#5b6475;page-break-after:avoid;break-after:avoid}
p{margin:0 0 7pt}
a{color:var(--accent);text-decoration:none}
pre{background:var(--soft);border-left:3px solid var(--accent);padding:8pt 10pt;font-family:Menlo,Consolas,"Courier New",monospace;font-size:8.6pt;white-space:pre-wrap;word-wrap:break-word;page-break-inside:avoid;border-radius:3px}
code{font-family:Menlo,Consolas,"Courier New",monospace;font-size:9pt;background:var(--soft);padding:0 2px}
pre code{background:none;padding:0}
table{border-collapse:collapse;width:100%;margin:8pt 0 10pt;font-size:9pt;page-break-inside:auto}
th{background:var(--accent);color:#fff;text-align:left;padding:4pt 6pt;font-family:"Helvetica Neue",Arial,sans-serif}
td{border-bottom:1px solid #d8dee8;padding:4pt 6pt;vertical-align:top}
tr{page-break-inside:avoid}
blockquote{border-left:3px solid var(--green);margin:8pt 0;padding:4pt 10pt;background:#eef7f1}
ul,ol{margin:0 0 8pt 18pt;padding:0}li{margin-bottom:3pt}
ul.task-list{list-style:none;margin-left:0}
ul.task-list li input{margin-right:6pt}
nav#TOC ul{list-style:none;margin-left:0;padding-left:0}
nav#TOC>ul>li{margin:4pt 0;font-family:"Helvetica Neue",Arial,sans-serif}
nav#TOC ul ul{margin-left:14pt;font-size:9.5pt}
.hyp{font-style:italic;color:var(--muted)}
.ref li{margin-bottom:6pt}
"""
(TMP / "book.css").write_text(CSS)

def md_to_html(md_path, html_path, title, toc=True, depth=1):
    cmd = ["pandoc", str(md_path), "-f", "gfm+smart", "-t", "html5", "-s", "--metadata", f"title={title}",
           "--css", str(TMP / "book.css"), "-o", str(html_path), "--embed-resources", "--standalone"]
    if toc:
        cmd += ["--toc", f"--toc-depth={depth}"]
    subprocess.run(cmd, check=True)
    h = html_path.read_text()
    # chapter h1s with class "first" for the first heading on each standalone page
    h = h.replace("<h1 ", "<h1 class=\"\" ", 0)
    html_path.write_text(h)
    return html_path

def cover_html(kind):
    if kind == "front":
        return f"""<!doctype html><html><head><meta charset="utf-8"><style>
html,body{{margin:0;height:100%}} body{{width:1200px;height:1800px;background:linear-gradient(160deg,#16324f 0%,#1F4E79 55%,#2c6aa0 100%);color:#fff;font-family:"Helvetica Neue",Arial,sans-serif;position:relative;overflow:hidden}}
.band{{position:absolute;left:0;right:0;height:14px;background:#7fd1a6}}
.kicker{{position:absolute;top:140px;left:110px;font-size:30px;letter-spacing:6px;opacity:.85}}
h1{{position:absolute;top:360px;left:110px;right:110px;font-size:118px;line-height:1.02;margin:0;font-weight:700}}
.sub{{position:absolute;top:900px;left:110px;right:160px;font-size:44px;line-height:1.3;opacity:.92}}
.bars{{position:absolute;bottom:260px;left:110px;display:flex;gap:18px;align-items:flex-end}}
.bars div{{width:70px;background:#7fd1a6;border-radius:6px 6px 0 0}}
.foot{{position:absolute;bottom:120px;left:110px;right:110px;font-size:34px;opacity:.9}}
</style></head><body>
<div class="band" style="top:0"></div><div class="band" style="bottom:0"></div>
<div class="kicker">PRACTICAL BUSINESS GUIDE</div>
<h1>AI for Small Business Owners</h1>
<div class="sub">A Practical Guide to Using AI in Everyday Business</div>
<div class="bars"><div style="height:120px;opacity:.5"></div><div style="height:200px;opacity:.7"></div><div style="height:280px"></div></div>
<div class="foot">Prompts · Checklists · Worksheets · Measurement</div>
</body></html>"""
    return f"""<!doctype html><html><head><meta charset="utf-8"><style>
body{{margin:0;width:1200px;height:1800px;background:#f3f6fa;color:#1d2433;font-family:Georgia,"Times New Roman",serif;position:relative;overflow:hidden}}
.wrap{{position:absolute;top:120px;left:110px;right:110px}}
h2{{font-family:"Helvetica Neue",Arial,sans-serif;color:#1F4E79;font-size:52px;margin:0 0 30px}}
p{{font-size:33px;line-height:1.5;margin:0 0 28px}}
li{{font-size:32px;line-height:1.5;margin-bottom:14px}}
.box{{border-left:8px solid #1b7f4b;background:#eef7f1;padding:26px 30px;font-size:28px;line-height:1.45;margin-top:40px}}
.fine{{position:absolute;bottom:90px;left:110px;right:110px;font-size:26px;color:#5b6475;line-height:1.4}}
</style></head><body><div class="wrap">
<h2>What this book gives you</h2>
<ul><li>A 90-day, one-process-at-a-time plan</li><li>Copy-ready prompts with input and output examples</li><li>Checklists for drafting, review and data privacy</li><li>A worksheet to measure time, errors and net benefit</li><li>Hypothetical examples clearly labelled as such</li></ul>
<div class="box">Covers tasks in marketing, sales, customer service, finance, operations, productivity and automation, with a rule for keeping a person in control of every customer-facing decision.</div>
</div>
<div class="fine">General educational guidance. Not legal, tax, accounting, financial or investment advice. Prices and tool features change; verify on vendor websites.</div>
</body></html>"""

def render_pngs():
    for kind in ("front", "back"):
        f = TMP / f"cover_{kind}.html"; f.write_text(cover_html(kind))
        subprocess.run(["node", str(DES / "render.js"), "png", str(f), str(OUT / f"EB001_cover_{kind}.png"), "1200", "1800"], check=True)
        from PIL import Image
        im = Image.open(OUT / f"EB001_cover_{kind}.png").convert("RGB")
        im.save(OUT / f"EB001_cover_{kind}.png", optimize=True)

def html_to_pdf(html_path, pdf_path, footer_title):
    subprocess.run(["node", str(DES / "render.js"), "pdf", str(html_path), str(pdf_path), footer_title], check=True)

def cover_pages_pdf():
    outs = []
    for kind in ("front", "back"):
        png = (OUT / f"EB001_cover_{kind}.png").as_uri()
        h = TMP / f"pdfcover_{kind}.html"
        h.write_text(f"""<!doctype html><html><head><meta charset="utf-8"><style>
@page{{size:148mm 210mm;margin:0}} html,body{{margin:0;padding:0}}
img{{display:block;width:148mm;height:210mm;object-fit:cover}}</style></head>
<body><img src="{png}"></body></html>""")
        pdf = TMP / f"pdfcover_{kind}.pdf"
        subprocess.run(["node", str(DES / "render.js"), "pdf", str(h), str(pdf), "plain"], check=True)
        outs.append(pdf)
    return outs

def merge_book(body_pdf, out_pdf):
    from pypdf import PdfWriter
    front, back = cover_pages_pdf()
    w = PdfWriter()
    for p in (front, body_pdf, back):
        w.append(str(p))
    w.write(str(out_pdf))

def build_pdfs():
    full_html = md_to_html(TMP / "combined.md", TMP / "full.html", TITLE, depth=1)
    html_to_pdf(full_html, TMP / "body.pdf", f"{TITLE} · Edition 1.0")
    merge_book(TMP / "body.pdf", OUT / "EB001_premium_ebook.pdf")
    # sample: front matter (about/copyright) + chapter 1 + chapter 2 opening, no references
    sample_md = TMP / "sample.md"
    parts = [strip_yaml((MS / "00-front-matter.md").read_text()), (MS / "ch01-understanding-ai.md").read_text()]
    sample_md.write_text("\n\n".join(parts) + "\n\n---\n\n*This sample is the first two sections of the book. The full book contains 15 chapters, references and a glossary.*\n")
    sh = md_to_html(sample_md, TMP / "sample.html", TITLE + " — Sample", toc=False)
    html_to_pdf(sh, OUT / "EB001_sample_preview.pdf", f"{TITLE} · Sample preview")
    # bonus prompts
    bh = md_to_html(MS / "bonus-prompts.md", TMP / "bonus.html", "Bonus Prompt Pack — EB001", toc=False)
    html_to_pdf(bh, OUT / "EB001_bonus_prompts.pdf", "EB001 Bonus Prompt Pack · Untested in production")

def build_docx_epub():
    subprocess.run(["pandoc", str(TMP / "combined.md"), "-f", "gfm+smart", "--toc", "--toc-depth=2",
                    "--metadata", f"title={TITLE}", "--metadata", f"subtitle={SUB}",
                    "-o", str(OUT / "EB001_editable_manuscript.docx")], check=True)
    subprocess.run(["pandoc", str(TMP / "combined.md"), "-f", "gfm+smart", "--toc", "--toc-depth=2",
                    "--metadata", f"title={TITLE}", "--css", str(TMP / "book.css"),
                    "--epub-cover-image", str(OUT / "EB001_cover_front.png"),
                    "--metadata", "lang=en", "-o", str(OUT / "EB001_ebook.epub")], check=True)

def package():
    z = OUT.parent / "EB001_final_package.zip"
    files = sorted(p for p in OUT.iterdir() if p.is_file() and p.name not in ("EB001_final_package.zip",))
    extra = [ROOT / "templates" / "EB001_worksheets.xlsx"]
    with zipfile.ZipFile(z, "w", zipfile.ZIP_DEFLATED) as zf:
        for f in files + extra:
            zf.write(f, arcname=f.name)
    manifest = []
    for f in files + extra:
        manifest.append(f"{hashlib.sha256(f.read_bytes()).hexdigest()}  {f.name}")
    (OUT / "RELEASE_MANIFEST.sha256").write_text("\n".join(manifest) + "\n")
    print("zip:", z, z.stat().st_size)

if __name__ == "__main__":
    import sys
    step = sys.argv[1] if len(sys.argv) > 1 else "all"
    if step in ("all", "covers"): render_pngs()
    if step in ("all", "pdf"): build_pdfs()
    if step in ("all", "docx"): build_docx_epub()
    if step in ("all", "zip"): package()
    print("done", step)
