"""Ch09 v2 VSA scanner on futures data. The signal definitions are the book's (Master the Markets); every size is read by
comparison only (T5V / CRM §3: no multiplier, no N-bar average): a bar's spread and volume are compared with the earlier
candles of its own leg (legs from confirmed swings, swing scale = chart setting). Words:
  spread / volume  'ultra' = larger than every earlier candle of the leg, 'wide' / 'high' = above the leg's per-bar average,
                   'narrow' / 'low' = below it;  volume 'below the previous two' = MTM's no-demand / no-supply test;
  close            K9 close location: high (CL >= 0.6), low (CL <= 0.4), middle;
  new high ground  beyond the last confirmed swing high (the pool, K5); 'after a rise / fall' = the bar's own leg direction and
                   the structure (last two confirmed highs and lows).
Muhurat / weekend special sessions are left out of the daily data (owner default 4: a data-handling note, not a reading rule).
Outcome (owner default 5, our measurement setting): 'held' if a close 1 ATR in the signal's direction comes before a close
beyond the signal candle, within 10 bars."""
import sys
sys.path.insert(0, '/home/claude/trade-data/research/course/v2/ch09_VSA/charts')
sys.path.insert(0, '/home/claude/trade-data/research/course/v2/lib')
from pa_common import load, atr, np, pd
import pa as _pa
import b_pa  # noqa
from b_rules import leg_bars, rel, CL, close_word, trend_at, last_swing, pool_event, known

K = {'NIFTY_FUT_D': 2.0, 'NIFTY_FUT_5M': 2.0, 'BANKNIFTY_FUT_5M_v': 2.0}   # swing scale (chart setting)
OUT_K, OUT_ATR = 10, 1.0                                                  # outcome rule (owner default 5: our measurement)


def classify(df, k):
    d = df.copy()
    if d.index[0].hour == 0: d = d[d.index.dayofweek < 5]     # special weekend sessions left out (data note)
    d['spread'] = d.high - d.low
    d['up'] = d.close > d.close.shift(1)
    d['v1'] = d.volume.shift(1); d['v2'] = d.volume.shift(2)
    d['atr'] = atr(d)
    d['first'] = False
    if d.index[0].hour != 0:
        d['first'] = d.index.normalize() != pd.Series(d.index.normalize(), index=d.index).shift(1)
    P = _pa.zigzag(d, k)
    sw, vw, legdir, lh, ll, ph, pl_, tr = [], [], [], [], [], [], [], []
    sp = d.spread.values; vo = d.volume.values.astype(float); h = d.high.values; l = d.low.values
    for i in range(len(d)):
        ref = leg_bars(P, i)
        r1 = rel(sp, i, ref); r2 = rel(vo, i, ref)
        sw.append({'largest': 'ultra', 'above': 'wide', 'below': 'narrow', 'smallest': 'narrow', 'na': 'na'}[r1])
        vw.append({'largest': 'ultra', 'above': 'high', 'below': 'low', 'smallest': 'low', 'na': 'na'}[r2])
        ls = last_swing(P, i)
        legdir.append(None if ls is None else ('up' if ls['t'] == 'L' else 'down'))
        lh.append(h[ref].max() if len(ref) else np.nan); ll.append(l[ref].min() if len(ref) else np.nan)
        a = last_swing(P, i - 1, 'H'); b = last_swing(P, i - 1, 'L')
        ph.append(np.nan if a is None else a['p']); pl_.append(np.nan if b is None else b['p'])
        tr.append(trend_at(P, i))
    d['sw'], d['vw'], d['leg'], d['leghi'], d['leglo'], d['poolH'], d['poolL'], d['trend'] = sw, vw, legdir, lh, ll, ph, pl_, tr
    d['cl'] = [CL(d, i) for i in range(len(d))]
    d['cw'] = [close_word(d, i) for i in range(len(d))]
    d.attrs['piv'] = P
    return d


def outcome(d, i, bull, k=OUT_K):
    c = d.close.values; a = d.atr.values[i]; lo, hi = d.low.values[i], d.high.values[i]
    for j in range(i + 1, min(len(d), i + 1 + k)):
        if bull:
            if c[j] < lo: return 'failed', j
            if c[j] >= c[i] + OUT_ATR * a: return 'held', j
        else:
            if c[j] > hi: return 'failed', j
            if c[j] <= c[i] - OUT_ATR * a: return 'held', j
    return 'open', None


