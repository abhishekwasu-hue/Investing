"""Render tpl/*.md (with {{key}} placeholders for computed tables and values) into ../../manuscript/. Usage (from factory root):
python3 -I ebooks/EB004/qa/expansion_src/gen.py [--check]"""
import re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import calcs
HERE = Path(__file__).resolve().parent; MS = HERE.parent.parent / "manuscript"
VALS = {**calcs.T, **{k: str(v) for k, v in calcs.N.items()}}
n = 0
for p in sorted((HERE / "tpl").glob("*.md")):
    t = p.read_text()
    keys = re.findall(r"\{\{(\w+)\}\}", t)
    missing = [k for k in keys if k not in VALS]
    assert not missing, (p.name, missing)
    out = re.sub(r"\{\{(\w+)\}\}", lambda m: VALS[m.group(1)], t)
    dest = MS / p.name
    if "--check" in sys.argv:
        assert dest.read_text() == out, f"{dest.name} differs from template + computed values"
    else:
        dest.write_text(out)
    n += 1
unused = [k for k in calcs.T if not any(f"{{{{{k}}}}}" in x.read_text() for x in (HERE / "tpl").glob("*.md"))]
print("rendered" if "--check" not in sys.argv else "checked", n, "files; computed tables not used:", unused)
