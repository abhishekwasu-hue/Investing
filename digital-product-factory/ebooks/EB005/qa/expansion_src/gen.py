"""Runner: python3 gen.py [--write]  -> computes every number (asserts inside gen_*.py), fills {{placeholders}}, writes manuscript chapters."""
import re, sys, importlib
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import h
MS = Path(__file__).resolve().parents[2] / "manuscript"
MODS = [m for m in ("gen_a", "gen_b", "gen_c", "gen_d", "gen_e") if (Path(__file__).parent / f"{m}.py").exists()]
files = {}
for m in MODS:
    mod = importlib.import_module(m)
    files.update(mod.C)
used = set()
def fill(t, name):
    def rep(m):
        k = m.group(1)
        if k not in h.V: raise SystemExit(f"{name}: missing value {k}")
        used.add(k); return h.V[k]
    return re.sub(r"\{\{(\w+)\}\}", rep, t)
ORIG = Path(__file__).resolve().parent / "orig"
mod_e = importlib.import_module("gen_e")
for name in sorted(set(mod_e.REP) | set(mod_e.EXP) | set(mod_e.APPEND)):
    t = (ORIG / name).read_text()
    for old, new in mod_e.REP.get(name, []):
        assert t.count(old) == 1, (name, old[:60]); t = t.replace(old, new)
    for marker, ins in mod_e.EXP.get(name, []):
        assert t.count("\n" + marker + "\n") == 1, (name, marker)
        t = t.replace("\n" + marker + "\n", "\n" + ins.rstrip() + "\n\n" + marker + "\n")
    t += mod_e.APPEND.get(name, "")
    files[name] = t
tot = 0
for name, tpl in sorted(files.items()):
    txt = fill(tpl, name).strip() + "\n"
    assert "{{" not in txt
    words = len(re.sub(r"[|\-:]+", " ", txt).split())
    tot += words
    if "--write" in sys.argv: (MS / name).write_text(txt)
    print(f"{name}: {words} words")
unused = set(h.V) - used
print("total words", tot, "| unused values:", sorted(unused))
