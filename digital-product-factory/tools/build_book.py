"""Shared publishing pipeline for all EB books.
Usage: python3 tools/build_book.py EB002 [all|covers|pdf|docx|bonus|zip]
Reads ebooks/<ID>/book.json and ebooks/<ID>/manuscript/ch*.md, refs file and writes ebooks/<ID>/final/.
Source of truth is the Markdown manuscript; all other files are generated.
"""
import glob, hashlib, json, re, shutil, subprocess, sys, zipfile
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
TOOLS = Path(__file__).resolve().parent
ID = sys.argv[1]
ROOT = REPO / "ebooks" / ID
CFG = json.loads((ROOT / "book.json").read_text())
MS = ROOT / "manuscript"; OUT = ROOT / "final" / ID; TMP = ROOT / "design" / "_build"
TMP.mkdir(parents=True, exist_ok=True); OUT.mkdir(parents=True, exist_ok=True)
ACC = CFG.get("accent", "#1F4E79")
TITLE, SUB = CFG["title"], CFG["subtitle"]

def chapters():
    return sorted(glob.glob(str(MS / "ch*.md")))

def front_md():
    about = "\n\n".join(CFG["about"])
    return f"""# About this book

{about}

# Copyright and disclaimer

Copyright © 2026. All rights reserved. No part of this publication may be reproduced for resale. Personal use of the templates in this book is permitted.

Hypothetical examples are labelled as such. Named companies in examples are not real businesses. Figures are quoted from cited sources with their stated limitations (see References).

Prompts in this book were drafted for this edition. Prompts are marked **untested** unless a test record is given in the QA report. Test each prompt on your own examples before relying on it.

{CFG.get("disclaimer", "This book provides general educational guidance and is not legal, tax, accounting, financial or investment advice.")}

Trademarks belong to their owners. Mention of a tool does not imply endorsement.
"""

def keep_prompt_labels(text):
    # Prompt labels become headings so they stay on the same page as their code block.
    text = re.sub(r"^\*\*(Prompt[^*]*)\*\*\s*$", lambda m: "#### " + m.group(1).rstrip(":"), text, flags=re.M)
    # Workflow field lines (When/Steps/Check/Measure) become separate paragraphs.
    text = re.sub(r"^(\*\*(?:When|Steps|Check|Measure):\*\*)", r"\n\1", text, flags=re.M)
    return text

def combined():
    refs = (MS / "references-glossary.md").read_text()
    body = front_md() + "\n\n" + "\n\n".join(keep_prompt_labels(Path(c).read_text()) for c in chapters()) + "\n\n" + refs
    (TMP / "combined.md").write_text(body)
    shutil.copy(TMP / "combined.md", OUT / f"{ID}_manuscript.md")
    return TMP / "combined.md"

CSS = """
:root{--ink:#1d2433;--muted:#5b6475;--accent:__ACC__;--soft:#f3f6fa}
@page{size:A5;margin:18mm 16mm 20mm 16mm}
*{box-sizing:border-box}
body{font-family:Georgia,"Times New Roman",serif;color:var(--ink);line-height:1.55;font-size:10.5pt;background:#fff;margin:0}
h1{font-family:"Helvetica Neue",Arial,sans-serif;color:var(--accent);font-size:22pt;margin:0 0 14pt;border-bottom:3px solid var(--accent);padding-bottom:8pt;page-break-before:always}
h2{font-family:"Helvetica Neue",Arial,sans-serif;color:var(--accent);font-size:13pt;margin:18pt 0 6pt;page-break-after:avoid;break-after:avoid}
h3{font-family:"Helvetica Neue",Arial,sans-serif;font-size:11pt;margin:12pt 0 4pt;page-break-after:avoid;break-after:avoid}
h4{font-family:"Helvetica Neue",Arial,sans-serif;font-size:9.5pt;margin:10pt 0 3pt;color:#5b6475;page-break-after:avoid;break-after:avoid}
p{margin:0 0 7pt}
a{color:var(--accent);text-decoration:none}
pre{background:var(--soft);border-left:3px solid var(--accent);padding:8pt 10pt;font-family:Menlo,Consolas,"Courier New",monospace;font-size:8.6pt;white-space:pre-wrap;word-wrap:break-word;page-break-inside:avoid;border-radius:3px}
code{font-family:Menlo,Consolas,"Courier New",monospace;font-size:9pt;background:var(--soft);padding:0 2px}
pre code{background:none;padding:0}
table{border-collapse:collapse;width:100%;margin:8pt 0 10pt;font-size:9pt}
th{background:var(--accent);color:#fff;text-align:left;padding:4pt 6pt;font-family:"Helvetica Neue",Arial,sans-serif}
td{border-bottom:1px solid #d8dee8;padding:4pt 6pt;vertical-align:top}
tr{page-break-inside:avoid}
blockquote{border-left:3px solid #1b7f4b;margin:8pt 0;padding:4pt 10pt;background:#eef7f1}
ul,ol{margin:0 0 8pt 18pt;padding:0}li{margin-bottom:3pt}
nav#TOC ul{list-style:none;margin-left:0;padding-left:0}
nav#TOC>ul>li{margin:4pt 0;font-family:"Helvetica Neue",Arial,sans-serif}
"""

