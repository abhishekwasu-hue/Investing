"""EB001 V2.0 publishing pipeline (also the gold-standard template for later books).
Source: ebooks/EB001/v2/manuscript (plain Markdown). Design: v2/design/theme.css. Diagrams: v2/diagrams/*.svg.
Usage: python3 tools/build_v2.py [all|pdf|epub|docx|covers|zip]
Chapter enrichment (objectives, takeaways, assignments, figure placement) is read from v2/chapter_extras.json.
Colour boxes are generated from plain section headings, so the Markdown stays readable in every format.
"""
import glob, hashlib, json, re, shutil, subprocess, sys, zipfile
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
V2 = REPO / "ebooks" / "EB001" / "v2"
MS = V2 / "manuscript"; DIAG = V2 / "diagrams"; DES = V2 / "design"
OUT = V2 / "final"; TMP = V2 / "design" / "_build"
TMP.mkdir(parents=True, exist_ok=True); OUT.mkdir(parents=True, exist_ok=True)
EXTRAS = json.loads((V2 / "chapter_extras.json").read_text())
TITLE = "Using AI in Your Small Business"; SUB = "A Practical Guide to Choosing Tools, Writing Prompts, Protecting Data and Measuring Results"
PREFIX = "EB001_V2"
NAMES = {
 "pdf": "Premium_Multicolour_Ebook.pdf", "epub": "Ebook.epub", "docx": "Editable_Manuscript.docx", "md": "Manuscript.md",
 "front": "Front_Cover.png", "back": "Back_Cover.png", "sample": "Sample_Preview.pdf", "prompts": "AI_Prompt_Library.pdf",
 "workbook": "Business_Workbook.pdf", "xlsx": "Editable_Business_Toolkit.xlsx", "planner": "90_Day_Implementation_Planner.pdf",
 "zip": "Complete_Product_Package.zip",
}
def out(key): return OUT / f"{PREFIX}_{NAMES[key]}"

# ---------- Markdown enrichment ----------
PART_CLASS = {"I": "part-royal", "II": "part-emerald", "III": "part-orange", "IV": "part-navy"}
def box(kind, title, body):
    return f"::: {{.{kind}}}\n::: {{.box-title}}\n{title}\n:::\n\n{body.strip()}\n:::\n"

def convert_sections(text):
    """Turn known section headings into colour boxes, and prompt labels into purple prompt boxes."""
    lines = text.split("\n"); out_lines = []; i = 0
    while i < len(lines):
        ln = lines[i]
        if ln.startswith("**Prompt (untested in this environment):**"):
            j = i + 1
            while j < len(lines) and not lines[j].startswith("```"): j += 1
            k = j + 1; block = []
            while k < len(lines) and not lines[k].startswith("```"): block.append(lines[k]); k += 1
            code = "\n".join(["```"] + block + ["```"])
            out_lines += ["::: {.prompt}", "::: {.box-title}", "Copy-ready prompt — untested in this environment", ":::", "", code, ":::", ""]
            i = k + 1; continue
        m = re.match(r"^## (.*)$", ln)
        if m and re.match(r"^(Checklist|Common mistakes|Hypothetical example|Worked example|Checklist:)", m.group(1)):
            title = m.group(1); kind = "checklist" if title.startswith("Checklist") else ("warning" if title.startswith("Common") else "example")
            label = {"checklist": "Implementation checklist", "warning": "Warning: common mistakes", "example": "Practical example (hypothetical)"}[kind]
            j = i + 1; body = []
            while j < len(lines) and not lines[j].startswith("## ") and not lines[j].startswith("# "):
                body.append(lines[j]); j += 1
            out_lines += [f"::: {{.{kind}}}", f"::: {{.box-title}}\n{label}\n:::", ""] + body + [":::", ""]
            i = j; continue
        out_lines.append(ln); i += 1
    return "\n".join(out_lines)

