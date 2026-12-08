"""Writes the new EB003 chapters (11-19) and Appendix C into ../../manuscript from computed tables. Run: python3 gen.py"""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent))
import re
from h import tbl
import gen_a, gen_b, gen_c
OUT = pathlib.Path(__file__).resolve().parents[2] / "manuscript"
FILES = {"ch11-choosing-and-sequencing.md": gen_a.ch11, "ch12-testing-a-workflow.md": gen_a.ch12, "ch13-time-saved-and-cost.md": gen_a.ch13,
         "ch14-data-hygiene.md": gen_b.ch14, "ch15-failure-modes.md": gen_b.ch15, "ch16-running-and-maintaining.md": gen_b.ch16,
         "ch17-adapting-and-writing-cards.md": gen_c.ch17, "ch18-chaining-workflows.md": gen_c.ch18, "ch19-exercises-with-answer-keys.md": gen_c.ch19,
         "ap-C-workflow-finder-and-data-tiers.md": gen_c.apC}
def fix_tables(text):
    """Re-render every pipe table with content-based column widths (same helper as for computed tables)."""
    lines = text.split("\n"); out = []; i = 0
    while i < len(lines):
        if lines[i].startswith("|") and i + 1 < len(lines) and re.match(r"^\|[\s:|-]+\|$", lines[i + 1]):
            j = i
            while j < len(lines) and lines[j].startswith("|"): j += 1
            blk = lines[i:j]; cut = lambda l: [c.strip() for c in l.strip().strip("|").split("|")]
            head = cut(blk[0]); al = ["r" if c.endswith(":") and not c.startswith(":") else ("c" if c.startswith(":") and c.endswith(":") else "l") for c in cut(blk[1])]
            rows = [cut(l) for l in blk[2:]]
            assert all(len(r) == len(head) for r in rows), blk[0]
            out.append(tbl(head, rows, al).rstrip("\n")); i = j
        else: out.append(lines[i]); i += 1
    return "\n".join(out)

if __name__ == "__main__":
    tot = 0
    for name, fn in FILES.items():
        t = fix_tables(fn()); (OUT / name).write_text(t); w = len(t.split()); tot += w; print(name, w)
    print("total words", tot)
