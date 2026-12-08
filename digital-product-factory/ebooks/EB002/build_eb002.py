"""EB002 per-book copy of tools/build_business_book.py (shared script left unchanged for other books).
Differences: REPO path, no test-tracking-sheet reference, no imprint placeholder (AI-review fixes F10, F12).
usage: python3 ebooks/EB002/build_eb002.py ebooks/EB002 [md|pdf|docx|covers|zip|all]
Original docstring: Business-book publishing pipeline (generic; validated on EB001 V2.1). Used for EB002–EB010.
usage: python3 tools/build_business_book.py <book-folder> [md|pdf|docx|covers|zip|all]
  book-folder: ebooks/EB00X  (needs book.json, chapter_extras.json, manuscript/ch*.md, manuscript/references-glossary.md)
  outputs: <book-folder>/v2/final/<ID>_V2_<name>   (EB001 keeps its own build: tools/build_v2.py)
Design: tools/publishing_template/theme.css (shared multicolour system). Diagrams are optional: <book>/v2/diagrams/*.svg.
"""
import glob, hashlib, json, re, shutil, subprocess, sys, zipfile
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent.parent
BOOK = (REPO / sys.argv[1]).resolve() if len(sys.argv) > 1 and not sys.argv[1].startswith("/") else Path(sys.argv[1])
STEP = sys.argv[2] if len(sys.argv) > 2 else "all"
CFG = json.loads((BOOK / "book.json").read_text())
EXTRAS = json.loads((BOOK / "chapter_extras.json").read_text())
ID = CFG["id"]; TITLE = CFG["title"]; SUB = CFG["subtitle"]; ACC = CFG.get("accent", "#1F4E79")
MS = BOOK / "manuscript"; V2 = BOOK / "v2"; OUT = V2 / "final"; TMP = V2 / "_build"; DIAG = V2 / "diagrams"
THEME = REPO / "tools" / "publishing_template" / "theme.css"
PREFIX = f"{ID}_V2"
for d in (OUT, TMP): d.mkdir(parents=True, exist_ok=True)
NAMES = {"pdf": "Premium_Ebook.pdf", "epub": "Ebook.epub", "docx": "Editable_Manuscript.docx", "md": "Manuscript.md",
         "front": "Front_Cover.png", "back": "Back_Cover.png", "sample": "Sample_Preview.pdf", "zip": "Complete_Product_Package.zip"}
def out(k): return OUT / f"{PREFIX}_{NAMES[k]}"
PART_CLASS = {"I": "part-royal", "II": "part-emerald", "III": "part-orange", "IV": "part-navy", "V": "part-emerald", "VI": "part-orange"}  # V and VI added for the expansion (reuse existing colours)

def box(kind, title, body):
    return f"::: {{.{kind}}}\n::: {{.box-title}}\n{title}\n:::\n\n{body.strip()}\n:::\n"

def normalise(text):
    # field lines (When/Steps/Check/Measure/Prompt) each become their own paragraph, so Markdown does not merge them
    return re.sub(r"^(\*\*(?:When|Steps|Check|Measure|Prompt)[^\n]*)$", r"\n\1", text, flags=re.M)

def convert_sections(text):
    text = normalise(text)
    lines = text.split("\n"); res = []; i = 0
    while i < len(lines):
        ln = lines[i]
        if ln.startswith("**Prompt (untested in this environment):**"):
            j = i + 1
            while j < len(lines) and not lines[j].startswith("```"): j += 1
            k = j + 1; block = []
            while k < len(lines) and not lines[k].startswith("```"): block.append(lines[k]); k += 1
            res += ["", "::: {.prompt}", "::: {.box-title}", "Copy-ready prompt — untested in this environment", ":::", "", "\n".join(["```"] + block + ["```"]), ":::", ""]
            i = k + 1; continue
        m = re.match(r"^## (.*)$", ln)
        if m and re.match(r"^(Checklist|Common mistakes|Hypothetical example|Worked example|Practical example|Example)", m.group(1)):
            t = m.group(1); kind = "checklist" if t.startswith("Checklist") else ("warning" if t.startswith("Common") else "example")
            label = {"checklist": "Implementation checklist", "warning": "Warning: common mistakes", "example": "Practical example (hypothetical)"}[kind]
            j = i + 1; body = []
            while j < len(lines) and not lines[j].startswith(("## ", "# ")): body.append(lines[j]); j += 1
            res += ["", f"::: {{.{kind}}}", f"::: {{.box-title}}\n{label}\n:::", ""] + body + [":::", ""]
            i = j; continue
        res.append(ln); i += 1
    return "\n".join(res)

