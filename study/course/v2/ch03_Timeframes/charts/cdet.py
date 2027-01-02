"""Candle-pattern detectors used for chapter 02 (all thresholds are reference values)."""
from pa_common import *
SETS = [('NIFTY', 'W'), ('NIFTY', 'D'), ('BANKNIFTY', 'W'), ('BANKNIFTY', 'D'), ('BANKNIFTY', '1H'), ('NIFTY', '15M'), ('BANKNIFTY', '15M')]
def series(sym, tf):
    return ld(f'{sym}_{tf}')
def feats(df):
    o, h, l, c = [df[k].values for k in 'open high low close'.split()]
    rng = h - l; body = np.abs(c - o); up = h - np.maximum(o, c); lo = np.minimum(o, c) - l
    ar = pd.Series(rng).rolling(20).mean().shift(1).values
    cp = np.where(rng > 0, (c - l) / np.where(rng > 0, rng, 1), 0.5)
    ll = pd.Series(l).rolling(20).min().shift(1).values; hh = pd.Series(h).rolling(20).max().shift(1).values
    return o, h, l, c, rng, body, up, lo, ar, cp, ll, hh
def detect(df):
    o, h, l, c, rng, body, up, lo, ar, cp, ll, hh = feats(df)
    out = []
    for i in range(22, len(df)):
        if not ar[i] > 0: continue
        lowlvl = min(l[i], l[i - 1]) <= ll[i - 1] + 0.15 * ar[i]   # at / near a 20-bar low (support test)
        hilvl = max(h[i], h[i - 1]) >= hh[i - 1] - 0.15 * ar[i]
        big = rng[i] >= 0.9 * ar[i]
        if lowlvl and big and lo[i] >= 2 * body[i] and up[i] <= 0.25 * rng[i] and cp[i] >= 0.6: out.append((i, 'Hammer', 'up'))
        if hilvl and big and up[i] >= 2 * body[i] and lo[i] <= 0.25 * rng[i] and cp[i] <= 0.4: out.append((i, 'Shooting star', 'dn'))
        if (lowlvl or hilvl) and body[i] <= 0.1 * rng[i] and rng[i] >= 0.8 * ar[i] and 0.3 <= cp[i] <= 0.7:
            out.append((i, 'Doji', 'up' if lowlvl else 'dn'))
        if lowlvl and c[i - 1] < o[i - 1] and c[i] > o[i] and o[i] <= c[i - 1] and c[i] >= o[i - 1] and body[i] >= 1.1 * body[i - 1] and big: out.append((i, 'Bullish engulfing', 'up'))
        if hilvl and c[i - 1] > o[i - 1] and c[i] < o[i] and o[i] >= c[i - 1] and c[i] <= o[i - 1] and body[i] >= 1.1 * body[i - 1] and big: out.append((i, 'Bearish engulfing', 'dn'))
        if h[i] <= h[i - 1] and l[i] >= l[i - 1] and rng[i - 1] >= 1.0 * ar[i]:
            pl = l[i - 1] <= ll[i - 1] + 0.15 * ar[i]; ph = h[i - 1] >= hh[i - 1] - 0.15 * ar[i]
            if pl and c[i - 1] < o[i - 1]: out.append((i, 'Inside bar', 'up'))
            if ph and c[i - 1] > o[i - 1]: out.append((i, 'Inside bar', 'dn'))
        if h[i] > h[i - 1] and l[i] < l[i - 1] and rng[i] >= 1.3 * ar[i]:
            if lowlvl and cp[i] >= 0.75: out.append((i, 'Outside bar', 'up'))
            if hilvl and cp[i] <= 0.25: out.append((i, 'Outside bar', 'dn'))
        if rng[i] >= 1.1 * ar[i] and rng[i - 1] >= 1.1 * ar[i]:
            if lowlvl and cp[i - 1] <= 0.2 and c[i - 1] < o[i - 1] and cp[i] >= 0.8 and c[i] > o[i] and c[i] >= o[i - 1] - 0.15 * rng[i - 1]: out.append((i, 'Two-bar reversal', 'up'))
            if hilvl and cp[i - 1] >= 0.8 and c[i - 1] > o[i - 1] and cp[i] <= 0.2 and c[i] < o[i] and c[i] <= o[i - 1] + 0.15 * rng[i - 1]: out.append((i, 'Two-bar reversal', 'dn'))
    return out
def outcome(df, i, side, N=10, k=2.0, two=False):
    """held: price travels k x avg range from the pattern close before any close beyond the pattern extreme; failed: the opposite.
    Pattern extreme = low/high of the pattern (both bars for two-bar patterns)."""
    o, h, l, c, rng, body, up, lo, ar, cp, ll, hh = feats(df)
    ext = (min(l[i], l[i - 1]) if two else l[i]) if side == 'up' else (max(h[i], h[i - 1]) if two else h[i])
    for m in range(i + 1, min(len(df), i + N + 1)):
        if side == 'up':
            if c[m] < ext: return 'failed', m, ext
            if h[m] - c[i] >= k * ar[i]: return 'held', m, ext
        else:
            if c[m] > ext: return 'failed', m, ext
            if c[i] - l[m] >= k * ar[i]: return 'held', m, ext
    return 'open', None, ext
TWO = {'Bullish engulfing', 'Bearish engulfing', 'Inside bar', 'Outside bar', 'Two-bar reversal'}
if __name__ == '__main__':
    from collections import Counter
    for sym, tf in SETS:
        df = series(sym, tf); R = detect(df); cnt = Counter()
        for i, nm, sd in R:
            oc, m, ext = outcome(df, i, sd, two=nm in TWO); cnt[(nm, oc)] += 1
            print(sym, tf, nm, sd, df.index[i], oc, (m - i) if m else '')
        print('##', sym, tf, sorted(cnt.items()))
