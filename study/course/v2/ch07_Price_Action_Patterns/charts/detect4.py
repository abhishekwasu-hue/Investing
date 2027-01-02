"""Ch04 detectors: trend runs, ranges, BOS, CHoCH, failed breaks (from zigzag swings, no look-ahead
for the break itself: a swing is used only after the bar where it became known)."""
import sys; sys.path.insert(0, '/home/claude/trade-data/research/course/v2/lib')
from b_pa import *


def events(df, k=2.0):
    piv = label_struct(zigzag(df, k))
    c = df.close.values; h = df.high.values; l = df.low.values
    ev = []; known = []; pj = 0; broken = set()
    for i in range(len(df)):
        while pj < len(piv) and piv[pj]['c'] < i: known.append(piv[pj]); pj += 1
        Hs = [p for p in known if p['t'] == 'H']; Ls = [p for p in known if p['t'] == 'L']
        if len(Hs) < 2 or len(Ls) < 2: continue
        lh, ll = Hs[-1], Ls[-1]
        up = lh['lab'] == 'HH' and ll['lab'] == 'HL'
        dn = lh['lab'] == 'LH' and ll['lab'] == 'LL'
        for p, side in ((lh, 'H'), (ll, 'L')):
            if id(p) in broken: continue
            if side == 'H' and c[i] > p['p']:
                broken.add(id(p)); ev.append(dict(kind='BOS_up' if up else ('CHoCH_up' if dn else 'break_up'), i=i, lvl=p, ref=ll))
            if side == 'L' and c[i] < p['p']:
                broken.add(id(p)); ev.append(dict(kind='BOS_dn' if dn else ('CHoCH_dn' if up else 'break_dn'), i=i, lvl=p, ref=lh))
    # failed break: close back on the other side of the level within 4 bars, then close beyond the opposite swing
    for e in ev:
        up = e['kind'].endswith('_up'); L = e['lvl']['p']; R = e['ref']['p']; i = e['i']
        back = next((m for m in range(i + 1, min(len(df), i + 5)) if (c[m] < L if up else c[m] > L)), None)
        e['failed'] = False
        if back is not None:
            opp = next((m for m in range(back, min(len(df), i + 30)) if (c[m] < R if up else c[m] > R)), None)
            if opp is not None: e['failed'] = True; e['back'] = back; e['opp'] = opp
        # follow-through: max favourable move in next 15 bars in ATR
        a = atr(df)[i]
        seg = slice(i + 1, min(len(df), i + 16))
        e['ft'] = ((h[seg].max() - c[i]) if up else (c[i] - l[seg].min())) / a if i + 1 < len(df) else 0
    return piv, ev


def trend_runs(piv, need=3):
    """Runs of pivots where every H is HH and every L is HL (or LH/LL)."""
    runs = []; cur = []; side = None
    for p in piv:
        s = 'up' if p['lab'] in ('HH', 'HL') else ('dn' if p['lab'] in ('LH', 'LL') else None)
        if s and s == side: cur.append(p)
        else:
            if side and len(cur) >= 2 * need: runs.append((side, cur))
            cur = [p] if s else []; side = s
    if side and len(cur) >= 2 * need: runs.append((side, cur))
    return runs


def ranges(df, piv, tolk=0.35, need=5):
    """Sequences of >= need alternating pivots whose highs and lows stay inside a band of tolk x height."""
    out = []
    for s in range(len(piv) - need + 1):
        seg = piv[s:s + need]
        Hs = [p['p'] for p in seg if p['t'] == 'H']; Ls = [p['p'] for p in seg if p['t'] == 'L']
        top, bot = np.median(Hs), np.median(Ls); ht = top - bot
        if ht <= 0: continue
        if max(abs(x - top) for x in Hs) <= tolk * ht and max(abs(x - bot) for x in Ls) <= tolk * ht:
            out.append(dict(s=seg[0]['i'], e=seg[-1]['i'], top=top, bot=bot, piv=seg))
    return out
