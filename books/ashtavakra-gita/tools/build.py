"""Builds the Marathi Ashtavakra Gita PDF.
usage: python3 tools/build.py  -> final/Ashtavakra_Gita_Marathi.pdf"""
import glob, os, re, subprocess
from pathlib import Path
B = Path(__file__).resolve().parent.parent; MS = B / "manuscript"; BUILD = B / "build"; OUT = B / "final"
OUT.mkdir(exist_ok=True); BUILD.mkdir(exist_ok=True)

def part(title, sub):
    return f'::: {{.part}}\n# {title}\n\n{sub}\n:::\n'

def chapters():
    fs = sorted(glob.glob(str(MS / "ch[0-9][0-9]*.md")))
    return [Path(f).read_text() for f in fs]

intro = [Path(f).read_text() for f in sorted(glob.glob(str(MS / "00*.md")))]
end = [Path(f).read_text() for f in sorted(glob.glob(str(MS / "99*.md")))]
md = "\n\n".join([part("भाग १: परिचय", "अष्टावक्रांची कथा, ग्रंथाची रचना आणि मुख्य संकल्पना")] + intro +
                 [part("भाग २: मूळ श्लोक, अर्थ आणि विवरण", "सर्व २० प्रकरणे • २९८ श्लोक")] + chapters() +
                 ([part("भाग ३: संदर्भ", "शब्दसूची आणि स्रोत")] + end if end else []))
md = md.replace("](diagrams/", "](" + str(B / "diagrams") + "/")
(BUILD / "book.md").write_text(md)
html = BUILD / "book.html"
subprocess.run(["pandoc", str(BUILD / "book.md"), "-f", "markdown+fenced_divs+bracketed_spans+pipe_tables", "-t", "html5", "-s",
                "--metadata", "title=अष्टावक्र गीता", "--metadata", "lang=mr", "--css", str(B / "tools" / "book.css"),
                "--embed-resources", "-o", str(html)], check=True)
h = html.read_text()
h = re.sub(r'<header id="title-block-header">.*?</header>', "", h, flags=re.S)
n = iter(range(1, 100000)); h = re.sub(r"<h1>", lambda _: f'<h1 id="s{next(n)}">', h)
heads = re.findall(r'<h1 id="([^"]+)"[^>]*>(.*?)</h1>', h, re.S)
toc = "".join(f'<li><a href="#{i}">{re.sub("<[^>]+>", "", t).strip()}</a></li>' for i, t in heads)
title = ('<div class="title-page"><div class="t">अष्टावक्र गीता</div><p class="s">मूळ संस्कृत श्लोक • शब्दार्थ • मराठी अर्थ • सविस्तर विवरण</p>'
         '<p class="s">जनक–अष्टावक्र संवाद: २० प्रकरणे, २९८ श्लोक</p><p style="margin-top:20mm;font-size:.9rem;color:#5B6475">आधार: संस्कृत विकिस्रोत व GRETIL पाठ; जॉन रिचर्ड्स, लाला बैजनाथ (१९०४), बाबू जालिमसिंह (१९०३); महाभारत, वनपर्व</p></div>')
h = h.replace("<body>", f'<body>{title}<nav id="TOC"><h2>अनुक्रमणिका</h2><ul>{toc}</ul></nav>', 1)
html.write_text(h)
body = BUILD / "body.pdf"
subprocess.run(["node", str(B / "tools" / "render.js"), str(html), str(body)], check=True)
cover = BUILD / "cover.html"
cover.write_text(Path(B / "tools" / "cover.html").read_text())
subprocess.run(["node", str(B / "tools" / "render.js"), str(cover), str(BUILD / "cover.pdf"), "plain"], check=True)
from pypdf import PdfWriter, PdfReader
w = PdfWriter()
w.append(str(BUILD / "cover.pdf")); w.append(str(body))
w.add_metadata({"/Title": "अष्टावक्र गीता — मराठी अर्थ व विवरण", "/Subject": "Ashtavakra Gita, Marathi translation and commentary"})
w.write(str(OUT / "Ashtavakra_Gita_Marathi.pdf"))
print("pages", len(PdfReader(str(OUT / "Ashtavakra_Gita_Marathi.pdf")).pages))
