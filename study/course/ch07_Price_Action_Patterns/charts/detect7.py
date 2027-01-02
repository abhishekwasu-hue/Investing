"""Ch07 detectors: extreme endings (fault / double / trap / climax), missing link, baston, one-candle pause,
trigger candles at a level, entry types 1-4, acceleration / consolidation staircase. Written as structure rules;
all numbers are parameters."""
import sys
sys.path.insert(0, '/home/claude/trade-data/research/course')
sys.path.insert(0, '/home/claude/trade-data/research/course/ch04_Market_Structure/charts')
sys.path.insert(0, '/home/claude/trade-data/research/course/ch05_Support_Resistance/charts')
from pa import *
from detect5 import levels, trendlines


def extremes(df, k=2.0, dtol=0.06, trapmax=0.25):
    """Classify each swing extreme E2 against the previous same-side extreme E1.
    L = leg that made E2. fault: E2 short of E1 by > dtol*L; double: within dtol*L; trap: beyond E1 by <= trapmax*L
    and the swing candle (or next) closes back inside E1; climax: next leg gives back >= 100% of L in <= 1.3x its bars.
    Outcome 'turn' when price then closes beyond the swing before E2 (the flip of the move)."""
    piv = zigzag(df, k); c = df.close.values; o = df.open.values; out = []
    for n in range(3, len(piv) - 1):
        E2 = piv[n]; S = piv[n - 1]; E1 = piv[n - 2]
        up = E2['t'] == 'H'; L = abs(E2['p'] - S['p'])
        if L <= 0: continue
        d = (E2['p'] - E1['p']) if up else (E1['p'] - E2['p'])      # >0 beyond the previous extreme
        nxt = piv[n + 1]; G = abs(nxt['p'] - E2['p'])
        kind = None
        bars_push = E2['i'] - S['i']; bars_back = nxt['i'] - E2['i']
        if G >= L and bars_back <= 1.3 * max(1, bars_push) and d > dtol * L: kind = 'climax'
        elif d < -dtol * L: kind = 'fault'
        elif abs(d) <= dtol * L: kind = 'double'
        elif 0 < d <= trapmax * L:
            back = any(((c[m] < E1['p']) if up else (c[m] > E1['p'])) for m in range(E2['i'], min(len(df), E2['i'] + 2)))
            if back: kind = 'trap'
        if kind is None: continue
        # turn: close beyond S (the swing between E1 and E2) within 25 bars after E2
        turn = next((m for m in range(E2['i'] + 1, min(len(df), E2['i'] + 25)) if ((c[m] < S['p']) if up else (c[m] > S['p']))), None)
        out.append(dict(kind=kind, up=up, E1=E1, S=S, E2=E2, nxt=nxt, L=L, d=d, turn=turn, piv=piv))
    return out


def trend_context(piv, n, side, need=3):
    """True if the >= need swings before index n alternate in a clear trend toward the extreme (HH-HL for side H)."""
    P = label_struct([dict(p) for p in piv[:n + 1]])
    labs = [p['lab'] for p in P[-(2 * need):]]
    want = ('HH', 'HL') if side == 'H' else ('LL', 'LH')
    return sum(l in want for l in labs[:-1]) >= 2 * need - 2


def bastons(df, k=1.2, lvlk=2.0, maxpb=0.34, tolk=0.15):
    """Acceleration leg (L0 -> H1) that closes above level A (prior swing high on a larger swing scale), pullback
    L1 <= 1/3 of the acceleration and not below A, second impulse beyond H1, then return to the zone [A, L1]."""
    small = zigzag(df, k); big = zigzag(df, lvlk); c = df.close.values; h = df.high.values; l = df.low.values; a = atr(df)
    out = []
    for n in range(1, len(small) - 3):
        L0, H1, L1, H2 = small[n:n + 4]
        for up in (True, False):
            if up and not (L0['t'] == 'L' and H1['t'] == 'H'): continue
            if (not up) and not (L0['t'] == 'H' and H1['t'] == 'L'): continue
            acc = abs(H1['p'] - L0['p'])
            prior = [p for p in big if p['c'] < L0['i'] + 1 and p['t'] == ('H' if up else 'L')]
            if not prior: continue
            A = prior[-1]['p']; tol = tolk * a[H1['i']] + 0.0
            # acceleration must cross A by a close
            cross = next((m for m in range(L0['i'], H1['i'] + 1) if ((c[m] > A) if up else (c[m] < A))), None)
            if cross is None or (L0['p'] >= A if up else L0['p'] <= A): continue
            pb = abs(H1['p'] - L1['p'])
            if pb > maxpb * acc: continue
            if (L1['p'] < A - tol) if up else (L1['p'] > A + tol): continue
            if not ((H2['p'] > H1['p']) if up else (H2['p'] < H1['p'])): continue
            # return to zone after H2
            ret = next((m for m in range(H2['i'] + 1, min(len(df), H2['i'] + 40))
                        if ((l[m] <= L1['p']) if up else (h[m] >= L1['p']))), None)
            res = None
            if ret is not None:
                held = all(((c[m] > A - tol) if up else (c[m] < A + tol)) for m in range(ret, min(len(df), ret + 4)))
                go = next((m for m in range(ret, min(len(df), ret + 40)) if ((h[m] > H2['p']) if up else (l[m] < H2['p']))), None)
                fail = next((m for m in range(ret, min(len(df), ret + 40)) if ((c[m] < A - tol) if up else (c[m] > A + tol))), None)
                res = 'held' if (go is not None and (fail is None or go < fail)) else ('failed' if fail is not None else None)
            out.append(dict(up=up, A=A, A_i=prior[-1]['i'], L0=L0, H1=H1, L1=L1, H2=H2, ret=ret, res=res, cross=cross, acc=acc))
    return out