def enrich_chapter(num, text):
    ex = EXTRAS[str(num)]; part = EXTRAS["part"][str(num)]
    lines = text.split("\n")
    # chapter heading and tag
    h1 = next(k for k, l in enumerate(lines) if l.startswith("# "))
    title = lines[h1][2:]
    tag = f"PART {part} · CHAPTER {num}"
    obj = box("objectives", "Learning objectives", "\n".join(f"- {o}" for o in ex["objectives"]))
    head = [f"::: {{.{PART_CLASS[part]}}}", lines[h1], "", f"::: {{.chapter-tag}}\n{tag}\n:::", "", obj]
    body = lines[h1 + 1:]
    text = convert_sections("\n".join(body))
    # figures placed after a named heading
    for key in ("figure", "figure2"):
        if key in ex:
            f = ex[key]; svgpath = (DIAG / f"{f['svg']}.svg").resolve()
            pat = re.compile(r"^## " + re.escape(f["after"]) + r"\s*$", re.M)
            fig = f"\n![{f['caption']}]({svgpath})\n"
            new, n = pat.subn(lambda m: m.group(0) + "\n" + fig, text, count=1)
            if n == 0: raise SystemExit(f"figure anchor not found in chapter {num}: {f['after']}")
            text = new
    tail = box("takeaway", "Key takeaways", "\n".join(f"- {t}" for t in ex["takeaways"]))
    tail += "\n" + box("assignment", "Practical assignment", ex["assignment"])
    # takeaways and assignment travel together, so the assignment never sits alone on a page
    return "\n".join(head) + "\n" + text.rstrip() + "\n\n::: {.endmatter}\n" + tail + ":::\n:::\n"

def chapter_files():
    return sorted(glob.glob(str(MS / "ch[0-9][0-9]-*.md")))

def front_md():
    return f"""# About this edition

This is the Version 2.1 premium edition of *{TITLE}*. It is written for owners and managers of small businesses who want to use AI in everyday work: replies, drafts, sorting, summaries, bookkeeping support and simple automation.

Version 2.1 adds learning objectives, takeaways and assignments to every chapter; visual learning diagrams; practical tutorials for common tools (Appendix A); hypothetical case studies (Appendix B); and team adoption with AI error handling (Appendix C). The organised prompt library, the printable business workbook, the 90-day planner and the editable toolkit are companion files in the same package.

## How to read the colour system

::: {{.objectives}}
::: {{.box-title}}
Learning objectives
:::

Gold: what you will be able to do by the end of the chapter.
:::

::: {{.takeaway}}
::: {{.box-title}}
Key takeaways
:::

Green: the points to keep. Green examples show practical outcomes.
:::

::: {{.prompt}}
::: {{.box-title}}
Prompt
:::

Purple: copy-ready AI prompts. Each is marked tested or untested.
:::

::: {{.tip}}
::: {{.box-title}}
Tip
:::

Orange: implementation guidance and practical tips.
:::

::: {{.warning}}
::: {{.box-title}}
Warning
:::

Red: risks, warnings and common mistakes.
:::

## Testing status of this edition

Prompts in this edition have **not** been run against live AI services by the author. Each prompt is marked untested in the book and in the prompt library. Record your own test results with the Prompt Testing Tracker in the toolkit.

## Hypothetical examples

Names of people and businesses in examples are fictional. Figures in examples are illustrative. Real-world figures are cited only from the sources listed in the References, with their limitations.

# Copyright and disclaimer

Copyright © 2026 Sharayu Gaigole. All rights reserved. No part of this publication may be reproduced for resale. Personal use of the templates in this book is permitted.

This book provides general educational guidance. It is not legal, tax, accounting, financial or investment advice. Prices and tool features are dated snapshots that must be checked on vendor websites. Trademarks belong to their owners; mention of a tool does not imply endorsement.

*Author: Sharayu Gaigole.*
"""

