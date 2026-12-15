#!/usr/bin/env python3
"""YouTube thumbnails (1280x720), 2 variants (A/B) per episode, from the episode's "thumb" block.

Rules: HOOK_AND_THUMBNAIL_PLAN.md (viewer's problem as a mystery, 2-5 big words, one highlighted word,
never the scripture name). Background painted with SDXL (tools/gen_images_sdxl.py, same visual bible);
text laid out in HTML and rendered with Chromium (correct Devanagari shaping).

usage: make_thumbnail.py EP      -> output/ep001_thumb_A.png, output/ep001_thumb_B.png
"""
import json, os, subprocess, sys, html
from pathlib import Path

R = Path(__file__).resolve().parent.parent
ep = int(sys.argv[1])
E = json.load(open(R / f"episodes/ep{ep:03d}.json", encoding="utf-8"))
T = E["thumb"]
W = R / f"work/ep{ep:03d}"; W.mkdir(parents=True, exist_ok=True)
OUT = R / "output"; OUT.mkdir(exist_ok=True)

def background(key, prompt, seed, w=1280, h=720):
    bg = W / f"{key}.png"
    if not bg.exists():
        jobs = W / f"{key}_job.json"
        jobs.write_text(json.dumps([[key, prompt]], ensure_ascii=False))
        subprocess.run(["python3", str(R / "tools/gen_images_sdxl.py"), "--prompts", str(jobs), str(W),
                        "--seed", str(seed), "--w", str(w), "--h", str(h)], check=True)
    return bg


BG = {"A": background("thumb_bg", T["img"], ep * 1000 + 777)}
# variant B may carry its own picture (owner: attractive women on thumbnails; kept within YouTube's thumbnail policy:
# graceful, fully dressed, expression-focused, no sexualised pose or focus)
# portrait canvas placed on the left 60 % so the text panel on the right never covers the face
BG["B"] = background("thumb_bgB", T["imgB"], ep * 1000 + 778, 768, 720) if T.get("imgB") else BG["A"]


def mark(line, hl):
    s = html.escape(line)
    return s.replace(html.escape(hl), f'<span class="hl">{html.escape(hl)}</span>', 1) if hl else s


def fs(line, base):
    # shrink long lines so each stays on one line inside the 760px text box
    n = len(line)
    return base if n <= 14 else max(64, int(base * 14 / n))


for v in ("A", "B"):
    t = T[v]
    bg = BG[v]
    side = "left" if v == "A" else "right"
    page = W / f"thumb_{v}.html"
    page.write_text(f"""<!doctype html><html><head><meta charset="utf-8"><style>
html,body{{margin:0;width:1280px;height:720px;overflow:hidden;background:#000}}
.bg{{position:absolute;inset:0;{'right:470px;-webkit-mask-image:linear-gradient(to right,#000 72%,transparent);' if (v=='B' and T.get('imgB')) else ''}background:url('{bg.as_uri()}') center/cover}}
.shade{{position:absolute;inset:0;background:linear-gradient(to {'right' if side=='left' else 'left'},rgba(0,0,0,.82) 0%,rgba(0,0,0,.55) 45%,rgba(0,0,0,0) 75%)}}
.txt{{position:absolute;top:50%;transform:translateY(-50%);{side}:56px;width:{'760' if v=='A' else '600'}px;white-space:nowrap;text-align:{side};
  font-family:'Noto Sans Devanagari';font-weight:800;color:#fff;line-height:1.18;
  text-shadow:0 0 18px #000,4px 4px 0 #000,-2px -2px 0 #000}}
.l1{{font-size:{fs(t['l1'],92)}px}} .l2{{font-size:{fs(t['l2'],84)}px;color:#FFD23F}}
.hl{{color:#FF3B30}}
.bar{{display:inline-block;width:170px;height:12px;background:#FF3B30;margin:18px 0 0;border-radius:6px}}
</style></head><body><div class="bg"></div><div class="shade"></div>
<div class="txt"><div class="l1">{mark(t['l1'], t.get('hl',''))}</div><div class="l2">{mark(t['l2'], t.get('hl',''))}</div><div class="bar"></div></div>
</body></html>""", encoding="utf-8")
    dst = OUT / f"ep{ep:03d}_thumb_{v}.png"
    subprocess.run(["node", "/home/user/Investing/digital-product-factory/tools/render.js", "png", str(page), str(dst), "1280", "720"], check=True)
    print(dst)
