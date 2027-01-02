"""v2 rule primitives for chapters 07-11 (agent B). Written from the method's comparison wording:
- Equal (CRM §3, T4 C-13): the later extreme reaches the earlier swing candle's own wick-to-body band, not beyond it.
- Broken (K4 / K6.5 / T4): a close beyond AND a swing formed beyond, with no close back inside between them.
  A close that comes back inside first = fakeout (failed breakout, K11.16). A wick beyond with the close inside = sweep (K5).
- Volume / spread read by comparison only (T5V, CRM §3): the bar against the earlier candles of its own leg.
- Close location CL = (C - L) / (H - L) (K9); a directional close = CL >= 0.6 in the bar's direction (K9).
Pivots are dicts {i, p, t ('H'/'L'), c (bar where the swing became known)} as returned by pa.zigzag.
Every function uses only pivots with c <= the bar being judged (no look-ahead)."""
import numpy as np


def arrs(df):
    return df.open.values, df.high.values, df.low.values, df.close.values


def known(piv, t):
    return [p for p in piv if p['c'] <= t]


def lvl_at(lvl, k):
    return lvl(k) if callable(lvl) else lvl


# ---------------------------------------------------------------- equal / short / beyond (C-13)
def wtb_band(df, i, side):
    o, h, l, c = arrs(df)
    return (max(o[i], c[i]), h[i]) if side == 'H' else (l[i], min(o[i], c[i]))


def compare_extreme(df, i1, p2, side):
    """Later extreme p2 against the earlier swing candle i1 (side 'H' = tops, 'L' = bottoms)."""
    lo, hi = wtb_band(df, i1, side)
    if side == 'H':
        if p2 > hi: return 'beyond'
        return 'equal' if p2 >= lo else 'short'
    if p2 < lo: return 'beyond'
    return 'equal' if p2 <= hi else 'short'


# ---------------------------------------------------------------- break states
def break_state(df, piv, lvl, up, start, stop=None, retry=False):
    """Walk from bar `start`. up=True: a break upward through lvl (number or callable bar -> price).
    Returns dict(state='broken'|'fakeout'|'beyond'|None, close=bar of the close beyond, back=bar of the close back inside,
    swing=pivot formed beyond, known=bar when the state is known, fakeouts=[earlier fakeout close bars])."""
    o, h, l, c = arrs(df); n = len(df) if stop is None else min(len(df), stop)
    fakes = []
    k = start
    while k < n:
        cb = next((m for m in range(k, n) if ((c[m] > lvl_at(lvl, m)) if up else (c[m] < lvl_at(lvl, m)))), None)
        if cb is None: return dict(state=None, fakeouts=fakes)
        sw = next((q for q in piv if q['i'] > cb and q['t'] == ('L' if up else 'H') and
                   ((q['p'] > lvl_at(lvl, q['i'])) if up else (q['p'] < lvl_at(lvl, q['i'])))), None)
        lim = sw['i'] if sw else n
        back = next((m for m in range(cb + 1, min(lim, n)) if ((c[m] <= lvl_at(lvl, m)) if up else (c[m] >= lvl_at(lvl, m)))), None)
        if back is not None:
            if not retry: return dict(state='fakeout', close=cb, back=back, known=back, fakeouts=fakes)
            fakes.append((cb, back)); k = back + 1; continue
        if sw is None or sw['c'] >= n: return dict(state='beyond', close=cb, fakeouts=fakes)
        return dict(state='broken', close=cb, swing=sw, known=sw['c'], fakeouts=fakes)
    return dict(state=None, fakeouts=fakes)


def pool_event(df, piv, pool, up, start, stop=None):
    """Price goes beyond a pool (up=True: above a high pool). sweep = wick beyond, close back inside on that bar;
    failed_breakout = close beyond, then a close back inside before any swing formed beyond (K5, K11.16);
    accepted = close beyond and a swing formed beyond (K5: acceptance, not a sweep)."""
    o, h, l, c = arrs(df); n = len(df) if stop is None else min(len(df), stop)
    j = next((m for m in range(start, n) if ((h[m] > pool) if up else (l[m] < pool))), None)
    if j is None: return None
    if (c[j] <= pool) if up else (c[j] >= pool): return dict(kind='sweep', bar=j, known=j)
    bs = break_state(df, piv, pool, up, j, stop)
    if bs['state'] == 'fakeout': return dict(kind='failed_breakout', bar=j, known=bs['back'], back=bs['back'])
    if bs['state'] == 'broken': return dict(kind='accepted', bar=j, known=bs['known'], swing=bs['swing'])
    return dict(kind='open', bar=j, known=None)


# ---------------------------------------------------------------- structure
def trend_at(piv, t):
    ps = known(piv, t)
    hs = [p for p in ps if p['t'] == 'H'][-2:]; ls = [p for p in ps if p['t'] == 'L'][-2:]
    if len(hs) < 2 or len(ls) < 2: return 'unknown'
    if hs[1]['p'] > hs[0]['p'] and ls[1]['p'] > ls[0]['p']: return 'up'
    if hs[1]['p'] < hs[0]['p'] and ls[1]['p'] < ls[0]['p']: return 'down'
    return 'range'


def last_swing(piv, t, kind=None):
    ps = [p for p in known(piv, t) if kind is None or p['t'] == kind]
    return ps[-1] if ps else None


def leg_bars(piv, i, min_bars=2):
    """Earlier candles of bar i's own leg: from the last swing known at i up to i-1 (two legs if that leg is too short)."""
    ps = [p for p in piv if p['c'] <= i and p['i'] < i]
    if not ps: return list(range(max(0, i - 20), i))
    s = ps[-1]['i']
    if i - s - 1 < min_bars and len(ps) > 1: s = ps[-2]['i']
    return list(range(s + 1, i)) if i - s - 1 >= 1 else [s]


def rel(x, i, ref):
    """Compare x[i] with x over the reference bars: 'largest' (above every one), 'above' (above their per-bar average),
    'below' (below the average), 'smallest' (below every one)."""
    v = np.asarray(x, float)[ref]
    v = v[np.isfinite(v)]
    if len(v) == 0: return 'na'
    xi = float(x[i])
    if xi > v.max(): return 'largest'
    if xi < v.min(): return 'smallest'
    return 'above' if xi > v.mean() else 'below'


def CL(df, i):
    o, h, l, c = arrs(df); r = h[i] - l[i]
    return 0.5 if r <= 0 else (c[i] - l[i]) / r


def close_word(df, i):
    """K9: directional close CL >= 0.6 -> 'high'; mirror (1 - CL >= 0.6) -> 'low'; else 'middle'."""
    x = CL(df, i)
    return 'high' if x >= 0.6 else ('low' if x <= 0.4 else 'middle')


def MR(df, i, n=20):
    """KB unit MR = median (high - low) of the last 20 CLOSED candles, current candle excluded."""
    h, l = df.high.values, df.low.values
    a = max(0, i - n)
    return float(np.median(h[a:i] - l[a:i])) if i > a else float(h[i] - l[i])


def fmt(v):
    return f"{v:,.0f}"