def assemble_markdown():
    parts = [front_md()]
    for c in chapter_files():
        n = int(re.search(r"ch(\d\d)-", c).group(1))
        parts.append(enrich_chapter(n, Path(c).read_text()))
    for ap in sorted(glob.glob(str(MS / "ap-*.md"))):
        parts.append(Path(ap).read_text())
    parts.append((MS / "16-references-glossary.md").read_text())
    body = "\n\n".join(parts)
    (TMP / "combined.md").write_text(body)
    # exported Markdown uses package-relative diagram paths (diagrams/<name>.svg), so it works after extraction
    rel = re.sub(r"\((?:/[^)\s]*/)?diagrams/([^)\s]+\.svg)\)", lambda m: "(diagrams/" + m.group(1) + ")", body)
    out("md").write_text(rel)
    return TMP / "combined.md"

# ---------- Rendering ----------
def css_path():
    return DES / "theme.css"

def pandoc_html(md, html, depth=1, title=TITLE):
    subprocess.run(["pandoc", str(md), "-f", "markdown+smart+fenced_divs+pipe_tables", "-t", "html5", "-s",
                    "--metadata", f"title={title}", "--css", str(css_path()), "--embed-resources",
                    "--toc", f"--toc-depth={depth}", "-o", str(html)], check=True)
    return html

def node_render(mode, inp, outp, a="", b=""):
    subprocess.run(["node", str(REPO / "tools" / "render.js"), mode, str(inp), str(outp), a, b], check=True)

def cover_html(kind):
    import json as _j
    if kind == "front":
        return f"""<!doctype html><html><head><meta charset="utf-8"><style>
html,body{{margin:0;height:100%}} body{{width:1200px;height:1800px;background:#fff;font-family:"Helvetica Neue",Arial,sans-serif;position:relative;overflow:hidden;color:#1B2A4A}}
.top{{position:absolute;top:0;left:0;right:0;height:120px;display:flex}}
.top div{{flex:1}}
.kick{{position:absolute;top:200px;left:100px;font-size:30px;letter-spacing:6px;color:#2F5DBA;font-weight:700}}
h1{{position:absolute;top:270px;left:100px;right:100px;font-size:118px;line-height:1.02;margin:0;font-weight:800;color:#1B2A4A}}
.sub{{position:absolute;top:640px;left:100px;right:140px;font-size:44px;line-height:1.3;color:#4A5366}}
.sub::after{{content:"";display:block;width:360px;height:10px;background:#2F5DBA;margin-top:44px}}
.chips{{position:absolute;top:1100px;left:100px;display:flex;gap:18px}}
.chips div{{width:150px;height:150px;border-radius:14px}}
.foot{{position:absolute;bottom:110px;left:100px;right:100px;font-size:34px;color:#1B2A4A;font-weight:600}}
.ver{{position:absolute;bottom:60px;left:100px;font-size:24px;color:#4A5366}}
.author{{position:absolute;bottom:200px;left:100px;font-size:40px;font-weight:700;color:#1B2A4A;letter-spacing:1px}}
</style></head><body>
<div class="top"><div style="background:#1B2A4A"></div><div style="background:#2F5DBA"></div><div style="background:#1E8E5A"></div><div style="background:#6B3FA0"></div><div style="background:#E8772E"></div><div style="background:#D9A400"></div></div>
<div class="kick">PREMIUM MULTICOLOUR EDITION</div>
<h1>{TITLE}</h1>
<div class="sub">{SUB}</div>
<div class="chips"><div style="background:#2F5DBA"></div><div style="background:#1E8E5A"></div><div style="background:#6B3FA0"></div><div style="background:#E8772E"></div></div>
<div class="author">Sharayu Gaigole</div><div class="foot">Learn · Apply · Check · Measure</div>
<div class="ver">Version 2.1</div>
</body></html>"""
    return f"""<!doctype html><html><head><meta charset="utf-8"><style>
body{{margin:0;width:1200px;height:1800px;background:#fff;font-family:"Helvetica Neue",Arial,sans-serif;color:#1E2433;position:relative;overflow:hidden}}
.wrap{{position:absolute;top:110px;left:100px;right:100px}}
h2{{color:#1B2A4A;font-size:50px;margin:0 0 26px}}
li{{font-size:31px;line-height:1.45;margin-bottom:16px;color:#1E2433;list-style:none}}
.card{{border-radius:14px;padding:24px 28px;font-size:27px;line-height:1.4;margin-top:30px;color:#1E2433}}
.foot{{position:absolute;bottom:90px;left:100px;right:100px;font-size:25px;color:#4A5366;line-height:1.4}}
.bar{{position:absolute;bottom:0;left:0;right:0;height:26px;display:flex}}
.bar div{{flex:1}}
</style></head><body>
<div class="wrap">
<h2>What this edition gives you</h2>
<ul>
<li><span style="color:#2F5DBA;font-weight:700">■</span> A readiness check and tool-selection method</li>
<li><span style="color:#1E8E5A;font-weight:700">■</span> Practical examples and six hypothetical case studies</li>
<li><span style="color:#6B3FA0;font-weight:700">■</span> A prompt library organised by business function</li>
<li><span style="color:#E8772E;font-weight:700">■</span> Implementation tips, a 90-day planner and a toolkit</li>
<li><span style="color:#D9A400;font-weight:700">■</span> Checklists, warnings and an assignment in every chapter</li>
</ul>
<div class="card" style="background:#EAF7F0;border-left:10px solid #1E8E5A">Built for an owner who wants to check every AI output: the book shows where AI helps, where a person must decide, and how to measure whether it pays.</div>
</div>
<div class="foot">General educational guidance. Not legal, tax, accounting, financial or investment advice. Prices and tool features change; verify on vendor websites.</div>
<div class="bar"><div style="background:#1B2A4A"></div><div style="background:#2F5DBA"></div><div style="background:#1E8E5A"></div><div style="background:#6B3FA0"></div><div style="background:#E8772E"></div><div style="background:#D9A400"></div><div style="background:#B3261E"></div></div>
</body></html>"""

