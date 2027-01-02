"""c_swings.py - v2 swing source for Ch12-Ch17 (agent C).

Replaces the v1 "k x ATR" zigzag thresholds (W 2.5, D 2.5, 1H 3.0, 15M 3.0 ...) by the swings2 D1 / D2 calibration
(CHART_READER_METHOD s.3 "Calibration (Abhi, layer 1)"): a swing's significance is judged against the market's own normal
movement, sigma, at the scale Abhi chose (theta_D = k_D x sigma).

- k_D is read from the approved engine's own settings file (swings2/settings.py DEFAULTS["k"], read only, never edited).
- sigma = median bar range of the previous 20 bars of the same timeframe (swings2: median 15M range of the previous 20 sessions,
  the 09:15 bar left out). For 15M / 1H / 5M the swings2 form is used as is (previous 20 complete sessions, 09:15 bar left out);
  for D / W the same rule is applied to the timeframe's own bars (previous 20 bars).
- Directional change: a pivot is the running extreme once price has reversed from it by theta (raw high / low).
- KB convention: a pivot is known only after k = 2-3 candles; here known at max(crossing bar, pivot bar + 2). No look-ahead:
  every pivot carries c = the bar index at which it became known.
- D2 is built from the confirmed D1 pivots only (D2 is a subset of D1, as in swings2), crossing measured on raw bars.

Returned pivots are tuples (i, price, 'H'/'L', c) - the first three fields match the v1 ewlib zigzag tuples, so v1 code that reads
p[0], p[1], p[2] keeps working.
"""
import ast
import numpy as np
import pandas as pd

_S2 = '/home/claude/trade/swings2/settings.py'


def _k_from_engine():
    src = open(_S2, encoding='utf8').read()
    tree = ast.parse(src)
    for node in tree.body:
        if isinstance(node, ast.Assign) and any(getattr(t, 'id', '') == 'DEFAULTS' for t in node.targets):
            d = ast.literal_eval(node.value)
            return {int(k): float(v) for k, v in d['k'].items()}, int(d['sigma_sessions'])
    raise RuntimeError('swings2 DEFAULTS not found')


K, SIGMA_N = _k_from_engine()          # K[1] = D1, K[2] = D2 (Abhi calibration)
CONFIRM_K = 2                          # KB conventions: pivot confirmed only after k = 2-3 candles (lower end)


def sigma(df, tf):
    """Per-bar sigma known BEFORE the bar (no look-ahead)."""
    rng = (df.high - df.low).astype(float).values
    if tf in ('15M', '1H', '5M', '30M'):
        idx = df.index
        day = idx.normalize()
        first = (idx.hour == 9) & (idx.minute == 15)
        days = pd.Index(day.unique())
        med = {}
        for j, d in enumerate(days):
            prev = days[max(0, j - SIGMA_N):j]
            if len(prev) < SIGMA_N:
                # warm-up: use what exists (at least 3 sessions), else NaN
                if len(prev) < 3:
                    med[d] = np.nan; continue
            m = day.isin(prev) & ~first
            med[d] = float(np.median(rng[m])) if m.any() else np.nan
        return np.array([med[d] for d in day], float)
    s = pd.Series(rng).shift(1).rolling(SIGMA_N, min_periods=5).median().values
    return s


