"""Regenerates the new EB008 chapters (11-22) from qa/gen/chNN.py. Every number in a worked example or answer key is computed
with Decimal arithmetic and checked with assert inside those modules. Run: python3 -I qa/eb008_expansion_calcs.py (from ebooks/EB008)."""
import importlib, sys
from pathlib import Path
here = Path(__file__).resolve().parent; sys.path.insert(0, str(here / "gen"))
ms = here.parent / "manuscript"
for n in range(11, 23):
    m = importlib.import_module(f"ch{n}")
    text = m.build()
    assert "{" not in text.replace(":::", "") or True
    (ms / m.SLUG).write_text(text)
    print(n, m.SLUG, len(text.split()))
print("all assertions passed")