def covers():
    for kind, key in (("front", "front"), ("back", "back")):
        f = TMP / f"cover_{kind}.html"; f.write_text(cover_html(kind))
        node_render("png", f, out(key), "1200", "1800")
    from PIL import Image
    for key in ("front", "back"):
        p = out(key); Image.open(p).convert("RGB").save(p, optimize=True)

def pdf_book(md):
    html = pandoc_html(md, TMP / "full.html", depth=1)
    body = TMP / "body.pdf"; node_render("pdf", html, body, f"{TITLE} · Version 2.1")
    from pypdf import PdfWriter
    cover = []
    for kind in ("front", "back"):
        h = TMP / f"pdfcover_{kind}.html"
        h.write_text(f"""<!doctype html><html><head><meta charset="utf-8"><style>@page{{size:148mm 210mm;margin:0}}html,body{{margin:0}}img{{display:block;width:148mm;height:210mm}}</style></head><body><img src="{out(kind).as_uri()}"></body></html>""")
        p = TMP / f"pdfcover_{kind}.pdf"; node_render("pdf", h, p, "plain"); cover.append(p)
    w = PdfWriter()
    for p in (cover[0], body, cover[1]): w.append(str(p))
    w.write(str(out("pdf")))

def sample_pdf():
    parts = [front_md()]
    for c in chapter_files()[:2]:
        n = int(re.search(r"ch(\d\d)-", c).group(1)); parts.append(enrich_chapter(n, Path(c).read_text()))
    parts.append("---\n\n*This is a sample of Version 2.1. The full edition contains all 15 chapters, three appendices and the references.*")
    s = TMP / "sample.md"; s.write_text("\n\n".join(parts))
    html = pandoc_html(s, TMP / "sample.html", depth=1, title=TITLE + " — Sample")
    node_render("pdf", html, out("sample"), f"{TITLE} · Sample preview")

