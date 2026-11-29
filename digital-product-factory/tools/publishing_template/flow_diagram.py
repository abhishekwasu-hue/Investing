"""Original flow diagrams (SVG) for business books. Input: JSON spec per diagram; output: editable SVG in <book>/v2/diagrams/.
Diagrams show process logic only (conceptual). They present no data. Palette: shared multicolour system."""
import json, sys, html
from pathlib import Path
PAL = {"navy": ("#1B2A4A", "#E6EAF2"), "royal": ("#2F5DBA", "#E8EFFB"), "emerald": ("#1E8E5A", "#E7F5EE"),
       "purple": ("#6B3FA0", "#F1EBFA"), "orange": ("#E8772E", "#FDF0E6"), "gold": ("#D9A400", "#FFF6DA"), "red": ("#B3261E", "#FBE9E7")}
def esc(s): return html.escape(s, quote=True)
def wrap(text, n=26):
    words, lines, cur = text.split(), [], ""
    for w in words:
        if len(cur) + len(w) + 1 > n and cur: lines.append(cur); cur = w
        else: cur = (cur + " " + w).strip()
    if cur: lines.append(cur)
    return lines[:4]
def render(spec, outdir):
    steps = spec["steps"]; per_row = 3 if len(steps) != 4 else 4
    bw, bh, gap = 200 if per_row == 3 else 165, 118, 34
    rows = (len(steps) + per_row - 1) // per_row
    W = 40 + per_row * bw + (per_row - 1) * gap; H = 110 + rows * (bh + 46) + 40
    body = []
    body.append(f'<text x="24" y="34" font-family="Arial" font-size="17" font-weight="700" fill="#1B2A4A">{esc(spec["title"])}</text>')
    body.append(f'<text x="24" y="56" font-family="Arial" font-size="12" fill="#4A5366">{esc(spec.get("subtitle",""))}</text>')
    pos = []
    for i, s in enumerate(steps):
        r, c = divmod(i, per_row)
        x = 20 + c * (bw + gap); y = 80 + r * (bh + 46)
        pos.append((x, y)); col, tint = PAL[s.get("color", "royal")]
        body.append(f'<rect x="{x}" y="{y}" width="{bw}" height="{bh}" rx="10" fill="{tint}" stroke="{col}" stroke-width="2"/>')
        body.append(f'<text x="{x+12}" y="{y+24}" font-family="Arial" font-size="13" font-weight="700" fill="{col}">{i+1}. {esc(s["title"])}</text>')
        for k, line in enumerate(wrap(s.get("text", ""), 22 if per_row == 4 else 26)):
            body.append(f'<text x="{x+12}" y="{y+46+k*16}" font-family="Arial" font-size="12" fill="#1E2433">{esc(line)}</text>')
    for i in range(len(steps) - 1):
        (x1, y1), (x2, y2) = pos[i], pos[i + 1]
        if y1 == y2:
            ax, ay, bx, by = x1 + bw + 2, y1 + bh / 2, x2 - 2, y2 + bh / 2
        else:
            ax, ay, bx, by = x1 + bw / 2, y1 + bh + 2, x2 + bw / 2, y2 - 2
        body.append(f'<line x1="{ax}" y1="{ay}" x2="{bx}" y2="{by}" stroke="#4A5366" stroke-width="2" marker-end="url(#ar)"/>')
    if spec.get("note"):
        body.append(f'<text x="24" y="{H-14}" font-family="Arial" font-size="11" font-style="italic" fill="#4A5366">{esc(spec["note"])}</text>')
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="{esc(spec["title"])}">'
           f'<defs><marker id="ar" markerWidth="10" markerHeight="10" refX="8" refY="5" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#4A5366"/></marker></defs>'
           f'<rect width="{W}" height="{H}" fill="#FFFFFF"/>' + "".join(body) + "</svg>\n")
    p = Path(outdir) / f"{spec['id']}.svg"; p.write_text(svg); return p
if __name__ == "__main__":
    spec_file, outdir = sys.argv[1], sys.argv[2]
    Path(outdir).mkdir(parents=True, exist_ok=True)
    for spec in json.loads(Path(spec_file).read_text()):
        print("wrote", render(spec, outdir))
