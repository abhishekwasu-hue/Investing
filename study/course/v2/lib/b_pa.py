"""v2 (agent B, ch07-ch11): import the v2 copy of pa.py with its data path pointed at the real data_pack.
Use `from b_pa import *` instead of `from pa import *` in v2 scripts of chapters 07-11."""
import os, sys
_HERE = os.path.dirname(os.path.abspath(__file__))
if _HERE not in sys.path: sys.path.insert(0, _HERE)
import pa as _pa
_pa.DP = os.path.join(os.path.dirname(os.path.dirname(_HERE)), 'data_pack')
from pa import *          # noqa: F401,F403
DP = _pa.DP
from b_rules import *     # noqa: F401,F403
