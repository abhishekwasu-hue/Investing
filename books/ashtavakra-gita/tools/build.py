"""Builds the Marathi Ashtavakra Gita PDF.
usage: python3 tools/build.py  -> final/Ashtavakra_Gita_Marathi.pdf"""
import argparse, glob, os, re, subprocess
from pathlib import Path
ap = argparse.ArgumentParser(); ap.add_argument("--only", default="", help="comma list of manuscript file stems, e.g. ch03,ch04")
ap.add_argument("--out", default="", help="output PDF path for a partial build")
ap.add_argument("--lang", default="mr", choices=["mr", "hi", "en"]); ARGS = ap.parse_args()
LANGS = {
 "mr": dict(ms="manuscript", diag="diagrams", file="Ashtavakra_Gita_Marathi.pdf", html_lang="mr", title="अष्टावक्र गीता",
   p1=("भाग १: परिचय", "अष्टावक्रांची कथा, ग्रंथाची रचना आणि मुख्य संकल्पना"), p2=("भाग २: मूळ श्लोक, अर्थ आणि विवरण", "सर्व २० प्रकरणे • २९८ श्लोक"), p3=("भाग ३: संदर्भ", "शब्दसूची आणि स्रोत"),
   sub="मूळ संस्कृत श्लोक • शब्दार्थ • मराठी अर्थ • सविस्तर विवरण", sub2="जनक–अष्टावक्र संवाद: २० प्रकरणे, २९८ श्लोक",
   basis="आधार: संस्कृत विकिस्रोत व GRETIL पाठ; जॉन रिचर्ड्स, लाला बैजनाथ (१९०४), बाबू जालिमसिंह (१९०३); महाभारत, वनपर्व",
   toc="अनुक्रमणिका", footer="अष्टावक्र गीता — मराठी अर्थ व विवरण", meta="अष्टावक्र गीता — मराठी अर्थ व विवरण",
   cover_sub="मूळ संस्कृत श्लोक • शब्दार्थ • मराठी अर्थ<br>सविस्तर विवरण, आकृत्या आणि चित्रे", cover_q="याच क्षणी तू सुखी, शांत आणि बंधमुक्त होशील.", digits=True),
 "hi": dict(ms="manuscript_hi", diag="diagrams_hi", file="Ashtavakra_Gita_Hindi.pdf", html_lang="hi", title="अष्टावक्र गीता",
   p1=("भाग १: परिचय", "अष्टावक्र की कथा, ग्रंथ की रचना और मुख्य अवधारणाएँ"), p2=("भाग २: मूल श्लोक, अर्थ और विवरण", "सभी २० अध्याय • २९८ श्लोक"), p3=("भाग ३: संदर्भ", "शब्दसूची और स्रोत"),
   sub="मूल संस्कृत श्लोक • शब्दार्थ • हिंदी अर्थ • विस्तृत विवरण", sub2="जनक–अष्टावक्र संवाद: २० अध्याय, २९८ श्लोक",
   basis="आधार: संस्कृत विकिस्रोत व GRETIL पाठ; जॉन रिचर्ड्स, लाला बैजनाथ (१९०४), बाबू जालिमसिंह (१९०३); महाभारत, वनपर्व",
   toc="अनुक्रमणिका", footer="अष्टावक्र गीता — हिंदी अर्थ और विवरण", meta="अष्टावक्र गीता — हिंदी अर्थ और विवरण",
   cover_sub="मूल संस्कृत श्लोक • शब्दार्थ • हिंदी अर्थ<br>विस्तृत विवरण, आरेख और चित्र", cover_q="इसी क्षण तुम सुखी, शांत और बंधनमुक्त हो जाओगे।", digits=True),
 "en": dict(ms="manuscript_en", diag="diagrams_en", file="Ashtavakra_Gita_English.pdf", html_lang="en", title="Ashtavakra Gita",
   p1=("Part 1: Introduction", "The story of Ashtavakra, the structure of the text and its key ideas"), p2=("Part 2: Verses, Meaning and Commentary", "All 20 chapters • 298 verses"), p3=("Part 3: Reference", "Glossary and sources"),
   sub="Sanskrit verses • word meanings • English translation • detailed commentary", sub2="The dialogue of Janaka and Ashtavakra: 20 chapters, 298 verses",
   basis="Based on: the Sanskrit Wikisource and GRETIL texts; John Richards, Lala Baijnath (1904), Babu Jalim Singh (1903); Mahabharata, Vana Parva",
   toc="Contents", footer="Ashtavakra Gita — English translation and commentary", meta="Ashtavakra Gita — English translation and commentary",
   cover_sub="Sanskrit verses • word meanings • English translation<br>detailed commentary, diagrams and illustrations", cover_q="Even now you will be happy, peaceful and free from bonds.", digits=False),
}
LC = LANGS[ARGS.lang]
B = Path(__file__).resolve().parent.parent; MS = B / LC["ms"]; BUILD = B / "build"; OUT = B / "final"
if ARGS.only:
    BUILD = Path(ARGS.out).with_suffix("").parent / ("build_" + Path(ARGS.out).stem)
OUT.mkdir(exist_ok=True); BUILD.mkdir(exist_ok=True)

def part(title, sub):
    return f'::: {{.part}}\n# {title}\n\n{sub}\n:::\n'

