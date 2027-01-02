"""Ch07 detectors: extreme endings (fault / double / trap / climax), missing link, baston, one-candle pause,
trigger candles at a level, entry types 1-4, acceleration / consolidation staircase. Written as structure rules;
all numbers are parameters."""
import sys
sys.path.insert(0, '/home/claude/trade-data/research/course/v2/lib')


from b_pa import *
from detect5 import levels, trendlines


def extremes(df, k=2.0, kf=1.0):
    """v2. Classify each swing extreme E2 against the previous same-side extreme E1 (TFX A-6 endings, KB comparison words).
    double = E2 reaches E1's swing-candle wick-to-body band and not beyond (CRM §3, T4 C-13); fault = short of that band;
    trap = a close beyond E1 (the pool) that comes back inside before any swing forms beyond (K11.16), named at that close;
    climax = E2 beyond E1 and the next leg gives back at least the whole push in no more bars than the push took (TFX A-6:
    full give-back at a similar speed, by comparison). Flip line per TFX A-26/27: fault / climax anchored to the end of the
    previous extreme (E1); double / trap from the termination point (E2). State words per K4 / K11.8 / K11.12:
    'named' = the close beyond the middle swing S (or, for a climax, the real break of the last inner swing),
    S 'broken' = close + swing beyond; result = 'held' when S is broken before E2 is accepted beyond, 'failed' when price is
    accepted beyond E2 (close + swing beyond, T4 failed) first."""
    piv = zigzag(df, k); fine = zigzag(df, kf); c = df.close.values; out = []
    for n in range(3, len(piv) - 1):
        E2 = piv[n]; S = piv[n - 1]; E1 = piv[n - 2]
        up = E2['t'] == 'H'; side = 'H' if up else 'L'; L = abs(E2['p'] - S['p'])
        if L <= 0: continue
        cmp = compare_extreme(df, E1['i'], E2['p'], side)
        nxt = piv[n + 1]; G = abs(nxt['p'] - E2['p'])
        bars_push = E2['i'] - S['i']; bars_back = nxt['i'] - E2['i']
        kind = None; named_trap = None
        if cmp == 'beyond' and G >= L and bars_back <= max(1, bars_push): kind = 'climax'
        elif cmp == 'beyond':
            pe = pool_event(df, piv, E1['p'], up, S['i'] + 1, E2['i'] + 1 + max(1, bars_back))
            if pe and pe['kind'] == 'failed_breakout' and pe['bar'] <= E2['i']:
                kind = 'trap'; named_trap = pe['back']
        elif cmp == 'equal': kind = 'double'
        else: kind = 'fault'
        if kind is None: continue
        # state at the middle swing S (K11.8 named on the close beyond, K4 broken = close + swing beyond)
        st = break_state(df, piv, S['p'], not up, E2['i'] + 1, retry=True)
        acc = break_state(df, piv, E2['p'], up, E2['i'] + 1, retry=True)   # acceptance beyond the termination = failed
        inner = None; named = st['fakeouts'][0][0] if st['fakeouts'] else st.get('close')
        if kind == 'climax':
            named = None
            ins = [q for q in fine if S['i'] < q['i'] < E2['i'] and q['t'] == ('L' if up else 'H') and q['c'] <= E2['i'] + bars_back]
            if ins:
                inner = ins[-1]; bi = break_state(df, piv, inner['p'], not up, E2['i'] + 1, retry=True)
                named = bi.get('close') if bi['state'] == 'broken' else None
        s_known = st['known'] if st['state'] == 'broken' else None
        a_known = acc['known'] if acc['state'] == 'broken' else None
        res = None
        if s_known is not None and (a_known is None or s_known < a_known): res = 'held'
        elif a_known is not None: res = 'failed'
        out.append(dict(kind=kind, up=up, E1=E1, S=S, E2=E2, nxt=nxt, L=L, cmp=cmp, st=st, acc=acc, res=res, inner=inner,
                        named=named, trap_named=named_trap, turn=named, piv=piv,
                        flip_anchor=('E1' if kind in ('fault', 'climax') else 'E2')))
    return out