def part_of(num):
    p = EXTRAS.get("part")
    return p[str(num)] if isinstance(p, dict) else EXTRAS[str(num)].get("part", "I")

def enrich(num, text):
    ex = EXTRAS[str(num)]; part = part_of(num)
    lines = text.split("\n"); h1 = next(k for k, l in enumerate(lines) if l.startswith("# "))
    obj = box("objectives", "Learning objectives", "\n".join(f"- {o}" for o in ex["objectives"]))
    head = [f"::: {{.{PART_CLASS[part]}}}", lines[h1], "", f"::: {{.chapter-tag}}\nPART {part} · CHAPTER {num}\n:::", "", obj]
    body = convert_sections("\n".join(lines[h1 + 1:]))
    for key in ("figure", "figure2"):
        if key in ex:
            f = ex[key]; svg = (DIAG / f"{f['svg']}.svg").resolve()
            pat = re.compile(r"^## " + re.escape(f["after"]) + r"\s*$", re.M)
            body, n = pat.subn(lambda m: m.group(0) + f"\n\n![{f['caption']}]({svg})\n", body, count=1)
            if n == 0: raise SystemExit(f"{ID}: figure anchor not found in chapter {num}: {f['after']}")
    tail = box("takeaway", "Key takeaways", "\n".join(f"- {t}" for t in ex["takeaways"])) + "\n" + box("assignment", "Practical assignment", ex["assignment"])
    return "\n".join(head) + "\n" + body.rstrip() + "\n\n::: {.endmatter}\n" + tail + ":::\n:::\n"

def chapter_files(): return sorted(glob.glob(str(MS / "ch[0-9][0-9]-*.md")))

def front_md():
    about = "\n\n".join(CFG["about"])
    return f"""# About this edition

{about}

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

Green: the points to keep, and practical examples.
:::

::: {{.prompt}}
::: {{.box-title}}
Prompt
:::

Purple: copy-ready AI prompts. Each is marked untested unless a test record is given.
:::

::: {{.warning}}
::: {{.box-title}}
Warning
:::

Red: risks, warnings and common mistakes.
:::

## About the authorship of this edition

This book was written with the help of AI tools and has not been reviewed by a lawyer, accountant, tax adviser or any other licensed professional. It is general educational guidance, not legal, tax, accounting, financial or other professional advice. All business examples and figures are fictional and are used only to show the method.

## Testing status of this edition

Prompts in this edition have **not** been run against live AI services. Each is marked untested. Record your own results in a simple table: prompt, tool, date, result, corrections made.

# Copyright and disclaimer

Copyright © 2026. All rights reserved. No part of this publication may be reproduced for resale. Personal use of the templates in this book is permitted. Author: Sharayu Gaigole.

{CFG['disclaimer']}
"""

def assemble():
    parts = [front_md()] + [enrich(int(re.search(r"ch(\d\d)-", c).group(1)), Path(c).read_text()) for c in chapter_files()]
    for ap in sorted(glob.glob(str(MS / "ap-*.md"))):
        parts.append(Path(ap).read_text())
    parts.append((MS / "references-glossary.md").read_text())
    body = "\n\n".join(parts)
    rel = re.sub(r"\((?:/[^)\s]*/)?diagrams/([^)\s]+\.svg)\)", lambda m: "(diagrams/" + m.group(1) + ")", body)
    absolute = re.sub(r"\(diagrams/([^)\s]+\.svg)\)", lambda m: "(" + str((DIAG / m.group(1)).resolve()) + ")", rel)
    (TMP / "combined.md").write_text(absolute)
    shutil.copy(THEME, TMP / "theme.css")
    # EB002 expansion: per-book layout guard appended to this book's copy of the theme (shared theme.css is untouched):
    # keep an introductory line ("Steps:", "When:", a table lead-in) on the same page as the list or table it introduces.
    with open(TMP / "theme.css", "a") as _f:
        _f.write("\np:has(+ ol),p:has(+ ul),p:has(+ table){break-after:avoid;page-break-after:avoid}\nh1,.chapter-tag{break-after:avoid;page-break-after:avoid}\nh1{break-inside:avoid;page-break-inside:avoid}\n.chapter-tag{display:block;width:max-content}\ntable:has(tbody tr:nth-child(-n+6):last-child){break-inside:avoid;page-break-inside:avoid}\n")
    out("md").write_text(rel)
    return TMP / "combined.md"

