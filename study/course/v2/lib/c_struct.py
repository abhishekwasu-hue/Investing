"""c_struct.py - v2 shared helpers for Ch15-Ch17 (agent C): structure state, RSI divergence (method rule), Bollinger on an EMA.

Sources: CHART_READER_METHOD s.3 (RSI divergence, DECISIONS 65), method_pack s.1 (Dow structure), KB conventions (pivot k = 2-3),
Trend Strategist 1.5 (Bollinger around an exponential MA). No reading thresholds: comparisons only.
"""
import os, sys
import numpy as np, pandas as pd
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import c_swings as CS

PIVOT_K = 3   # KB conventions: a pivot is confirmed only after k = 2-3 candles (upper end used)


def fractal_pivots(df, k=PIVOT_K):
    """Confirmed swing highs / lows (k bars each side). A pivot at i is known at bar i + k (closed bars)."""
    h, l = df.high.values, df.low.values; ph, pl = [], []
    for i in range(k, len(df) - k):
        if h[i] == max(h[i - k:i + k + 1]): ph.append(i)
        if l[i] == min(l[i - k:i + k + 1]): pl.append(i)
    return ph, pl


def rsi_divergences(df, rsi, k=PIVOT_K):
    """CRM s.3 rule on the latest two CONSECUTIVE pushes (consecutive confirmed pivots of the same kind):
    bearish = price higher high, or equal high (push 2 trades into push 1's wick-to-body band), with RSI at push 2 STRICTLY lower
    than RSI at push 1; bullish = mirror. Equal RSI = no divergence. No bar-distance, RSI-difference or RSI-zone filter.
    Returns dicts {side, p1, p2, known} (side +1 bullish, -1 bearish; known = bar index at which push 2 is confirmed)."""
    o, c, h, l = df.open.values, df.close.values, df.high.values, df.low.values
    r = rsi.values; ph, pl = fractal_pivots(df, k); out = []
    for p1, p2 in zip(ph, ph[1:]):
        body_top = max(o[p1], c[p1])
        if h[p2] >= body_top and np.isfinite(r[p1]) and np.isfinite(r[p2]) and r[p2] < r[p1]:
            out.append(dict(side=-1, p1=p1, p2=p2, known=p2 + k, equal=bool(h[p2] <= h[p1])))
    for p1, p2 in zip(pl, pl[1:]):
        body_bot = min(o[p1], c[p1])
        if l[p2] <= body_bot and np.isfinite(r[p1]) and np.isfinite(r[p2]) and r[p2] > r[p1]:
            out.append(dict(side=1, p1=p1, p2=p2, known=p2 + k, equal=bool(l[p2] >= l[p1])))
    return sorted(out, key=lambda x: x['known'])


def div_result(df, d):
    """What price did after the divergence was known (description, not a performance test):
    'turned' = a close beyond the opposite extreme between the two pushes, before price traded beyond push 2;
    'overrun' = price traded beyond push 2 first (the divergence did not stop the move). None = neither yet."""
    h, l, c = df.high.values, df.low.values, df.close.values
    a, b = d['p1'], d['p2']
    if d['side'] < 0:
        mid = l[a:b + 1].min(); ext = h[b]
        for j in range(d['known'] + 1, len(df)):
            if h[j] > ext: return 'overrun', j
            if c[j] < mid: return 'turned', j
    else:
        mid = h[a:b + 1].max(); ext = l[b]
        for j in range(d['known'] + 1, len(df)):
            if l[j] < ext: return 'overrun', j
            if c[j] > mid: return 'turned', j
    return None, None


def market_state(df, tf, degree=1):
    """Dow structure on approved-calibration swings (method_pack s.1): HH + HL = UP, LH + LL = DOWN; four new swings without a
    decision = RANGE; otherwise the state stays (a correction in progress does not change the trend). Per bar, using only pivots
    known at that bar. Returns a list of 'UP' / 'DOWN' / 'RANGE' / None."""
    piv = [p for p in CS.swings(df, tf, degree) if p[3] is not None]
    by_known = sorted(piv, key=lambda p: p[3])
    st = [None] * len(df); state = None; highs, lows = [], []; since = 0; k = 0
    for i in range(len(df)):
        while k < len(by_known) and by_known[k][3] <= i:
            p = by_known[k]; k += 1
            (highs if p[2] == 'H' else lows).append(p[1]); since += 1
            if len(highs) >= 2 and len(lows) >= 2:
                hh, hl = highs[-1] > highs[-2], lows[-1] > lows[-2]
                lh, ll = highs[-1] < highs[-2], lows[-1] < lows[-2]
                if hh and hl: state = 'UP'; since = 0
                elif lh and ll: state = 'DOWN'; since = 0
                elif since >= 4: state = 'RANGE'
        st[i] = state
    return st


def boll_ema(c, n=20, k=2):
    """Bollinger bands around an EXPONENTIAL moving average (Trend Strategist 1.5). n, k are general information (not from our library)."""
    m = c.ewm(span=n, adjust=False).mean(); sd = c.rolling(n).std(ddof=0); return m, m + k * sd, m - k * sd