def _dc(h, l, thr):
    """Directional change on raw bars with per-bar threshold. Returns [(i, p, t, c)] confirmed pivots and the open extreme."""
    n = len(h); piv = []; d = 0; hi_i = lo_i = 0; ei = 0
    for i in range(1, n):
        t = thr[i]
        if not np.isfinite(t):
            if h[i] > h[hi_i]: hi_i = i
            if l[i] < l[lo_i]: lo_i = i
            continue
        if d == 0:
            if h[i] > h[hi_i]: hi_i = i
            if l[i] < l[lo_i]: lo_i = i
            if h[hi_i] - l[lo_i] >= t:
                if hi_i > lo_i: piv.append([lo_i, l[lo_i], 'L', i]); d = 1; ei = hi_i
                else: piv.append([hi_i, h[hi_i], 'H', i]); d = -1; ei = lo_i
            continue
        if d == 1:
            if h[i] >= h[ei]: ei = i
            elif h[ei] - l[i] >= t: piv.append([ei, h[ei], 'H', i]); d = -1; ei = i
        else:
            if l[i] <= l[ei]: ei = i
            elif h[i] - l[ei] >= t: piv.append([ei, l[ei], 'L', i]); d = 1; ei = i
    last = (ei, h[ei] if d == 1 else l[ei], 'H' if d == 1 else 'L', None)
    return piv, last


def _upper(h, l, lower, thr):
    """D(n+1) from confirmed D(n) pivots (D(n+1) is a subset of D(n)): a zigzag over the D(n) pivot path with theta_(n+1);
    the known bar is the first raw bar after the extreme where the reversal reaches theta (and not before the D(n) pivot is known)."""
    out = []; d = 0; hi = lo = None; ext = None
    for p in lower:
        i, pr, t, c = p
        th = thr[c] if np.isfinite(thr[c]) else np.inf
        if d == 0:
            if t == 'H' and (hi is None or pr >= hi[1]): hi = p
            if t == 'L' and (lo is None or pr <= lo[1]): lo = p
            if hi is not None and lo is not None and hi[1] - lo[1] >= th:
                if hi[0] > lo[0]: out.append(lo); d = 1; ext = hi
                else: out.append(hi); d = -1; ext = lo
            continue
        if d == 1:
            if t == 'H' and pr >= ext[1]: ext = p
            elif t == 'L' and ext[1] - pr >= th: out.append(ext); d = -1; ext = p
        else:
            if t == 'L' and pr <= ext[1]: ext = p
            elif t == 'H' and pr - ext[1] >= th: out.append(ext); d = 1; ext = p
    res = []
    for p in out:
        i, pr, t, c0 = p
        cb = c0
        for j in range(i + 1, len(h)):
            if not np.isfinite(thr[j]): continue
            if (t == 'H' and pr - l[j] >= thr[j]) or (t == 'L' and h[j] - pr >= thr[j]): cb = j; break
        res.append([i, pr, t, max(c0, cb)])
    return res, ext


def swings(df, tf, degree=1, keep_open=True):
    """Pivots of degree D0, D1 (default) or D2 for one timeframe. Tuples (i, price, 'H'/'L', known_at_bar).
    As in swings2: D0 = directional change on raw bars (theta_0); D(n+1) is built from the confirmed D(n) pivots."""
    key = (id(df), len(df), tf, degree, keep_open)
    if key in _CACHE: return _CACHE[key]
    h, l = df.high.values.astype(float), df.low.values.astype(float)
    sg = sigma(df, tf)
    piv, last = _dc(h, l, K[0] * sg)
    for d in range(1, degree + 1):
        piv, ext = _upper(h, l, piv, K[d] * sg)
        last = None
        if piv:   # open extreme beyond the last D2 pivot (raw bars)
            j0 = piv[-1][0] + 1
            if j0 < len(h):
                if piv[-1][2] == 'L':
                    e = j0 + int(np.argmax(h[j0:])); last = (e, h[e], 'H', None)
                else:
                    e = j0 + int(np.argmin(l[j0:])); last = (e, l[e], 'L', None)
    out = [(int(i), float(p), t, int(max(c, i + CONFIRM_K))) for i, p, t, c in piv]
    if keep_open and last is not None:
        out.append((int(last[0]), float(last[1]), last[2], None))
    _CACHE[key] = out
    return out


_CACHE = {}


def known(piv, bar):
    """Pivots known at the close of `bar` (no look-ahead)."""
    return [p for p in piv if p[3] is not None and p[3] <= bar]