def css_file():
    p = TMP / "book.css"; p.write_text(CSS.replace("__ACC__", ACC)); return p

def md_to_html(md, html, title, toc=True, depth=1):
    cmd = ["pandoc", str(md), "-f", "gfm+smart", "-t", "html5", "-s", "--metadata", f"title={title}",
           "--css", str(css_file()), "-o", str(html), "--embed-resources", "--standalone"]
    if toc: cmd += ["--toc", f"--toc-depth={depth}"]
    subprocess.run(cmd, check=True); return html

def node_render(mode, inp, outp, a="", b=""):
    subprocess.run(["node", str(TOOLS / "render.js"), mode, str(inp), str(outp), a, b], check=True)

def cover_html(kind):
    if kind == "front":
        return f"""<!doctype html><html><head><meta charset="utf-8"><style>
html,body{{margin:0;height:100%}} body{{width:1200px;height:1800px;background:linear-gradient(160deg,#16324f 0%,{ACC} 60%,#2c6aa0 100%);color:#fff;font-family:"Helvetica Neue",Arial,sans-serif;position:relative;overflow:hidden}}
.band{{position:absolute;left:0;right:0;height:14px;background:#7fd1a6}}
.kicker{{position:absolute;top:140px;left:110px;font-size:30px;letter-spacing:6px;opacity:.85}}
h1{{position:absolute;top:360px;left:110px;right:110px;font-size:{CFG.get('cover_title_px',112)}px;line-height:1.02;margin:0;font-weight:700}}
.sub{{position:absolute;top:{CFG.get('cover_sub_top',900)}px;left:110px;right:160px;font-size:44px;line-height:1.3;opacity:.92}}
.bars{{position:absolute;bottom:260px;left:110px;display:flex;gap:18px;align-items:flex-end}}
.bars div{{width:70px;background:#7fd1a6;border-radius:6px 6px 0 0}}
.foot{{position:absolute;bottom:120px;left:110px;right:110px;font-size:34px;opacity:.9}}
</style></head><body>
<div class="band" style="top:0"></div><div class="band" style="bottom:0"></div>
<div class="kicker">{CFG.get('kicker','PRACTICAL BUSINESS GUIDE')}</div>
<h1>{TITLE}</h1>
<div class="sub">{SUB}</div>
<div class="bars"><div style="height:120px;opacity:.5"></div><div style="height:200px;opacity:.7"></div><div style="height:280px"></div></div>
<div class="foot">{CFG.get('cover_foot','Prompts · Checklists · Worksheets · Measurement')}</div>
</body></html>"""
    bullets = "".join(f"<li>{b}</li>" for b in CFG["cover_bullets"])
    return f"""<!doctype html><html><head><meta charset="utf-8"><style>
body{{margin:0;width:1200px;height:1800px;background:#f3f6fa;color:#1d2433;font-family:Georgia,"Times New Roman",serif;position:relative;overflow:hidden}}
.wrap{{position:absolute;top:120px;left:110px;right:110px}}
h2{{font-family:"Helvetica Neue",Arial,sans-serif;color:{ACC};font-size:52px;margin:0 0 30px}}
li{{font-size:32px;line-height:1.5;margin-bottom:14px}}
.box{{border-left:8px solid #1b7f4b;background:#eef7f1;padding:26px 30px;font-size:28px;line-height:1.45;margin-top:40px}}
.fine{{position:absolute;bottom:90px;left:110px;right:110px;font-size:26px;color:#5b6475;line-height:1.4}}
</style></head><body><div class="wrap">
<h2>What this book gives you</h2><ul>{bullets}</ul>
<div class="box">{CFG['cover_box']}</div></div>
<div class="fine">{CFG.get('cover_fine','General educational guidance. Not legal, tax, accounting, financial or investment advice. Prices and tool features change; verify on vendor websites.')}</div>
</body></html>"""

def covers():
    for kind in ("front", "back"):
        f = TMP / f"cover_{kind}.html"; f.write_text(cover_html(kind))
        node_render("png", f, OUT / f"{ID}_cover_{kind}.png", "1200", "1800")
    from PIL import Image
    for kind in ("front", "back"):
        p = OUT / f"{ID}_cover_{kind}.png"; Image.open(p).convert("RGB").save(p, optimize=True)

