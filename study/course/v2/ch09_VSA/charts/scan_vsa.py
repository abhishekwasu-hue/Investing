"""VSA bar classifier + signal detectors on futures data (NIFTY near-month futures daily, NIFTY / BANKNIFTY futures 5-minute).
Every bar is judged RELATIVE to its recent neighbours (20-bar averages, previous two bars). Outcome is read only from later bars.
All thresholds are teaching reference values."""
import sys
sys.path.insert(0, '/home/claude/trade-data/research/course/v2/ch09_VSA/charts')
from pa_common import *

N = 20
def classify(df):
    d = df.copy()
    if d.index[0].hour == 0: d = d[d.index.dayofweek < 5]   # drop special weekend sessions (muhurat etc.): tiny, unrepresentative volume
    d['spread'] = d.high - d.low
    d['savg'] = d.spread.rolling(N).mean().shift(1)
    d['vavg'] = d.volume.rolling(N).mean().shift(1)
    d['rs'] = d.spread / d.savg
    d['rv'] = d.volume / d.vavg
    d['cp'] = ((d.close - d.low) / d.spread.replace(0, np.nan)).fillna(0.5)
    d['up'] = d.close > d.close.shift(1)
    d['v1'] = d.volume.shift(1); d['v2'] = d.volume.shift(2)
    d['atr'] = atr(d)
    d['hh10'] = d.high.rolling(10).max().shift(1); d['ll10'] = d.low.rolling(10).min().shift(1)
    d['hh40'] = d.high.rolling(40).max().shift(1); d['ll40'] = d.low.rolling(40).min().shift(1)
    d['hh20'] = d.high.rolling(20).max().shift(1); d['ll20'] = d.low.rolling(20).min().shift(1)
    d['mom10'] = (d.close - d.close.shift(10)) / d.atr
    d['mom20'] = (d.close - d.close.shift(20)) / d.atr
    d['first'] = False
    if d.index[0].hour != 0:
        d['first'] = d.index.normalize() != pd.Series(d.index.normalize(), index=d.index).shift(1)
    return d

def outcome(d, i, bull, k=10):
    """bull signal: 'held' if a close >= close_i + 1 ATR comes before a close below the signal low (within k bars); mirror for bear."""
    c = d.close.values; a = d.atr.values[i]
    lo, hi = d.low.values[i], d.high.values[i]
    for j in range(i + 1, min(len(d), i + 1 + k)):
        if bull:
            if c[j] < lo: return 'failed', j
            if c[j] >= c[i] + a: return 'held', j
        else:
            if c[j] > hi: return 'failed', j
            if c[j] <= c[i] - a: return 'held', j
    return 'open', None

def scan(name):
    d = classify(load(name)); out = []
    R = d.reset_index()
    for i in range(N + 22, len(d) - 1):
        r = R.iloc[i]
        if r['first']: continue
        sig = []
        lowv2 = r.volume < r.v1 and r.volume < r.v2
        # weakness
        if r.up and r.rs < 0.8 and lowv2 and r.mom10 > 1: sig.append(('No demand', False))
        if r.high > r.hh10 and r.rs > 1.2 and r.cp < 0.34 and r.rv > 1.2: sig.append(('Up-thrust', False))
        if r.mom20 > 4 and r.high >= r.hh40 and r.rs > 1.4 and r.rv > 1.8 and r.cp < 0.7: sig.append(('Buying climax', False))
        if r.up and r.rv > 1.6 and r.rs < 0.9 and r.mom10 > 2 and r.high >= r.hh20: sig.append(('Effort no result (up)', False))
        # strength
        if (not r.up) and r.rs < 0.9 and lowv2 and r.rv < 0.9 and r.cp >= 0.35 and r.mom20 > 1 and r.close < R.close.iloc[i - 3]: sig.append(('No supply', True))
        if r.low < r.ll10 and r.rs > 1.2 and r.cp > 0.66 and r.rv > 1.2: sig.append(('Reverse up-thrust', True))
        if (not r.up) and r.mom10 < -2 and r.rv > 1.7 and r.cp >= 0.5: sig.append(('Stopping volume', True))
        if r.mom20 < -4 and r.low <= r.ll40 and r.rs > 1.5 and r.rv > 1.8 and r.cp >= 0.5: sig.append(('Selling climax', True))
        if (not r.up) and r.rs > 1.1 and r.cp < 0.35 and r.rv < 0.85 and r.volume < r.v1: sig.append(('Falling pressure', True))
        if (not r.up) and r.rv > 1.6 and r.rs < 0.9 and r.mom10 < -2 and r.low <= r.ll20: sig.append(('Effort no result (down)', True))
        # test: dips below previous low into an area of an earlier high-volume bar, low volume, closes high
        if r.low < R.low.iloc[i - 1] and r.rv < 0.8 and lowv2 and r.cp > 0.6 and r.rs < 1.1:
            past = R.iloc[i - 20:i]; hv = past[past.rv > 1.5]
            if len(hv) and ((hv.low <= r.high) & (hv.high >= r.low)).any(): sig.append(('Test', True))
        # absorption: very high volume wide up bar closing above the 20-bar high (old sellers absorbed)
        if r.up and r.rv > 1.6 and r.rs > 1.3 and r.close > r.hh20 and r.cp > 0.6: sig.append(('Absorption', True))
        # shake-out: in a rising background, wide down bar to a 10-bar low that is recovered within 3 bars
        if r.mom20 > 2 and (not r.up) and r.rs > 1.4 and r.low < r.ll10:
            nx = R.iloc[i + 1:i + 4]
            if len(nx) and (nx.close > r.high).any(): sig.append(('Shake-out', True))
        for s, bull in sig:
            oc, j = outcome(d, i, bull)
            out.append(dict(sig=s, bull=bull, ds=name, i=i, date=str(d.index[i]), outcome=oc, kres=j, rs=round(r.rs, 2), rv=round(r.rv, 2), cp=round(r.cp, 2),
                            mom=round(r.mom10, 1)))
    return out

if __name__ == '__main__':
    import collections, pickle
    allc = []
    for nm in ['NIFTY_FUT_D', 'NIFTY_FUT_5M', 'BANKNIFTY_FUT_5M_v']:
        r = scan(nm); allc += r
        print(nm, sorted(collections.Counter((x['sig'], x['outcome']) for x in r).items()))
    pickle.dump(allc, open('/tmp/claude-0/-home-claude/1092679b-b4b5-50ab-b220-d7069478cd79/scratchpad/b2_B/ch09_cand.pkl', 'wb'))
