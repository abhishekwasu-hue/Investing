"""Ch16 v2 detectors (agent C). Each setup is taught as the book (Aziz) gives it, with the book's own entry, stop and exit.
No common R target. Same session only (Aziz Ch.7: never turn a day trade into a swing trade). Closed bars only, no look-ahead.

Exits (correction list P17):
 - ORB (Strategy 4): entry on the break of the opening-range high / low after the range candles close; stop = a close back
   through VWAP (futures volume); target = the next important level (previous-day high / low / close) beyond the entry,
   else exit on a new bar low (long) / high (short).
 - VWAP false breakout / reclaim (Strategy 5a): target = the session low (high) made before the signal; stop = the setup stop.
 - Flag (Strategy 3): depth 23.6-38.2% of the pole, 2-11 bars (KB K11.1); entry on the move above the flag high with volume
   above every flag candle's volume (futures volume); stop = flag low; half exits at the break of the day high, the rest at a new
   bar low (or the stop).
 - ABCD (Strategy 2): C = a higher low that holds above A; entry near C once it holds (first close above the high of the
   candle that made C); stop below C; half exits at D (a new high beyond B), the rest at a new bar low.
 - Level rejection (Aziz 4.4): rejection wick longer than the body and the other wick together (method_pack s.6 pin);
   stop = bar extreme; exit at a new bar high (short) / low (long).
A trade is 'held' when its total result is positive, else 'failed'.
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, '/home/claude/trade-data/research/course/v2/lib')
from ckit import *
import c_swings as CS
import c_struct as CST


def sessions(d):
    return [(day, g) for day, g in d.groupby(d.index.date)]


def prev_levels(d):
    ss = sessions(d); out = {}
    for (d0, g0), (d1, g1) in zip(ss, ss[1:]):
        out[d1] = dict(pdh=g0.high.max(), pdl=g0.low.min(), pdc=g0.close.iloc[-1])
    return out


def trail(g, i0, side, stop, start_px, legs_left=1.0, tgt=None, vw=None):
    """Walk the session from bar i0 + 1. Order per bar: stop touch, VWAP close stop (if vw), target touch, new bar low / high.
    Returns (exit_i, exit_px, why)."""
    h, l, c = g.high.values, g.low.values, g.close.values
    for j in range(i0 + 1, len(g)):
        if (l[j] <= stop if side > 0 else h[j] >= stop): return j, stop, 'stop'
        if vw is not None and ((c[j] < vw[j]) if side > 0 else (c[j] > vw[j])): return j, c[j], 'VWAP close'
        if tgt is not None and (h[j] >= tgt if side > 0 else l[j] <= tgt): return j, tgt, 'target level'
        if tgt is None and (l[j] < l[j - 1] if side > 0 else h[j] > h[j - 1]): return j, (l[j - 1] if side > 0 else h[j - 1]), 'new bar low' if side > 0 else 'new bar high'
    return len(g) - 1, c[-1], 'session end'


def finish(rec, legs):
    side, e = rec['side'], rec['entry']
    pts = sum(w * side * (px - e) for (_, px, w, _) in legs)
    rec.update(legs=legs, pts=pts, res='held' if pts > 0 else 'failed', j=max(x[0] for x in legs))
    return rec


def orb_v2(name, nbars=3):
    d = load(name); v = vwap(d); PL = prev_levels(d); out = []
    for day, g in sessions(d):
        if len(g) < 20: continue
        hi, lo = g.high.iloc[:nbars].max(), g.low.iloc[:nbars].min(); vw = v.loc[g.index].values
        for i in range(nbars, len(g) - 2):
            side = 1 if g.high.iloc[i] > hi else (-1 if g.low.iloc[i] < lo else 0)
            if not side: continue
            e = (max(hi, g.open.iloc[i]) if side > 0 else min(lo, g.open.iloc[i]))
            lv = [x for x in (PL.get(day) or {}).values() if (x > e if side > 0 else x < e)]
            tgt = (min(lv) if side > 0 else max(lv)) if lv else None
            rec = dict(kind='ORB', name=name, day=day, i=i, side=side, hi=hi, lo=lo, entry=e, stop=(lo if side > 0 else hi), tgt=tgt, t=g.index[i])
            j, px, why = trail(g, i, side, rec['stop'], e, tgt=tgt, vw=vw)
            out.append(finish(rec, [(j, px, 1.0, why)])); break
    return out


def vwap_v2(name):
    d = load(name); v = vwap(d); out = []
    for day, g in sessions(d):
        vv = v.loc[g.index].values; above = (g.close.values > vv); done = False
        for i in range(8, len(g) - 4):
            if done: break
            for side, cond in ((-1, above[i - 6:i].all() and not above[i]), (1, (~above[i - 6:i]).all() and above[i])):
                if not cond: continue
                stop = g.high.iloc[i - 6:i + 1].max() if side < 0 else g.low.iloc[i - 6:i + 1].min()
                tgt = g.low.iloc[:i].min() if side < 0 else g.high.iloc[:i].max()
                if (tgt - g.close.iloc[i]) * side <= 0: tgt = None
                rec = dict(kind='VWAP false breakout' if side < 0 else 'VWAP reclaim', name=name, day=day, i=i, side=side, entry=g.close.iloc[i], stop=stop, tgt=tgt, t=g.index[i])
                j, px, why = trail(g, i, side, stop, rec['entry'], tgt=tgt)
                out.append(finish(rec, [(j, px, 1.0, why)])); done = True; break
    return out


def flags_v2(name, pole_n=(2, 6), pole_k=2.2):
    """Pole as v1 (net move of the pole bars against the bar range); flag depth and length per KB K11.1; volume per Aziz 3."""
    d = load(name); A = atr(d); out = []; last = -99
    h, l, c, o, vol = d.high.values, d.low.values, d.close.values, d.open.values, d.volume.values; days = d.index.date
    for s in range(20, len(d) - 15):
        for pn in range(pole_n[0], pole_n[1] + 1):
            e = s + pn
            if days[s] != days[e]: break
            mv = c[e] - o[s]; side = 1 if mv > 0 else -1
            if abs(mv) < pole_k * A.iloc[e]: continue
            ptop = h[s:e + 1].max() if side > 0 else l[s:e + 1].min(); pbot = l[s:e + 1].min() if side > 0 else h[s:e + 1].max()
            pole = abs(ptop - pbot); found = False
            for fn in range(2, 12):
                f1 = e + fn; k = f1 + 1
                if k >= len(d) or days[k] != days[s]: break
                fh, fl = h[e + 1:f1 + 1].max(), l[e + 1:f1 + 1].min()
                depth = ((ptop - fl) if side > 0 else (fh - ptop)) / pole
                if (side > 0 and fh > ptop) or (side < 0 and fl < ptop) or depth > 0.382: break
                if depth < 0.236: continue
                brk = (h[k] > fh) if side > 0 else (l[k] < fl)
                if not brk: continue
                if vol[k] <= vol[e + 1:f1 + 1].max(): break          # Aziz: volume clearly higher than the flag's
                if k - last < 8: break
                g = d[d.index.date == days[k]]; ii = g.index.get_loc(d.index[k])
                ent = max(fh, o[k]) if side > 0 else min(fl, o[k]); stop = fl if side > 0 else fh
                dh = g.high.iloc[:ii].max() if side > 0 else g.low.iloc[:ii].min()
                rec = dict(kind='Flag', name=name, day=days[k], t=d.index[k], k=k, s=s, e=e, f1=f1, i=ii, side=side, fh=fh, fl=fl, entry=ent, stop=stop,
                           tgt=dh if (dh - ent) * side > 0 else None, pole=pole, depth=depth)
                legs = []
                if rec['tgt'] is not None:
                    j1, p1, w1 = trail(g, ii, side, stop, ent, tgt=rec['tgt'])
                    legs.append((j1, p1, 0.5, w1)); j2, p2, w2 = trail(g, j1 if w1 == 'target level' else ii, side, stop, ent)
                    legs.append((j2, p2, 0.5, w2))
                else:
                    j2, p2, w2 = trail(g, ii, side, stop, ent); legs.append((j2, p2, 1.0, w2))
                out.append(finish(rec, legs)); last = k; found = True; break
            if found: break
    return out


def abcd_v2(name, degree=1):
    """A, B = consecutive swings (swings2 calibration). C = the lowest low after B (long); C 'holds' at the first close above the
    high of the candle that made that low, while C is above A and price has not gone back beyond B. Entry at that close (near C);
    stop below C; half at D (a new high beyond B), the rest at a new bar low. Mirror for the reverse ABCD."""
    d = load(name); tf = '5M' if '5M' in name else '15M'
    h, l, c = d.high.values, d.low.values, d.close.values
    piv = [p for p in CS.swings(d, tf, degree) if p[3] is not None]; out = []; used = set()
    for pa, pb in zip(piv, piv[1:]):
        side = 1 if pa[2] == 'L' else -1; ia, ib = pa[0], pb[0]; day = d.index[ia].date()
        if d.index[pb[3]].date() != day: continue
        ext = None
        for k in range(ib + 1, len(d)):
            if d.index[k].date() != day: break
            if (h[k] > pb[1]) if side > 0 else (l[k] < pb[1]): break                 # back beyond B before C held
            if ext is None or ((l[k] < l[ext]) if side > 0 else (h[k] > h[ext])): ext = k
            if (l[ext] <= pa[1]) if side > 0 else (h[ext] >= pa[1]): break          # C not above A: no ABCD
            if k > ext and ((c[k] > h[ext]) if side > 0 else (c[k] < l[ext])) and k >= pb[3]:
                if k in used: break
                used.add(k)
                g = d[d.index.date == day]; ii = g.index.get_loc(d.index[k])
                if ii >= len(g) - 2: break
                pc = l[ext] if side > 0 else h[ext]
                rec = dict(kind='ABCD', name=name, day=day, t=d.index[k], k=k, a=ia, b=ib, c=ext, pa=pa[1], pb=pb[1], pc=pc, side=side,
                           entry=c[k], stop=pc, tgt=pb[1] if (pb[1] - c[k]) * side > 0 else None, i=ii)
                legs = []
                if rec['tgt'] is not None:
                    j1, p1, w1 = trail(g, ii, side, rec['stop'], rec['entry'], tgt=rec['tgt']); legs.append((j1, p1, 0.5, w1))
                    j2, p2, w2 = trail(g, j1 if w1 == 'target level' else ii, side, rec['stop'], rec['entry']); legs.append((j2, p2, 0.5, w2))
                else:
                    j2, p2, w2 = trail(g, ii, side, rec['stop'], rec['entry']); legs.append((j2, p2, 1.0, w2))
                out.append(finish(rec, legs)); break
    return out


def level_reject_v2(name):
    d = load(name); ss = sessions(d); out = []
    for (d0, g0), (d1, g1) in zip(ss, ss[1:]):
        pdh, pdl = g0.high.max(), g0.low.min(); done = set()
        for i in range(1, len(g1) - 2):
            o_, h, l, c = g1.open.iloc[i], g1.high.iloc[i], g1.low.iloc[i], g1.close.iloc[i]
            top, bot = max(o_, c), min(o_, c)
            if 'H' not in done and h >= pdh and c < pdh and (h - top) > (top - bot) + (bot - l) and g1.open.iloc[0] < pdh:
                done.add('H'); rec = dict(kind='Level rejection', name=name, day=d1, i=i, side=-1, lvl=pdh, lk='PDH', entry=c, stop=h, tgt=None, t=g1.index[i])
                j, px, why = trail(g1, i, -1, h, c); out.append(finish(rec, [(j, px, 1.0, why)]))
            if 'L' not in done and l <= pdl and c > pdl and (bot - l) > (top - bot) + (h - top) and g1.open.iloc[0] > pdl:
                done.add('L'); rec = dict(kind='Level rejection', name=name, day=d1, i=i, side=1, lvl=pdl, lk='PDL', entry=c, stop=l, tgt=None, t=g1.index[i])
                j, px, why = trail(g1, i, 1, l, c); out.append(finish(rec, [(j, px, 1.0, why)]))
    return out


def gaps_v2(name, daily):
    """K13 classes (trend side x inside / beyond the previous day's range), size in ATR14 (daily) multiples as information.
    G0 (noise) and G5 (stretched) need a size threshold; no stored number exists, so they are not split out."""
    d = load(name); D = load(daily); st = CST.market_state(D, 'D'); A = atr(D).shift(1)
    didx = {x.date(): k for k, x in enumerate(D.index)}; ss = sessions(d); out = []
    for (d0, g0), (d1, g1) in zip(ss, ss[1:]):
        if d1 not in didx: continue
        k = didx[d1]; tr = st[k - 1] if k > 0 else None; a14 = A.iloc[k]
        pc, op = g0.close.iloc[-1], g1.open.iloc[0]; gp = op - pc
        if gp == 0: continue
        pdh, pdl = g0.high.max(), g0.low.min(); inside = pdl <= op <= pdh
        if tr not in ('UP', 'DOWN'): cls = 'GX'
        else:
            withtr = (gp > 0) == (tr == 'UP')
            cls = ('G2' if inside else 'G3') if withtr else ('G1' if inside else 'G4')
        filled = (g1.low.min() <= pc) if gp > 0 else (g1.high.max() >= pc)
        out.append(dict(day=d1, cls=cls, gap_atr=abs(gp) / a14 if a14 == a14 else None, filled=bool(filled), trend=tr, inside=inside))
    return out