def scan(name, k=None):
    d = classify(load(name), k or K[name]); P = d.attrs['piv']; out = []
    R = d.reset_index(); vol = d.volume.values; hh = d.high.values; ll_ = d.low.values; cc = d.close.values
    for i in range(30, len(d) - 1):
        r = R.iloc[i]
        if r['first'] or r.vw == 'na': continue
        sig = []
        lowv2 = r.volume < r.v1 and r.volume < r.v2
        hiV = r.vw in ('high', 'ultra'); wide = r.sw in ('wide', 'ultra')
        # weakness
        if r.up and r.sw == 'narrow' and lowv2 and r.leg == 'up': sig.append(('No demand', False))
        if r.high > r.poolH and r.close < r.poolH and wide and r.cw == 'low' and hiV: sig.append(('Up-thrust', False))
        if r.trend == 'up' and r.high > r.leghi and r.sw == 'ultra' and r.vw == 'ultra' and r.cl < 0.6: sig.append(('Buying climax', False))
        if r.up and hiV and r.sw == 'narrow' and r.leg == 'up' and r.high >= r.leghi: sig.append(('Effort no result (up)', False))
        # strength
        if (not r.up) and r.sw == 'narrow' and lowv2 and r.trend == 'up' and r.leg == 'down': sig.append(('No supply', True))
        if r.low < r.poolL and r.close > r.poolL and wide and r.cw == 'high' and hiV: sig.append(('Reverse up-thrust', True))
        if (not r.up) and r.leg == 'down' and r.vw == 'ultra' and r.cw == 'high': sig.append(('Stopping volume', True))
        if r.trend == 'down' and r.low < r.leglo and r.sw == 'ultra' and r.vw == 'ultra' and r.cl > 0.4: sig.append(('Selling climax', True))
        if (not r.up) and wide and r.cw == 'low' and r.vw == 'low' and r.volume < r.v1: sig.append(('Falling pressure', True))
        if (not r.up) and hiV and r.sw == 'narrow' and r.leg == 'down' and r.low <= r.leglo: sig.append(('Effort no result (down)', True))
        # test: a down-move into an earlier high-volume (largest of its leg) bar's range, low volume, close high (MTM)
        if r.low < cc[i - 1] and r.vw == 'low' and lowv2 and r.cw == 'high':
            ps = [p for p in known(P, i) if p['i'] < i]
            s0 = ps[-2]['i'] if len(ps) >= 2 else 0
            hv = [j for j in range(s0, i - 1) if R.vw.iloc[j] == 'ultra']
            if any(ll_[j] <= r.high and hh[j] >= r.low for j in hv): sig.append(('Test', True))
        # absorption (book reading): wide up-bar closing through resistance (last confirmed swing high), high volume, close high
        if r.up and wide and r.close > r.poolH and cc[i - 1] <= r.poolH and hiV and r.cw == 'high': sig.append(('Absorption', True))
        # shake-out: uptrend, wide down-bar below the last swing low (pool), back inside before any swing forms below (K5)
        if r.trend == 'up' and (not r.up) and wide and r.low < r.poolL:
            pe = pool_event(d, P, r.poolL, False, i, len(d))
            if pe and pe['bar'] == i and pe['kind'] in ('sweep', 'failed_breakout'): sig.append(('Shake-out', True, pe['known']))
        for s in sig:
            nm, bull = s[0], s[1]; known_at = s[2] if len(s) > 2 else i
            oc, j = outcome(d, known_at, bull)
            out.append(dict(sig=nm, bull=bull, ds=name, i=i, known=known_at, date=str(d.index[i]), outcome=oc, kres=j, sw=r.sw, vw=r.vw, cw=r.cw,
                            cl=round(float(r.cl), 2)))
    return out, d


if __name__ == '__main__':
    import collections
    for nm in K:
        r, d = scan(nm)
        print(nm, len(d), sorted(collections.Counter((x['sig'], x['outcome']) for x in r).items()))
