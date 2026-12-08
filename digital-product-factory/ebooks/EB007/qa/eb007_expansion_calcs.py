#!/usr/bin/env python3
"""EB007 expansion: every number in the new chapters is computed (and asserted) in c1.py to c5.py.
This file renders qa/src/*.md.tpl into manuscript/ chNN-*.md, substituting {{T:table}} (generated tables) and {{name}} (computed facts).
Usage:  python3 -I qa/eb007_expansion_calcs.py            -> run all assertions, write the new chapters into ../manuscript
        python3 -I qa/eb007_expansion_calcs.py --check    -> verify every placeholder resolved and every table appears in the manuscript
"""
import sys, re, io, contextlib
from pathlib import Path
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE))
with contextlib.redirect_stdout(io.StringIO()):
    import reg, c1, c2, c3, c4, c5
T, N = reg.T, reg.N
MS = HERE.parent / "manuscript"; SRC = HERE / "src"
def render(txt):
    def t(m):
        k = m.group(1)
        if k not in T: raise SystemExit(f"missing table {k}")
        return T[k].rstrip("\n")
    txt = re.sub(r"\{\{T:([a-z0-9_]+)\}\}", t, txt)
    def n(m):
        k = m.group(1)
        if k not in N: raise SystemExit(f"missing fact {k}")
        return str(N[k])
    return re.sub(r"\{\{([A-Za-z0-9_]+)\}\}", n, txt)
used = set()
for p in sorted(SRC.glob("*.md.tpl")):
    raw = p.read_text(); used |= set(re.findall(r"\{\{T:([a-z0-9_]+)\}\}", raw))
    out = reg._tt.process(render(raw)); assert "{{" not in out
    (MS / p.name[:-4]).write_text(out)
if "--check" in sys.argv:
    body = "\n".join(p.read_text() for p in MS.glob("*.md"))
    miss = [k for k, v in T.items() if v.rstrip("\n") not in body]
    unused = [k for k in T if k not in used]
    print(f"tables generated {len(T)}; verbatim in manuscript {len(T)-len(miss)}; missing {miss}; not used by any template {unused}")
    assert not miss
else:
    print("wrote", len(list(SRC.glob('*.md.tpl'))), "chapters; facts", len(N), "tables", len(T))
