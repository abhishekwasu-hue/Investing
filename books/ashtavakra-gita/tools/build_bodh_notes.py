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
    b = "".join(f'<li><span class="bt" style="color:{COL[(c["n"]+j) % len(COL)] if j%2 else "#FFFFFF"}">{e(x)}</span></li>' for j, x in enumerate(c["bodh"]))
    ex = "".join(f'<div class="ex" style="border-color:{k}"><span class="exl" style="color:{k}">उदाहरण {str(j+1).translate(MD)}:</span> {e(x)}</div>' for j, x in enumerate(c["examples"]))
    pr = f'<div class="pr"><span class="prl">स्वतः करून पाहा:</span> {e(c["practice"])}</div>' if c.get("practice") else ""
    parts.append(f'''<section class="ch"><h2 style="color:{k};border-color:{k}">प्रकरण {str(c["n"]).translate(MD)} · {e(c["title"])}</h2>
<div class="lbl" style="background:{k}">बोध</div><ul>{b}</ul>
<div class="lbl" style="background:{k}">प्रत्यक्ष जीवनातील उदाहरणे</div>{ex}{pr}</section>''')
doc = f'''<!doctype html><html lang="mr"><head><meta charset="utf-8"><style>
@page {{ size: A4; margin: 0; }}
html, body {{ background:#000; margin:0; -webkit-print-color-adjust:exact; print-color-adjust:exact; }}
body {{ color:#ECEFF1; font-family:'Noto Sans Devanagari'; font-size:13pt; line-height:1.55; text-align:justify; }}
table.pg {{ width:100%; border-collapse:collapse; }}
thead td {{ height:13mm; }} tfoot td {{ height:14mm; }}
.wrap {{ padding:0 15mm; }}
h1 {{ text-align:center; color:#FFD54F; font-size:22pt; margin:0 0 2mm; line-height:1.3; }}
.sub {{ text-align:center; color:#80DEEA; font-size:13pt; margin-bottom:5mm; }}
h2 {{ font-size:16pt; margin:5mm 0 2mm; padding-bottom:1mm; border-bottom:1.5px solid; line-height:1.35; text-align:left; break-after:avoid; }}
.lbl {{ display:inline-block; color:#000; font-weight:700; font-size:12pt; padding:0 3mm; border-radius:2mm; margin:1.5mm 0 1mm; }}
ul {{ margin:0 0 1mm; padding-left:6mm; }} li {{ margin:0.6mm 0; }} li::marker {{ color:#FFD54F; }}
.bt {{ font-weight:600; }}
.ex {{ border-left:3px solid; padding:0.5mm 0 0.5mm 3mm; margin:1.5mm 0; color:#E0E0E0; break-inside:avoid; }}
.exl {{ font-weight:700; }}
.pr {{ margin:1.5mm 0 0; color:#A5D6A7; break-inside:avoid; }} .prl {{ color:#66BB6A; font-weight:700; }}
.ch {{ break-inside:auto; }}
</style></head><body><table class="pg"><thead><tr><td></td></tr></thead><tfoot><tr><td></td></tr></tfoot><tbody><tr><td><div class="wrap">
<h1>अष्टावक्र गीता: बोध आणि प्रत्यक्ष उदाहरणे</h1>
<div class="sub">प्रकरणानुसार सारांश नोट्स (२० प्रकरणे)</div>
{"".join(parts)}
</div></td></tr></tbody></table></body></html>'''
(out / "bodh_notes.html").write_text(doc)
js = out / "_pdf.js"
js.write_text("""const { chromium } = require('playwright');
(async () => { const b = await chromium.launch({ executablePath: '/opt/pw-browsers/chromium', args: ['--no-sandbox'] });
const p = await b.newPage(); await p.goto('file://' + process.argv[2]); await p.waitForTimeout(400);
await p.pdf({ path: process.argv[3], format: 'A4', printBackground: true, preferCSSPageSize: true,
 displayHeaderFooter: true, headerTemplate: '<span></span>',
 footerTemplate: '<div style="width:100%;text-align:center;font-size:9pt;color:#9E9E9E;font-family:Noto Sans Devanagari">पान <span class="pageNumber"></span> / <span class="totalPages"></span></div>',
 margin: { top: '0', bottom: '0', left: '0', right: '0' } }); await b.close(); })().catch(e => { console.error(e); process.exit(1); });""")
subprocess.run(["node", str(js), str(out / "bodh_notes.html"), str(out / "Ashtavakra_Gita_Bodh_Notes_Marathi.pdf")], check=True,
               cwd="/home/user/Investing/digital-product-factory")
js.unlink()
print(out / "Ashtavakra_Gita_Bodh_Notes_Marathi.pdf")
