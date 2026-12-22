#!/usr/bin/env python3
"""Build the short Marathi notes (बोध + real examples, chapter by chapter) as a black-background A4 PDF.
Input: notes JSON parts (chapters: n, title, bodh[], examples[], practice). Text is taken verbatim from the
Marathi manuscript (selected key sentences and examples); the manuscript itself is not modified.
Usage: build_bodh_notes.py OUT_DIR part1.json [part2.json ...]
"""
import json, sys, html, pathlib, subprocess
out = pathlib.Path(sys.argv[1]).resolve(); out.mkdir(parents=True, exist_ok=True)
chs = []
for p in sys.argv[2:]:
    chs += json.load(open(p))["chapters"]
chs.sort(key=lambda c: c["n"])
json.dump({"chapters": chs}, open(out / "bodh_notes.json", "w"), ensure_ascii=False, indent=1)
MD = str.maketrans("0123456789", "०१२३४५६७८९")
COL = ["#FFD54F", "#4FC3F7", "#81C784", "#FF8A65", "#BA68C8", "#4DD0E1", "#F06292", "#AED581", "#FFB74D", "#9FA8DA"]
e = html.escape
parts = []
for c in chs:
    k = COL[(c["n"] - 1) % len(COL)]
    def item(j, x):
        k, ex = (x["k"], x.get("x", "")) if isinstance(x, dict) else (x, "")
        col = COL[(c["n"] + j) % len(COL)] if j % 2 else "#FFFFFF"
        xs = f'<div class="bx">{e(ex)}</div>' if ex else ""
        return f'<li><span class="bt" style="color:{col}">{e(k)}</span>{xs}</li>'
    b = "".join(item(j, x) for j, x in enumerate(c["bodh"]))
    if "examples" not in c: c["examples"] = []
    exs = list(f'<div class="ex" style="border-color:{k}"><span class="exl" style="color:{k}">उदाहरण {str(j+1).translate(MD)}:</span> {e(x)}</div>' for j, x in enumerate(c["examples"]))
    pr = f'<div class="pr"><span class="prl">स्वतः करून पाहा:</span> {e(c["practice"])}</div>' if c.get("practice") else ""
    if c["bodh"] and isinstance(c["bodh"][0], dict) and "e" in c["bodh"][0]:
        pts = []
        for j, x in enumerate(c["bodh"]):
            col = COL[(c["n"] + j) % len(COL)] if j % 2 else "#FFFFFF"
            pts.append(f'''<div class="pt" style="border-color:{k}"><div class="bt" style="color:{col}"><span class="bn" style="background:{k}">बोध {str(j+1).translate(MD)}</span> {e(x["k"])}</div>
<div class="bx">{e(x["x"])}</div>
<div class="ex" style="border-color:{k}"><span class="exl" style="color:{k}">उदाहरण:</span> {e(x["e"])}</div>
<div class="pr"><span class="prl">जीवनात उतरवून पाहा:</span> {e(x["p"])}</div></div>''')
        parts.append(f'''<section class="ch"><h2 style="color:{k};border-color:{k}">प्रकरण {str(c["n"]).translate(MD)} · {e(c["title"])}</h2>{"".join(pts)}</section>''')
        continue
    parts.append(f'''<section class="ch"><h2 style="color:{k};border-color:{k}">प्रकरण {str(c["n"]).translate(MD)} · {e(c["title"])}</h2>
<div class="lbl" style="background:{k}">बोध</div><ul>{b}</ul>
<div class="exg"><div class="lbl" style="background:{k}">प्रत्यक्ष जीवनातील उदाहरणे</div>{exs[0] if exs else ""}</div>{"".join(exs[1:])}{pr}</section>''')
doc = f'''<!doctype html><html lang="mr"><head><meta charset="utf-8"><style>
@page {{ size: A4; margin: 0; }}
html, body {{ background:#000; margin:0; -webkit-print-color-adjust:exact; print-color-adjust:exact; }}
body {{ color:#ECEFF1; font-family:'Noto Sans Devanagari'; font-size:13pt; line-height:1.45; text-align:justify; }}
table.pg {{ width:100%; border-collapse:collapse; }}
thead td {{ height:11mm; }} tfoot td {{ height:14mm; }}
.wrap {{ padding:0 12mm; }}
h1 {{ text-align:center; color:#FFD54F; font-size:22pt; margin:0 0 2mm; line-height:1.3; }}
.sub {{ text-align:center; color:#80DEEA; font-size:13pt; margin-bottom:5mm; }}
h2 {{ font-size:16pt; margin:5mm 0 2mm; padding-bottom:1mm; border-bottom:1.5px solid; line-height:1.35; text-align:left; break-after:avoid; }}
.exg {{ break-inside:avoid; }}
.lbl {{ display:table; break-after:avoid; color:#000; font-weight:700; font-size:12pt; padding:0 3mm; border-radius:2mm; margin:1.5mm 0 1mm; }}
ul {{ margin:0 0 1mm; padding-left:6mm; }} li {{ margin:0.6mm 0; break-inside:avoid; }} li::marker {{ color:#FFD54F; }}
.bx {{ color:#CFD8DC; font-weight:400; margin:0.4mm 0 1.6mm; }}
.bt {{ font-weight:600; }}
.ex {{ border-left:3px solid; padding:0.5mm 0 0.5mm 3mm; margin:1.5mm 0; color:#E0E0E0; break-inside:avoid; }}
.exl {{ font-weight:700; }}
.pr {{ margin:1.5mm 0 0; color:#A5D6A7; break-inside:avoid; }} .prl {{ color:#66BB6A; font-weight:700; }}
.ch {{ break-inside:auto; }}
.pt {{ break-inside:avoid; margin:1.5mm 0 2mm; padding:0; }}
.bn {{ color:#000; font-weight:700; font-size:11pt; padding:0 2mm; border-radius:1.5mm; margin-right:1mm; }}
</style></head><body><table class="pg"><thead><tr><td></td></tr></thead><tfoot><tr><td></td></tr></tfoot><tbody><tr><td><div class="wrap">
<h1>अष्टावक्र गीता: बोध आणि प्रत्यक्ष उदाहरणे</h1>
<div class="sub">प्रकरणानुसार सारांश नोट्स (२० प्रकरणे)</div>
{"".join(parts)}
</div></td></tr></tbody></table></body></html>'''
(out / "bodh_notes.html").write_text(doc)
COVER = """<!doctype html><html lang="mr"><head><meta charset="utf-8"><style>
@page { size: A4; margin: 0; }
html,body { margin:0; -webkit-print-color-adjust:exact; print-color-adjust:exact; }
body { width:210mm; height:297mm; overflow:hidden; position:relative; font-family:'Noto Sans Devanagari'; color:#fff;
 background: radial-gradient(circle at 50% 30%, #1a1033 0%, #07040f 55%, #000 100%); }
.band { position:absolute; left:0; right:0; height:9mm; }
.top { top:0; background:linear-gradient(90deg,#F44336,#FF9800,#FFEB3B,#4CAF50,#00BCD4,#3F51B5,#9C27B0); }
.bot { bottom:0; background:linear-gradient(90deg,#9C27B0,#3F51B5,#00BCD4,#4CAF50,#FFEB3B,#FF9800,#F44336); }
.ring { position:absolute; left:50%; top:30%; transform:translate(-50%,-50%); border-radius:50%; }
.r1 { width:150mm; height:150mm; background:conic-gradient(#F44336,#FF9800,#FFEB3B,#4CAF50,#00BCD4,#3F51B5,#9C27B0,#F44336); opacity:.9; }
.r2 { width:136mm; height:136mm; background:radial-gradient(circle,#1a1033 0%,#0b0718 100%); }
.om { position:absolute; left:50%; top:30%; width:136mm; height:136mm; transform:translate(-50%,-50%); display:flex; align-items:center; justify-content:center;
 font-family:'Noto Serif Devanagari'; font-size:150pt; line-height:1; color:#FFC107; text-shadow:0 0 6mm rgba(255,152,0,.55); padding-bottom:10mm; box-sizing:border-box; }
.t { position:absolute; left:0; right:0; top:57%; text-align:center; }
h1 { margin:0; font-size:48pt; line-height:1.25; }
.s1 { font-size:22pt; color:#80DEEA; margin-top:4mm; font-weight:700; }
.s2 { font-size:14pt; color:#C5E1A5; margin-top:3mm; }
.chips { margin-top:7mm; display:flex; justify-content:center; gap:3mm; }
.chips span { padding:1mm 4mm; border-radius:4mm; font-size:12pt; font-weight:700; color:#000; }
.by { position:absolute; left:0; right:0; bottom:22mm; text-align:center; }
.by .l { font-size:13pt; color:#B0BEC5; }
.by .n { font-size:24pt; font-weight:700; color:#FFD54F; margin-top:1mm; }
.by .m { font-size:16pt; color:#81C784; margin-top:1mm; }
</style></head><body><div class="band top"></div><div class="ring r1"></div><div class="ring r2"></div><div class="om">ॐ</div>
<div class="t"><h1><span style="color:#FFB300">अष्टावक्र</span> <span style="color:#F06292">गीता</span></h1><div class="s1">बोध आणि प्रत्यक्ष उदाहरणे</div><div class="s2">प्रकरणानुसार सारांश नोट्स · २० प्रकरणे</div>
<div class="chips"><span style="background:#FFD54F">बोध</span><span style="background:#4FC3F7">उदाहरणे</span><span style="background:#81C784">जीवनात उतरवून पाहा</span></div></div>
<div class="by"><div class="l">संकलन</div><div class="n">अभिषेक वसू</div><div class="m">मोबाईल: ९४२० २३ ५९ १३</div></div>
<div class="band bot"></div></body></html>"""
js = out / "_pdf.js"
js.write_text("""const { chromium } = require('playwright');
(async () => { const b = await chromium.launch({ executablePath: '/opt/pw-browsers/chromium', args: ['--no-sandbox'] });
const p = await b.newPage(); await p.goto('file://' + process.argv[2]); await p.waitForTimeout(400);
await p.pdf({ path: process.argv[3], format: 'A4', printBackground: true, preferCSSPageSize: true,
 displayHeaderFooter: true, headerTemplate: '<span></span>',
 footerTemplate: '<div style="width:100%;display:flex;justify-content:space-between;padding:0 15mm;font-size:9pt;font-family:Noto Sans Devanagari"><span style="color:#FFD54F">संकलन: अभिषेक वसू</span><span style="color:#81C784">मोबाईल: ९४२० २३ ५९ १३</span><span style="color:#9E9E9E">पान <span class="pageNumber"></span></span></div>',
 margin: { top: '0', bottom: '0', left: '0', right: '0' } }); await b.close(); })().catch(e => { console.error(e); process.exit(1); });""")
