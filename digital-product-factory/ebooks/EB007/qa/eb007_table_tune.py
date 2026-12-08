"""Set relative column widths of Markdown pipe tables (pandoc uses the dash counts of the separator row) so that no word is broken
across lines. Only the separator row changes; cell text is untouched. Idempotent.
usage: python3 -I eb006_table_tune.py <manuscript-dir>"""
import re, sys
from pathlib import Path
SEP = re.compile(r"^\|(\s*:?-+:?\s*\|)+\s*$")
def cells(line):
    return [c.strip() for c in line.strip().strip("|").split("|")]
def strip_md(s): return re.sub(r"[*_`]", "", s)
def tune(rows, seps):
    n = len(seps); W = []
    for i in range(n):
        col = [strip_md(r[i]) if i < len(r) else "" for r in rows]
        longest = max((len(w) * (1.9 if k == 0 else 1.0) for k, c in enumerate(col) for w in c.split()), default=1)
        avg = sum(len(c) for c in col) / max(1, len(col))
        w = max(longest * 1.4 + 4, min(avg, 26))
        if i == 0: w = max(w, max((len(strip_md(x)) for x in col if len(strip_md(x).split()) == 1), default=0) * 3.6 + 6)
        W.append(w)
    out = []
    for w, s in zip(W, seps):
        d = max(3, round(w * 2))
        left = ":" if s.startswith(":") else ""; right = ":" if s.endswith(":") else ""
        out.append(left + "-" * d + right)
    return "|" + "|".join(out) + "|"
def process(text):
    lines = text.split("\n"); i = 0; res = []; in_code = False
    while i < len(lines):
        ln = lines[i]
        if ln.startswith("```"): in_code = not in_code
        if not in_code and ln.startswith("|") and i + 1 < len(lines) and SEP.match(lines[i + 1]):
            j = i + 2
            while j < len(lines) and lines[j].startswith("|"): j += 1
            block = lines[i:j]
            rows = [cells(block[0])] + [cells(b) for b in block[2:]]
            seps = [c.strip() for c in lines[i + 1].strip().strip("|").split("|")]
            res += [block[0], tune(rows, seps)] + block[2:]; i = j; continue
        res.append(ln); i += 1
    return "\n".join(res)
if __name__ == "__main__":
    for p in sorted(Path(sys.argv[1]).glob("*.md")):
        s = p.read_text(); t = process(s)
        if t != s: p.write_text(t)