def node(mode, inp, outp, a="", b=""):
    subprocess.run(["node", str(REPO / "tools" / "render.js"), mode, str(inp), str(outp), a, b], check=True)

def pandoc_html(md, html, title):
    subprocess.run(["pandoc", str(md), "-f", "markdown+smart+fenced_divs+pipe_tables", "-t", "html5", "-s", "--metadata", f"title={title}",
                    "--css", str(TMP / "theme.css"), "--embed-resources", "--toc", "--toc-depth=1", "-o", str(html)], check=True)
    return html

def cover_html(kind):
    if kind == "front":
        return f"""<!doctype html><html><head><meta charset="utf-8"><style>
body{{margin:0;width:1200px;height:1800px;background:#fff;font-family:"Helvetica Neue",Arial,sans-serif;position:relative;overflow:hidden;color:#1B2A4A}}
.top{{position:absolute;top:0;left:0;right:0;height:120px;display:flex}}.top div{{flex:1}}
.kick{{position:absolute;top:200px;left:100px;font-size:30px;letter-spacing:6px;color:{ACC};font-weight:700}}
h1{{position:absolute;top:270px;left:100px;right:100px;font-size:{CFG.get('cover_title_px',100)}px;line-height:1.02;margin:0;font-weight:800}}
.sub{{position:absolute;top:{CFG.get('cover_sub_top',860)}px;left:100px;right:140px;font-size:44px;line-height:1.3;color:#4A5366}}
.rule{{position:absolute;top:1010px;left:100px;width:360px;height:10px;background:{ACC}}}
.foot{{position:absolute;bottom:110px;left:100px;right:100px;font-size:34px;font-weight:600}}
.ver{{position:absolute;bottom:60px;left:100px;font-size:24px;color:#4A5366}}
</style></head><body>
<div class="top"><div style="background:#1B2A4A"></div><div style="background:#2F5DBA"></div><div style="background:#1E8E5A"></div><div style="background:#6B3FA0"></div><div style="background:#E8772E"></div><div style="background:#D9A400"></div></div>
<div class="kick">{CFG.get('kicker','PRACTICAL BUSINESS GUIDE')}</div><h1>{TITLE}</h1><div class="sub">{SUB}</div><div class="rule"></div>
<div class="foot">{CFG.get('cover_foot','')}</div><div class="ver">Version 2.0</div></body></html>"""
    bullets = "".join(f"<li>{b}</li>" for b in CFG["cover_bullets"])
    return f"""<!doctype html><html><head><meta charset="utf-8"><style>
body{{margin:0;width:1200px;height:1800px;background:#fff;font-family:"Helvetica Neue",Arial,sans-serif;color:#1E2433;position:relative;overflow:hidden}}
.wrap{{position:absolute;top:110px;left:100px;right:100px}} h2{{color:#1B2A4A;font-size:50px;margin:0 0 26px}}
li{{font-size:31px;line-height:1.45;margin-bottom:16px}} .card{{border-radius:14px;padding:24px 28px;font-size:27px;line-height:1.4;margin-top:30px;background:#EAF7F0;border-left:10px solid #1E8E5A}}
.foot{{position:absolute;bottom:90px;left:100px;right:100px;font-size:25px;color:#4A5366;line-height:1.4}}
.bar{{position:absolute;bottom:0;left:0;right:0;height:26px;display:flex}}.bar div{{flex:1}}
</style></head><body><div class="wrap"><h2>What this book gives you</h2><ul>{bullets}</ul><div class="card">{CFG['cover_box']}</div></div>
<div class="foot">{CFG.get('cover_fine', 'General educational guidance. Not legal, tax, accounting, financial or investment advice. Check prices and features on vendor websites.')}</div>
<div class="bar"><div style="background:#1B2A4A"></div><div style="background:#2F5DBA"></div><div style="background:#1E8E5A"></div><div style="background:#6B3FA0"></div><div style="background:#E8772E"></div><div style="background:#D9A400"></div></div></body></html>"""