def cover_pdf_pages():
    outs = []
    for kind in ("front", "back"):
        png = (OUT / f"{ID}_cover_{kind}.png").as_uri()
        h = TMP / f"pdfcover_{kind}.html"
        h.write_text(f"""<!doctype html><html><head><meta charset="utf-8"><style>
@page{{size:148mm 210mm;margin:0}} html,body{{margin:0;padding:0}}
img{{display:block;width:148mm;height:210mm;object-fit:cover}}</style></head><body><img src="{png}"></body></html>""")
        pdf = TMP / f"pdfcover_{kind}.pdf"; node_render("pdf", h, pdf, "plain"); outs.append(pdf)
    return outs

def pdfs():
    from pypdf import PdfWriter
    comb = combined()
    h = md_to_html(comb, TMP / "full.html", TITLE, depth=1)
    body = TMP / "body.pdf"; node_render("pdf", h, body, f"{TITLE} · Edition 1.0")
    front, back = cover_pdf_pages()
    w = PdfWriter()
    for p in (front, body, back): w.append(str(p))
    w.write(str(OUT / f"{ID}_premium_ebook.pdf"))
    # sample: about + first two chapters
    chs = chapters()[:2]
    sample = TMP / "sample.md"
    sample.write_text(front_md() + "\n\n" + "\n\n".join(Path(c).read_text() for c in chs) +
                      f"\n\n---\n\n*This is a sample of {TITLE}. The full book contains all chapters, references and a glossary.*\n")
    sh = md_to_html(sample, TMP / "sample.html", TITLE + " — Sample", toc=False)
    node_render("pdf", sh, OUT / f"{ID}_sample_preview.pdf", f"{TITLE} · Sample preview")
    # bonus prompts: extracted from the manuscript (every block introduced by a line starting "**Prompt")
    bonus = extract_prompts()
    bh = md_to_html(bonus, TMP / "bonus.html", f"Bonus Prompt Pack — {TITLE}", toc=False)
    node_render("pdf", bh, OUT / f"{ID}_bonus_prompts.pdf", f"{TITLE} · Bonus prompts · Untested unless marked")

def extract_prompts():
    out = [f"# Bonus Prompt Pack: {TITLE}", "",
           "Prompts from this book, reproduced for copying. Each prompt is **untested** unless the QA report records a test."]
    n = 0
    for c in chapters():
        lines = Path(c).read_text().split("\n")
        i = 0; heading = Path(c).stem
        while i < len(lines):
            if lines[i].startswith("#"):
                heading = lines[i].lstrip("#").strip()
            if lines[i].startswith("**Prompt"):
                title = heading
                j = i + 1
                while j < len(lines) and not lines[j].startswith("```"): j += 1
                k = j + 1
                block = []
                while k < len(lines) and not lines[k].startswith("```"):
                    block.append(lines[k]); k += 1
                n += 1
                out += ["", f"## P{n:02d} {title}", "```"] + block + ["```"]
                i = k
            i += 1
    p = TMP / "bonus.md"; p.write_text("\n".join(out) + "\n"); print("prompts extracted:", n)
    return p

def docx_epub():
    comb = TMP / "combined.md"
    subprocess.run(["pandoc", str(comb), "-f", "gfm+smart", "--toc", "--toc-depth=2", "--metadata", f"title={TITLE}",
                    "--metadata", f"subtitle={SUB}", "-o", str(OUT / f"{ID}_editable_manuscript.docx")], check=True)
    subprocess.run(["pandoc", str(comb), "-f", "gfm+smart", "--toc", "--toc-depth=2", "--metadata", f"title={TITLE}",
                    "--metadata", "lang=en", "--css", str(css_file()), "--epub-cover-image", str(OUT / f"{ID}_cover_front.png"),
                    "-o", str(OUT / f"{ID}_ebook.epub")], check=True)

def templates():
    src = ROOT / "templates"
    if (src / "build_templates.py").exists():
        subprocess.run(["python3", str(src / "build_templates.py")], check=True)
    for x in src.glob("*.xlsx"):
        shutil.copy(x, OUT / x.name)

def package():
    z = OUT.parent / f"{ID}_final_package.zip"
    files = sorted(p for p in OUT.iterdir() if p.is_file() and p.suffix != ".zip")
    with zipfile.ZipFile(z, "w", zipfile.ZIP_DEFLATED) as zf:
        for f in files: zf.write(f, arcname=f.name)
    lines = [f"{hashlib.sha256(f.read_bytes()).hexdigest()}  {f.name}" for f in files]
    (OUT / "RELEASE_MANIFEST.sha256").write_text("\n".join(lines) + "\n")
    print("zip", z.name, z.stat().st_size)

if __name__ == "__main__":
    step = sys.argv[2] if len(sys.argv) > 2 else "all"
    if step in ("all", "covers"): covers()
    if step in ("all", "pdf"): pdfs()
    if step in ("all", "docx"): docx_epub()
    if step in ("all", "templates"): templates()
    if step in ("all", "zip"): package()
    print("done", ID, step)