def trend_context(piv, n, side, need=3):
    """True if the >= need swings before index n alternate in a clear trend toward the extreme (HH-HL for side H)."""
    P = label_struct([dict(p) for p in piv[:n + 1]])
    labs = [p['lab'] for p in P[-(2 * need):]]
    want = ('HH', 'HL') if side == 'H' else ('LL', 'LH')
    return sum(l in want for l in labs[:-1]) >= 2 * need - 2


def bastons(df, k=1.2, lvlk=2.0, maxpb=1/3):
    """v2. Acceleration leg (L0 -> H1) that closes beyond level A (prior swing on a larger swing scale), hook L1 back at most
    1/3 of the acceleration (TFX A-11..14) with no close back beyond A, second impulse beyond H1, then the return into the
    zone [A, L1] (first trade into the zone after H2 and before any new extreme beyond H2).
    Result per K4 [Abhi]: 'failed' only when A is BROKEN (a close beyond A and a swing formed beyond it); a close beyond A
    that comes back first is a sweep and the baston stays alive. 'held' = price goes beyond H2 before A is broken."""
    small = zigzag(df, k); big = zigzag(df, lvlk); c = df.close.values; h = df.high.values; l = df.low.values
    out = []
    for n in range(1, len(small) - 3):
        L0, H1, L1, H2 = small[n:n + 4]
        for up in (True, False):
            if up and not (L0['t'] == 'L' and H1['t'] == 'H'): continue
            if (not up) and not (L0['t'] == 'H' and H1['t'] == 'L'): continue
            acc = abs(H1['p'] - L0['p'])
            prior = [p for p in big if p['c'] < L0['i'] + 1 and p['t'] == ('H' if up else 'L')]
            if not prior: continue
            A = prior[-1]['p']
            cross = next((m for m in range(L0['i'], H1['i'] + 1) if ((c[m] > A) if up else (c[m] < A))), None)
            if cross is None or (L0['p'] >= A if up else L0['p'] <= A): continue
            pb = abs(H1['p'] - L1['p'])
            if pb > maxpb * acc: continue
            if any(((c[m] < A) if up else (c[m] > A)) for m in range(cross, L1['i'] + 1)): continue
            if not ((H2['p'] > H1['p']) if up else (H2['p'] < H1['p'])): continue
            ret = None
            for m in range(H2['i'] + 1, len(df)):
                if (h[m] > H2['p']) if up else (l[m] < H2['p']): break
                if (l[m] <= L1['p']) if up else (h[m] >= L1['p']): ret = m; break
            res = None; fl = None; sweep = None
            if ret is not None:
                bs = break_state(df, small, A, not up, ret, retry=True)
                if bs['fakeouts']: sweep = bs['fakeouts'][0][0]
                go = next((m for m in range(ret, len(df)) if ((h[m] > H2['p']) if up else (l[m] < H2['p']))), None)
                fk = bs['known'] if bs['state'] == 'broken' else None
                if go is not None and (fk is None or go < fk): res = 'held'
                elif fk is not None: res = 'failed'; fl = bs['close']
                if sweep is not None and go is not None and sweep > go: sweep = None
            out.append(dict(up=up, A=A, A_i=prior[-1]['i'], L0=L0, H1=H1, L1=L1, H2=H2, ret=ret, res=res, cross=cross, acc=acc,
                            fail_close=fl, sweep=sweep))
    return out