def covers():
    from PIL import Image
    for kind in ("front", "back"):
        f = TMP / f"cover_{kind}.html"; f.write_text(cover_html(kind))
        node("png", f, out(kind), "1200", "1800")
        Image.open(out(kind)).convert("RGB").save(out(kind), optimize=True)

def pdf(md):
    from pypdf import PdfWriter
    html = pandoc_html(md, TMP / "full.html", TITLE)
    body = TMP / "body.pdf"; node("pdf", html, body, f"{TITLE} · Version 2.0")
    covers_pdf = []
    for kind in ("front", "back"):
        h = TMP / f"pdfcover_{kind}.html"
        h.write_text(f"""<!doctype html><html><head><meta charset="utf-8"><style>@page{{size:148mm 210mm;margin:0}}html,body{{margin:0}}img{{display:block;width:148mm;height:210mm}}</style></head><body><img src="{out(kind).as_uri()}"></body></html>""")
        p = TMP / f"pdfcover_{kind}.pdf"; node("pdf", h, p, "plain"); covers_pdf.append(p)
    w = PdfWriter()
    for p in (covers_pdf[0], body, covers_pdf[1]): w.append(str(p))
    w.write(str(out("pdf")))
    sample = TMP / "sample.md"
    parts = [front_md()] + [enrich(int(re.search(r"ch(\d\d)-", c).group(1)), Path(c).read_text()) for c in chapter_files()[:2]]
    sample.write_text("\n\n".join(parts) + "\n\n*This is a sample. The full edition contains all chapters, references and the glossary.*")
    node("pdf", pandoc_html(sample, TMP / "sample.html", TITLE + " — Sample"), out("sample"), f"{TITLE} · Sample preview")

def docx_epub(md):
    subprocess.run(["pandoc", str(md), "-f", "markdown+smart+fenced_divs+pipe_tables", "--toc", "--toc-depth=1", "--metadata", f"title={TITLE}",
                    "--metadata", f"subtitle={SUB}", "-o", str(out("docx"))], check=True)
    subprocess.run(["pandoc", str(md), "-f", "markdown+smart+fenced_divs+pipe_tables", "--toc", "--toc-depth=1", "--metadata", f"title={TITLE}",
                    "--metadata", "lang=en", "--css", str(TMP / "theme.css"), "--epub-cover-image", str(out("front")), "-o", str(out("epub"))], check=True)

def package():
    z = out("zip")
    files = sorted(p for p in OUT.iterdir() if p.is_file() and p.name.startswith(PREFIX) and p.suffix != ".zip")
    with zipfile.ZipFile(z, "w", zipfile.ZIP_DEFLATED) as zf:
        for f in files: zf.write(f, arcname=f.name)
        for f in sorted(DIAG.glob("*.svg")): zf.write(f, arcname=f"diagrams/{f.name}")
        for f in sorted((BOOK / "templates").glob("*.xlsx")): zf.write(f, arcname=f"worksheets/{f.name}")
    lines = [f"{hashlib.sha256(f.read_bytes()).hexdigest()}  {f.name}" for f in sorted(OUT.iterdir()) if f.is_file() and f.name != "RELEASE_MANIFEST.sha256"]
    (OUT / "RELEASE_MANIFEST.sha256").write_text("\n".join(lines) + "\n")

if __name__ == "__main__":
    md = assemble()
    if STEP in ("all", "covers"): covers()
    if STEP in ("all", "pdf"): pdf(md)
    if STEP in ("all", "docx"): docx_epub(md)
    if STEP in ("all", "zip"): package()
    print("done", ID, STEP)