def pause_candles(df, k=1.5, accK=1.2, pauseK=0.8):
    """One-candle pause: big candle (range >= accK*ATR, body >= 60%) that closes beyond a prior swing extreme,
    then ONE small candle (range <= pauseK*ATR) that holds in the upper half of the big candle, then a candle that
    breaks the pause candle's extreme."""
    piv = zigzag(df, k); o, h, l, c = [df[x].values for x in 'open high low close'.split()]; a = atr(df); out = []
    for i in range(20, len(df) - 3):
        rg = h[i] - l[i]; bd = abs(c[i] - o[i]); up = c[i] > o[i]
        if rg < accK * a[i - 1] or bd < 0.6 * rg: continue
        prior = [p for p in piv if p['c'] < i and p['t'] == ('H' if up else 'L')]
        if not prior: continue
        A = prior[-1]['p']
        if not ((o[i] < A < c[i]) if up else (o[i] > A > c[i])): continue
        j = i + 1; mid = (h[i] + l[i]) / 2
        if h[j] - l[j] > pauseK * a[i]: continue
        if (l[j] < mid) if up else (h[j] > mid): continue
        m = j + 1
        if not ((h[m] > h[j] and c[m] > h[j]) if up else (l[m] < l[j] and c[m] < l[j])): continue
        seg = slice(m + 1, min(len(df), m + 12))
        ft = ((h[seg].max() - c[m]) if up else (c[m] - l[seg].min())) / a[m] if m + 1 < len(df) else 0
        out.append(dict(i=i, j=j, m=m, up=up, A=A, A_i=prior[-1]['i'], ft=ft))
    return out


def triggers(df, k=1.5):
    """Trigger candle at a validated level: price arrives at a level with >= 2 earlier touches (support for longs,
    resistance for shorts). Inside trigger = candle inside the arrival candle, entry on a close beyond the inside candle.
    Outside trigger = engulfing candle at the level."""
    o, h, l, c = [df[x].values for x in 'open high low close'.split()]; a = atr(df); out = []
    for x in levels(df, k):
        if len(x['touches']) < 3: continue
        t = x['touches'][-1]; i = t['i']; sup = not x['res']
        if i + 3 >= len(df): continue
        # inside trigger
        j = i + 1
        if h[j] <= h[i] and l[j] >= l[i]:
            m = j + 1
            if (c[m] > h[j]) if sup else (c[m] < l[j]):
                out.append(dict(kind='inside', i=i, j=j, m=m, sup=sup, lv=x))
                continue
        for j in (i, i + 1):
            p = j - 1
            if sup and c[j] > o[j] and c[p] < o[p] and c[j] > o[p] and o[j] <= c[p] and c[j] - o[j] > 0.5 * a[j]:
                out.append(dict(kind='outside', i=i, j=j, m=j, sup=sup, lv=x)); break
            if (not sup) and c[j] < o[j] and c[p] > o[p] and c[j] < o[p] and o[j] >= c[p] and o[j] - c[j] > 0.5 * a[j]:
                out.append(dict(kind='outside', i=i, j=j, m=j, sup=sup, lv=x)); break
    for t in out:
        m = t['m']; seg = slice(m + 1, min(len(df), m + 12))
        t['ft'] = ((h[seg].max() - c[m]) if t['sup'] else (c[m] - l[seg].min())) / a[m] if m + 1 < len(df) else 0
    return out