def chapters():
    fs = sorted(glob.glob(str(MS / "ch[0-9][0-9]*.md")))
    return [Path(f).read_text() for f in fs]

if ARGS.only:
    BUILD.mkdir(parents=True, exist_ok=True)
    only = ARGS.only.split(",")
    _sel = lambda pat: [Path(f).read_text() for f in sorted(glob.glob(str(MS / pat))) if Path(f).stem in only]
else:
    _sel = None
intro = [Path(f).read_text() for f in sorted(glob.glob(str(MS / "00*.md")))]
end = [Path(f).read_text() for f in sorted(glob.glob(str(MS / "99*.md")))]
md = "\n\n".join(_sel("*.md")) if ARGS.only else "\n\n".join([part(*LC["p1"])] + intro +
                 [part(*LC["p2"])] + chapters() +
                 ([part(*LC["p3"])] + end if end else []))
md = md.replace("](diagrams/", "](" + str(B / (LC["diag"] if (B / LC["diag"]).exists() else "diagrams")) + "/")
(BUILD / "book.md").write_text(md)
html = BUILD / "book.html"
subprocess.run(["pandoc", str(BUILD / "book.md"), "-f", "markdown+fenced_divs+bracketed_spans+pipe_tables", "-t", "html5", "-s",
                "--metadata", f"title={LC['title']}", "--metadata", f"lang={LC['html_lang']}", "--css", str(B / "tools" / "book.css"),
                "--embed-resources", "-o", str(html)], check=True)
h = html.read_text()
h = re.sub(r'<header id="title-block-header">.*?</header>', "", h, flags=re.S)
n = iter(range(1, 100000)); h = re.sub(r"<h1(?: [^>]*)?>", lambda m: (lambda k: f'<h1 id="s{k}"><span class="mk">ZQH{k}QZ</span>')(next(n)), h)
heads = re.findall(r'<h1 id="([^"]+)"[^>]*>(.*?)</h1>', h, re.S)
heads = [(i, re.sub(r'<span class="mk">[^<]*</span>', "", t)) for i, t in heads]
toc = "".join(f'<li><a href="#{i}">{re.sub("<[^>]+>", "", t).strip()}</a></li>' for i, t in heads)
title = (f'<div class="title-page"><div class="t">{LC["title"]}</div><p class="s">{LC["sub"]}</p>'
         f'<p class="s">{LC["sub2"]}</p><p style="margin-top:20mm;font-size:.9rem;color:#5B6475">{LC["basis"]}</p></div>')
h = h.replace("<body>", f'<body class="lang-{ARGS.lang}">{title}<nav id="TOC"><h2>{LC["toc"]}</h2><ul>{toc}</ul></nav>', 1)
html.write_text(h)
body = BUILD / "body.pdf"
subprocess.run(["node", str(B / "tools" / "render.js"), str(html), str(body), "", LC["footer"]], check=True)
# second pass: page numbers in the contents
from pypdf import PdfReader as _R
def _norm(s): return re.sub(r"\s+", "", re.sub("<[^>]+>", "", s))
def _pages():
    texts = [_norm(p.extract_text() or "") for p in _R(str(body)).pages]
    start = next((i for i, x in enumerate(texts) if "अनुक्रमणिका" in x), 0) + 1
    while start < len(texts) and "अनुक्रमणिका" not in texts[start] and texts[start].count("प्रकरण") > 8: start += 1
    res = {}; cur = start
    for hid, ht in heads:
        key = "ZQH" + hid[1:] + "QZ"
        for i in range(cur, len(texts)):
            if key in texts[i]: res[hid] = i + 1; cur = i; break
    return res
dn = "०१२३४५६७८९"; dev = (lambda n: "".join(dn[int(c)] for c in str(n))) if LC["digits"] else str
base_html = html.read_text(); pg = {}
for _pass in range(3):
    new = _pages()
    if new == pg and len(pg) == len(heads): break
    pg = {**pg, **new}
    toc2 = "".join(f'<li><a href="#{i}"><span class="tt">{re.sub("<[^>]+>", "", t).strip()}</span><span class="pn">{dev(pg[i]) if i in pg else ""}</span></a></li>' for i, t in heads)
    html.write_text(base_html.replace(f'<ul>{toc}</ul>', f'<ul>{toc2}</ul>', 1))
    subprocess.run(["node", str(B / "tools" / "render.js"), str(html), str(body), "", LC["footer"]], check=True)
missing = [t for i, t in heads if i not in pg]
if missing: print("warning: no page number for", len(missing), "headings")
cover = BUILD / "cover.html"
cover.write_text(Path(B / "tools" / "cover.html").read_text().replace("{TITLE}", LC["title"]).replace("{SUB}", LC["cover_sub"]).replace("{QUOTE}", LC["cover_q"]))
subprocess.run(["node", str(B / "tools" / "render.js"), str(cover), str(BUILD / "cover.pdf"), "plain"], check=True)
from pypdf import PdfWriter, PdfReader
w = PdfWriter()
w.append(str(BUILD / "cover.pdf")); w.append(str(body))
w.add_metadata({"/Title": LC["meta"], "/Subject": "Ashtavakra Gita: Sanskrit text, translation and commentary"})
target = Path(ARGS.out) if ARGS.only else OUT / LC["file"]
if ARGS.only:
    import shutil; shutil.copy(body, target)
else:
    w.write(str(target))
print("pages", len(PdfReader(str(target)).pages), target)