def pause_candles(df, k=1.5):
    """v2. One-candle pause (TFX A-21: the same conditions as the baston). The acceleration candle closes beyond a prior swing
    extreme A, is larger than every earlier candle of its leg (CRM §3 'dominant', by comparison) and closes in its direction
    (K9 directional close); the next ONE candle is smaller, pulls back at most 1/3 of the acceleration candle and does not go
    back into level A; then a candle closes beyond the pause candle's extreme."""
    piv = zigzag(df, k); o, h, l, c = [df[x].values for x in 'open high low close'.split()]; out = []
    rg = h - l
    for i in range(20, len(df) - 3):
        up = c[i] > o[i]
        prior = [p for p in piv if p['c'] < i and p['t'] == ('H' if up else 'L')]
        if not prior: continue
        A = prior[-1]['p']
        if not ((o[i] < A < c[i]) if up else (o[i] > A > c[i])): continue
        ref = leg_bars(piv, i)
        if rel(rg, i, ref) != 'largest': continue
        if close_word(df, i) != ('high' if up else 'low'): continue
        j = i + 1
        if rg[j] >= rg[i]: continue
        pbk = (h[i] - l[j]) if up else (h[j] - l[i])
        if pbk > rg[i] / 3: continue
        if (l[j] <= A) if up else (h[j] >= A): continue
        m = j + 1
        if not ((c[m] > h[j]) if up else (c[m] < l[j])): continue
        out.append(dict(i=i, j=j, m=m, up=up, A=A, A_i=prior[-1]['i'], pb=pbk / rg[i]))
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
    """v2. Trend line with >= 3 touches along the trend (TFX A-30/31); the line is BROKEN only by a close beyond and a swing
    formed beyond it (K6.5 / T4); a close that comes back first is a throw-over / fakeout. Retest = a candle's wick reaches
    the line from the broken side while its body stays on that side (T4). Confirmation = the first impulse of the new trend
    (a swing beyond the touches). Failure = the mirror break back inside (a close back inside + a swing formed inside)."""
    o, h, l, c = [df[x].values for x in 'open high low close'.split()]; out = []
    piv = zigzag(df, k)
    for side in ('L', 'H'):
        for t in trendlines(df, k, side=side):
            if t['brk'] is None or len(t['touches']) < 3: continue
            up = side == 'H'          # a line under lows (side L) breaks downward
            bs = break_state(df, piv, t['f'], up, t['brk'])
            if bs['state'] != 'broken': 
                out.append(dict(t=t, brk=bs.get('close'), state=bs['state'], back=bs.get('back'), side=side, ok=False, retest=None, nxt=None, pull=None))
                continue
            b = bs['close']; sw = bs['swing']
            ret = next((m for m in range(b + 1, len(df)) if (
                (h[m] >= t['f'](m) and max(o[m], c[m]) < t['f'](m)) if side == 'L' else (l[m] <= t['f'](m) and min(o[m], c[m]) > t['f'](m)))), None)
            fail = break_state(df, piv, t['f'], not up, b + 1)
            pull = next((p for p in piv if p['i'] > b and p['t'] == ('H' if side == 'L' else 'L')), None)
            ext_t = min(p['p'] for p in t['touches']) if side == 'L' else max(p['p'] for p in t['touches'])
            nxt = next((p for p in piv if pull and p['i'] > pull['i'] and p['t'] == side), None)
            ok = nxt is not None and ((nxt['p'] < ext_t) if side == 'L' else (nxt['p'] > ext_t))
            fk = fail['known'] if fail['state'] == 'broken' else None
            if fk is not None and nxt is not None and fk < nxt['c']: ok = False
            out.append(dict(t=t, brk=b, state='broken', swing=sw, known=bs['known'], retest=ret, pull=pull, nxt=nxt, ok=ok,
                            fail=fail, side=side))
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
        trap = False
        if n >= 2 and piv[n - 2]['t'] == 'L' and lo['p'] < piv[n - 2]['p']:     # v2: K11.16 trap at the low (as extremes())
            pe = pool_event(df, piv, piv[n - 2]['p'], False, piv[n - 1]['i'] + 1, l2['i'] + 1)
            trap = bool(pe and pe['kind'] == 'failed_breakout' and pe['bar'] <= lo['i'])
        out.append(dict(lo=lo, lh=lh, h1=h1, l2=l2, brk=brk, L3=L3, L4=L4 if (L4 and L4['p'] > L3['p']) else None, trap=trap, prevlow=piv[n - 2]))
    return out