def missing_links(df, k=1.5):
    """Trend line with >= 3 touches along the trend (lows in an uptrend), broken by a close; the first swing after the
    break comes back to the line from the other side (within tol) and turns; then a new lower low (uptrend case)."""
    c = df.close.values; a = atr(df); out = []
    piv = zigzag(df, k)
    for side in ('L', 'H'):
        for t in trendlines(df, k, side=side):
            if t['brk'] is None or len(t['touches']) < 3: continue
            b = t['brk']
            opp = 'H' if side == 'L' else 'L'
            q = next((p for p in piv if p['i'] > b and p['t'] == opp), None)
            if q is None or q['i'] - b > 25: continue
            if abs(q['p'] - t['f'](q['i'])) > 0.6 * a[q['i']]: continue
            last = max(t['touches'], key=lambda p: p['i'])
            # extreme of the trend between last touch and the break
            seg = range(t['touches'][0]['i'], b + 1)
            ext = max(seg, key=lambda m: df.high.values[m]) if side == 'L' else min(seg, key=lambda m: df.low.values[m])
            nxt = next((p for p in piv if p['i'] > q['i'] and p['t'] == side), None)
            ok = nxt is not None and ((nxt['p'] < min(p['p'] for p in t['touches'])) if side == 'L' else (nxt['p'] > max(p['p'] for p in t['touches'])))
            out.append(dict(t=t, brk=b, pull=q, ext=ext, nxt=nxt, ok=ok, side=side))
    return out


def staircases(df, consN=4, consK=1.6, accK=2.5, maxAcc=5):
    """A1 C1 A2 C2 (A3): consolidation = >= consN bars inside a band <= consK*ATR; acceleration = move >= accK*ATR
    in <= maxAcc bars leaving the consolidation in the same direction."""
    h, l, c = df.high.values, df.low.values, df.close.values; a = atr(df)
    cons = []; i = 20
    while i < len(df) - consN:
        j = i + consN
        if h[i:j].max() - l[i:j].min() <= consK * a[i]:
            while j < len(df) and max(h[i:j + 1].max(), 0) - min(l[i:j + 1].min(), 1e18) <= consK * a[i]: j += 1
            cons.append((i, j - 1, h[i:j].max(), l[i:j].min())); i = j
        else: i += 1
    out = []
    for n in range(len(cons) - 1):
        s1, e1, hi1, lo1 = cons[n]; s2, e2, hi2, lo2 = cons[n + 1]
        gap = s2 - e1
        if gap > maxAcc + 1 or gap < 1: continue
        for up in (True, False):
            mv = (lo2 - hi1) if up else (lo1 - hi2)
            if mv < accK * a[e1] * 0.5: continue
            if (c[e1 + 1:s2 + 1].max() if up else -c[e1 + 1:s2 + 1].min()) is None: continue
            out.append(dict(up=up, c1=cons[n], c2=cons[n + 1], mv=mv / a[e1]))
    return cons, out


def entry_types(df, k=2.0):
    """Downtrend -> uptrend reversal labelled with entry types (long case; short mirrors):
    last LH (the 'last high') before the final low; type 2 = first higher low before the last high is broken;
    type 3 = first pullback after a close above the last high; type 4 = the next pullback (continuation)."""
    piv = label_struct(zigzag(df, k)); c = df.close.values; out = []
    for n in range(4, len(piv) - 6):
        lo = piv[n]
        if lo['t'] != 'L' or lo['lab'] != 'LL': continue
        lh = piv[n - 1]
        if lh['lab'] != 'LH': continue
        h1, l2 = piv[n + 1], piv[n + 2]
        if l2['t'] != 'L' or l2['p'] <= lo['p']: continue
        # break of last high by close
        brk = next((m for m in range(l2['i'], min(len(df), l2['i'] + 40)) if c[m] > lh['p']), None)
        if brk is None: continue
        t2 = l2 if h1['p'] < lh['p'] or True else None
        rest = [p for p in piv if p['i'] > brk]
        L3 = next((p for p in rest if p['t'] == 'L'), None)
        if L3 is None or L3['p'] <= l2['p']: continue
        L4 = next((p for p in rest if p['t'] == 'L' and p['i'] > L3['i']), None)
        trap = n >= 2 and piv[n - 2]['t'] == 'L' and 0 < piv[n - 2]['p'] - lo['p'] <= 0.25 * abs(lh['p'] - lo['p'])
        out.append(dict(lo=lo, lh=lh, h1=h1, l2=l2, brk=brk, L3=L3, L4=L4 if (L4 and L4['p'] > L3['p']) else None, trap=trap, prevlow=piv[n - 2]))
    return out