subprocess.run(["node", str(js), str(out / "bodh_notes.html"), str(out / "Ashtavakra_Gita_Bodh_Notes_Marathi.pdf")], check=True,
               cwd="/home/user/Investing/digital-product-factory")
cover = out / "cover.html"
cover.write_text(COVER)
cjs = out / "_cover.js"
cjs.write_text("""const { chromium } = require('playwright');
(async () => { const b = await chromium.launch({ executablePath: '/opt/pw-browsers/chromium', args: ['--no-sandbox'] });
const p = await b.newPage(); await p.goto('file://' + process.argv[2]); await p.waitForTimeout(400);
await p.pdf({ path: process.argv[3], format: 'A4', printBackground: true, margin: { top: '0', bottom: '0', left: '0', right: '0' } });
await b.close(); })().catch(e => { console.error(e); process.exit(1); });""")
subprocess.run(["node", str(cjs), str(cover), str(out / "_cover.pdf")], check=True, cwd="/home/user/Investing/digital-product-factory")
final = out / "Ashtavakra_Gita_Bodh_Notes_Marathi.pdf"
body = out / "_body.pdf"; final.rename(body)
subprocess.run(["pdfunite", str(out / "_cover.pdf"), str(body), str(final)], check=True)
for f in (js, cjs, body, out / "_cover.pdf"): f.unlink()
print(final)