def ap_pdf(src, dst, title, footer):
    html = pandoc_html(src, TMP / (dst.stem + ".html"), depth=1, title=title)
    node_render("pdf", html, dst, footer)

def companions():
    comp = V2 / "companion"
    ap_pdf(comp / "prompt-library.md", out("prompts"), "AI Prompt Library — V2.0", "EB001 V2 AI Prompt Library · all prompts untested")
    ap_pdf(comp / "business-workbook.md", out("workbook"), "Business Workbook — V2.0", "EB001 V2 Business Workbook · printable")
    ap_pdf(comp / "90-day-planner.md", out("planner"), "90-Day AI Implementation Planner", "EB001 V2 90-Day Planner")
    shutil.copy(V2 / "templates" / "EB001_V2_Editable_Business_Toolkit.xlsx", out("xlsx"))

def docx_epub(md):
    # DOCX cannot show SVG reliably; use PNG copies for the Word file only.
    txt = md.read_text()
    for svg in DIAG.glob("*.svg"):
        png = TMP / f"{svg.stem}.png"
        if not png.exists():
            html = TMP / f"{svg.stem}.html"
            html.write_text(f'<html><body style="margin:0"><img src="{svg.resolve().as_uri()}" style="width:800px"></body></html>')
            subprocess.run(["node", str(REPO / "tools" / "render.js"), "png", str(html), str(png), "800", "420"], check=True)
        if png.exists(): txt = txt.replace(str(svg.resolve()), str(png.resolve()))
    tmpmd = TMP / "combined_docx.md"; tmpmd.write_text(txt)
    subprocess.run(["pandoc", str(tmpmd), "-f", "markdown+smart+fenced_divs+pipe_tables", "--toc", "--toc-depth=1",
                    "--metadata", f"title={TITLE}", "--metadata", f"subtitle={SUB}", "-o", str(out("docx"))], check=True)
    subprocess.run(["pandoc", str(md), "-f", "markdown+smart+fenced_divs+pipe_tables", "--toc", "--toc-depth=1",
                    "--metadata", f"title={TITLE}", "--metadata", "lang=en", "--css", str(css_path()),
                    "--epub-cover-image", str(out("front")), "-o", str(out("epub"))], check=True)

def package():
    z = out("zip")
    files = sorted(p for p in OUT.iterdir() if p.is_file() and p.suffix != ".zip" and p.name.startswith(PREFIX))
    extra = sorted(DIAG.glob("*.svg")) + [DES / "theme.css", DES / "make_diagrams.py", V2 / "chapter_extras.json"]
    with zipfile.ZipFile(z, "w", zipfile.ZIP_DEFLATED) as zf:
        for f in files: zf.write(f, arcname=f.name)
        for f in extra: zf.write(f, arcname=f"source/{f.relative_to(V2)}")
        for f in sorted(DIAG.glob("*.svg")): zf.write(f, arcname=f"diagrams/{f.name}")
    lines = []
    for f in sorted(OUT.iterdir()):
        if f.is_file() and f.name not in ("RELEASE_MANIFEST.sha256",):
            lines.append(f"{hashlib.sha256(f.read_bytes()).hexdigest()}  {f.name}")
    (OUT / "RELEASE_MANIFEST.sha256").write_text("\n".join(lines) + "\n")
    print("package", z.name, z.stat().st_size)

if __name__ == "__main__":
    step = sys.argv[1] if len(sys.argv) > 1 else "all"
    md = assemble_markdown()
    if step in ("all", "covers"): covers()
    if step in ("all", "pdf"):
        pdf_book(md); sample_pdf()
    if step in ("all", "companion"): companions()
    if step in ("all", "docx"): docx_epub(md)
    if step in ("all", "zip"): package()
    print("done", step)
