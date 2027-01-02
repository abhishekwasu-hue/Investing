"""Ch16 detectors: intraday setups on data_pack 5M/15M. Outcome rule (same for every setup):
entry = signal close, stop = setup's structural stop, 'held' if +1.5R is reached before the stop
inside the same session; 'failed' if stop first; 'flat' if neither by session end."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ckit import *
def sessions(d):
    days = pd.Series(d.index.date, index=d.index); out = []
    for day, g in d.groupby(d.index.date): out.append((day, g))
    return out
def resolve(g, i, side, entry, stop, rr=1.5):
    R = abs(entry - stop); tgt = entry + side * rr * R
    for j in range(i + 1, len(g)):
        h, l = g.high.iloc[j], g.low.iloc[j]
        if side > 0:
            if l <= stop: return 'failed', j, tgt
            if h >= tgt: return 'held', j, tgt
        else:
            if h >= stop: return 'failed', j, tgt
            if l <= tgt: return 'held', j, tgt
    return 'flat', len(g) - 1, tgt

def orb(name, nbars=3):
    """opening range = first nbars bars; signal = first close beyond; stop = other side of range."""
    d = load(name); out = []
    for day, g in sessions(d):
        if len(g) < 20: continue
        hi, lo = g.high.iloc[:nbars].max(), g.low.iloc[:nbars].min()
        for i in range(nbars, len(g) - 3):
            c = g.close.iloc[i]
            if c > hi or c < lo:
                side = 1 if c > hi else -1; stop = lo if side > 0 else hi
                o, j, t = resolve(g, i, side, c, stop)
                out.append(dict(day=day, i=i, side=side, hi=hi, lo=lo, entry=c, stop=stop, tgt=t, res=o, j=j, t=g.index[i]))
                break
    return out

def gaps(name):
    d = load(name); ss = sessions(d); out = []
    for (d0, g0), (d1, g1) in zip(ss, ss[1:]):
        pc, op = g0.close.iloc[-1], g1.open.iloc[0]; gp = (op / pc - 1) * 100
        filled = (g1.low.min() <= pc) if gp > 0 else (g1.high.max() >= pc)
        out.append(dict(day=d1, gap=gp, filled=bool(filled), pdh=g0.high.max(), pdl=g0.low.min(), pdc=pc,
                        day_ret=(g1.close.iloc[-1] / op - 1) * 100))
    return out

def flags(name, pole_n=(2, 6), pole_k=2.2, flag_n=(3, 10), maxret=0.5):
    """pole: net move >= pole_k*ATR in 2-6 bars; flag: 3-10 bars, retrace <= 50% of pole, range < 0.6 pole;
    signal: first close beyond flag extreme (in pole direction); stop: other end of flag."""
    d = load(name); A = atr(d); out = []; last = -99
    h, l, c = d.high.values, d.low.values, d.close.values; days = d.index.date
    for s in range(20, len(d) - 15):
        for pn in range(pole_n[0], pole_n[1] + 1):
            e = s + pn
            if days[s] != days[e]: break
            mv = c[e] - d.open.values[s]; side = 1 if mv > 0 else -1
            if abs(mv) < pole_k * A.iloc[e]: continue
            ptop = h[s:e + 1].max() if side > 0 else l[s:e + 1].min(); pbot = l[s:e + 1].min() if side > 0 else h[s:e + 1].max()
            pole = abs(ptop - pbot)
            for fn in range(flag_n[0], flag_n[1] + 1):
                f1 = e + fn; k = f1 + 1
                if k >= len(d) or days[k] != days[s]: break
                fh, fl = h[e + 1:f1 + 1].max(), l[e + 1:f1 + 1].min()
                if side > 0 and (fh > ptop or (ptop - fl) > maxret * pole): break
                if side < 0 and (fl < ptop or (fh - ptop) > maxret * pole): break
                if (fh - fl) > 0.6 * pole: break
                if (side > 0 and c[k] > fh) or (side < 0 and c[k] < fl):
                    if k - last < 8: break
                    stop = fl if side > 0 else fh
                    g = d[d.index.date == days[k]]; ii = g.index.get_loc(d.index[k])
                    o, j, t = resolve(g, ii, side, c[k], stop)
                    out.append(dict(t=d.index[k], k=k, s=s, e=e, f1=f1, side=side, fh=fh, fl=fl, entry=c[k], stop=stop, tgt=t, res=o, pole=pole))
                    last = k; break
            else: continue
            break
    return out

def abcd(name, thr_k=1.5):
    """zigzag swings (thr = k*ATR): A(low)-B(high)-C(higher low, retrace 38-79% of AB)-break of B = D trigger; mirror for shorts.
    stop = C. All four points inside one session."""
    d = load(name); A = atr(d); zz = zigzag(d, (thr_k * A).bfill().values); out = []
    for (ia, pa, ta), (ib, pb, tb), (ic, pc, tc) in zip(zz, zz[1:], zz[2:]):
        if len({d.index[ia].date(), d.index[ic].date()}) > 1: continue
        side = 1 if ta == 'L' else -1; ab = abs(pb - pa); ret = abs(pb - pc) / ab
        if not 0.38 <= ret <= 0.79: continue
        for k in range(ic + 1, len(d)):
            if d.index[k].date() != d.index[ic].date(): k = None; break
            if (side > 0 and d.low.iloc[k] < pc) or (side < 0 and d.high.iloc[k] > pc): k = None; break
            if (side > 0 and d.close.iloc[k] > pb) or (side < 0 and d.close.iloc[k] < pb): break
        if k is None or k >= len(d): continue
        g = d[d.index.date == d.index[k].date()]; ii = g.index.get_loc(d.index[k])
        o, j, t = resolve(g, ii, side, d.close.iloc[k], pc)
        out.append(dict(t=d.index[k], k=k, a=ia, b=ib, c=ic, pa=pa, pb=pb, pc=pc, side=side, ret=ret, entry=d.close.iloc[k], stop=pc, tgt=t, res=o))
    return out

def level_reject(name, tol_k=0.25):
    """price trades through previous-day high (or low) by a little and closes back on the other side with a
    wick >= 50% of the bar range (rejection). stop = bar extreme; first touch per day per level."""
    d = load(name); A = atr(d); ss = sessions(d); out = []
    for (d0, g0), (d1, g1) in zip(ss, ss[1:]):
        pdh, pdl = g0.high.max(), g0.low.min(); done = set()
        for i in range(1, len(g1) - 2):
            o_, h, l, c = g1.open.iloc[i], g1.high.iloc[i], g1.low.iloc[i], g1.close.iloc[i]; r = h - l
            if r <= 0: continue
            if 'H' not in done and h >= pdh and c < pdh and (h - max(o_, c)) >= 0.5 * r and g1.open.iloc[0] < pdh:
                done.add('H'); oo, j, t = resolve(g1, i, -1, c, h); out.append(dict(day=d1, i=i, side=-1, lvl=pdh, kind='PDH', entry=c, stop=h, tgt=t, res=oo, j=j, t=g1.index[i]))
            if 'L' not in done and l <= pdl and c > pdl and (min(o_, c) - l) >= 0.5 * r and g1.open.iloc[0] > pdl:
                done.add('L'); oo, j, t = resolve(g1, i, 1, c, l); out.append(dict(day=d1, i=i, side=1, lvl=pdl, kind='PDL', entry=c, stop=l, tgt=t, res=oo, j=j, t=g1.index[i]))
            if 'H' in g1.high.iloc[:i].pipe(lambda x: '') : pass
    return out

def vwap_events(name):
    """on futures 5M with volume. false breakout (short): >= 6 consecutive closes above VWAP, then a close below
    VWAP, after bar 6 of the session; stop = high of the last 6 bars. Mirror for long. reversal: price extended
    >= 1.2 ATR from VWAP, then makes a higher low (2-bar) back toward VWAP; target VWAP (reported separately)."""
    d = load(name); v = vwap(d); A = atr(d); out = []
    for day, g in sessions(d):
        vv = v.loc[g.index]; above = (g.close > vv).values; done = False
        for i in range(8, len(g) - 4):
            if done: break
            if above[i - 6:i].all() and not above[i]:
                stop = g.high.iloc[i - 6:i + 1].max(); o, j, t = resolve(g, i, -1, g.close.iloc[i], stop)
                out.append(dict(kind='VWAP false breakout', day=day, i=i, side=-1, entry=g.close.iloc[i], stop=stop, tgt=t, res=o, j=j, t=g.index[i])); done = True
            elif (~above[i - 6:i]).all() and above[i]:
                stop = g.low.iloc[i - 6:i + 1].min(); o, j, t = resolve(g, i, 1, g.close.iloc[i], stop)
                out.append(dict(kind='VWAP reclaim', day=day, i=i, side=1, entry=g.close.iloc[i], stop=stop, tgt=t, res=o, j=j, t=g.index[i])); done = True
    return out

if __name__ == '__main__':
    import collections
    for n in ['NIFTY_5M', 'NIFTY_15M', 'BANKNIFTY_15M']:
        o = orb(n, 3 if n.endswith('5M') else 1); print('ORB', n, len(o), collections.Counter(x['res'] for x in o))
    for n in ['NIFTY_5M', 'BANKNIFTY_15M', 'NIFTY_15M']:
        o = flags(n); print('FLAG', n, len(o), collections.Counter(x['res'] for x in o))
        o = abcd(n); print('ABCD', n, len(o), collections.Counter(x['res'] for x in o))
        o = level_reject(n); print('LVL', n, len(o), collections.Counter(x['res'] for x in o))
    for n in ['NIFTY_FUT_5M', 'BANKNIFTY_FUT_5M_v']:
        o = vwap_events(n); print('VWAP', n, len(o), [(str(x['t'])[:16], x['kind'], x['res']) for x in o])
    g = gaps('NIFTY_5M'); print('GAPS', len(g), sum(abs(x['gap']) > 0.3 for x in g), sum(x['filled'] for x in g))
