# Ch13 gallery: corrective patterns and diagonals on NIFTY / BANKNIFTY with a detector-defined outcome.
#  zigzag / double zigzag / flat: "held" = price broke B (in the new direction) before breaking C, then reached the start (0)
#                                  before C; "failed" = C broke first.
#  triangle: "held" = close beyond D in the trend direction before a close beyond E.
#  diagonal: "held" = price returned to the diagonal origin before trading beyond wave 5.
import sys; sys.path.insert(0, '/home/claude/trade-data/research/course/ch13_Elliott_Advanced/charts')
from detect13 import *
import json
OUT = '/home/claude/trade-data/research/course/ch13_Elliott_Advanced/charts/gallery/'
TFM = {'W': 'Weekly', 'D': 'Daily', '1H': '1 Hour', '15M': '15 Min'}
TFMR = {'W': 'साप्ताहिक', 'D': 'दैनिक', '1H': '1 तास', '15M': '15 मिनिट'}
def pv_at(sym, tf, k, d0, n):
    df = load(sym, tf); pv = zigzag(df, k=k)
    j = [q for q, p in enumerate(pv) if str(df.index[p[0]])[:len(d0)] == d0][0]
    return pv[j:j + n]
def line_at(p, q, x): return p[1] + (q[1] - p[1]) / (q[0] - p[0]) * (x - p[0])
def box(ax, x, y, s, col=GOLD, ha='left', va='top'):
    ax.text(x, y, s, color=TXT, fontsize=10, fontweight='bold', ha=ha, va=va, zorder=12, linespacing=1.45,
            bbox=dict(boxstyle='round,pad=0.45', fc=BG, ec=col, lw=1.0))

def corr_outcome(df, P0, B, C):
    s = 1 if C[1] < P0[1] else -1; h, l, c = df.high.values, df.low.values, df.close.values
    ent = None
    for i in range(C[0] + 1, len(df)):
        if (l[i] < C[1] if s > 0 else h[i] > C[1]): return 'failed', i, None
        if (c[i] - B[1]) * s > 0: ent = i; break
    if ent is None: return None, None, None
    for i in range(ent + 1, len(df)):
        if (l[i] <= C[1] if s > 0 else h[i] >= C[1]): return 'failed', i, ent
        if (h[i] >= P0[1] if s > 0 else l[i] <= P0[1]): return 'held', i, ent
    return None, None, ent

ITEMS = [('Zigzag', 'NIFTY', 'D', 2.5, '2026-04-21'), ('Zigzag', 'BANKNIFTY', 'D', 3.0, '2021-12-20'), ('Zigzag', 'BANKNIFTY', 'D', 2.5, '2024-07-04'),
         ('Zigzag', 'BANKNIFTY', '15M', 3.0, '2026-07-27 09:15'), ('Zigzag', 'NIFTY', 'D', 3.0, '2015-03-04'), ('Zigzag', 'BANKNIFTY', 'D', 3.0, '2016-09-07'),
         ('Double zigzag', 'NIFTY', 'W', 2.0, '2015-04-17'), ('Double zigzag', 'NIFTY', 'D', 2.0, '2019-06-03'),
         ('Flat', 'NIFTY', 'D', 2.0, '2025-02-05'), ('Flat', 'BANKNIFTY', 'D', 2.5, '2017-08-02'), ('Flat', 'NIFTY', 'D', 2.0, '2023-01-24'),
         ('Triangle', 'NIFTY', '15M', 2.5, '2026-08-04 09:15'), ('Triangle', 'NIFTY', 'D', 1.2, '2018-12-11'), ('Triangle', 'NIFTY', '15M', 1.5, '2026-09-17 11:00'),
         ('Triangle', 'NIFTY', '1H', 1.5, '2026-07-30 14:15'),
         ('Diagonal', 'NIFTY', 'D', 2.0, '2023-07-20'), ('Diagonal', 'BANKNIFTY', '15M', 2.5, '2026-07-14 13:30'),
         ('Diagonal', 'BANKNIFTY', 'W', 3.0, '2022-06-17'), ('Diagonal', 'BANKNIFTY', 'D', 2.5, '2021-04-19')]
MF = []
IDXS = lambda df: [str(t)[:10] for t in df.index]
def env_ok(df, Q):
    h, l = df.high.values, df.low.values
    for x, y in zip(Q[:-1], Q[1:]):
        hi, lo = (x, y) if x[2] == 'H' else (y, x)
        if h[x[0]:y[0] + 1].max() > hi[1] + 1e-9 or l[x[0]:y[0] + 1].min() < lo[1] - 1e-9: return False
    return True
def ring(ax, x, y, nb, yr, col): ax.add_patch(matplotlib.patches.Ellipse((x, y), nb * 0.03, yr * 0.055, fill=False, ec=col, lw=2, zorder=12))
def finish(fig, fn, n, kind, sym, tf, df, P, out, io, cap, extra=None):
    fig.savefig(OUT + fn, facecolor=BG); plt.close(fig)
    m = dict(file=fn, label=kind, tf=TFM[tf], date=str(df.index[P[0][0]])[:16], outcome=out,
             badge_mr='रचना चालली (Played out)' if out == 'held' else 'अपयशी (Failed)', caption_mr=cap,
             pivots=[str(df.index[p[0]])[:16] for p in P], prices=[round(p[1], 1) for p in P], outcome_bar=str(df.index[io])[:16])
    if extra: m.update(extra)
    return m

def tri_2018(n, kind, sym, tf, df, P, r):
    """Audit #4: the old window stopped before the failure. Trade per VG: entry = close beyond D, stop = E;
    C broken = triangle void (contracting rule)."""
    c, h, l = df.close.values, df.high.values, df.low.values; s = r['s']
    ent = next(i for i in range(P[6][0] + 1, len(df)) if (c[i] - P[5][1]) * s > 0)
    stp = next(i for i in range(ent + 1, len(df)) if (l[i] <= P[6][1] if s > 0 else h[i] >= P[6][1]))
    w, ac0, bd0 = tri_width(P); tgt = P[6][1] + s * w
    assert not any((h[i] >= tgt if s > 0 else l[i] <= tgt) for i in range(ent, stp + 1)), 'target was hit first'
    voidc = next(i for i in range(stp, len(df)) if (l[i] < P[4][1] if s > 0 else h[i] > P[4][1]))
    a = P[0][0] - 5; b = voidc + 6
    fig, ax, d, yr = wave_chart(sym, tf, a, b, P, ['', '0', 'A', 'B', 'C', 'D', 'E'], f"{sym} · {TFM[tf]} · Triangle that failed: stop hit, then C broken (one possible count)", '', margin_frac=0.5, extra_y=[tgt])
    nb = len(d)
    for (p, q) in [(P[2], P[4]), (P[3], P[5])]:
        xs = [p[0] - 1, P[-1][0] + 4]; ax.plot([x - a for x in xs], [line_at(p, q, x) for x in xs], color=MUTED, ls='--', lw=1.1)
    for y, txt_, col in [(tgt, f'Thrust target {tgt:,.0f} (not reached)', MUTED), (P[6][1], f'E {P[6][1]:,.0f}: stop', DN), (P[4][1], f'C {P[4][1]:,.0f}: below = triangle void', DN)]:
        ax.plot([P[6][0] - a, nb + 1], [y, y], color=col, ls=':' if col == MUTED else '--', lw=1.1)
        ax.text(nb + 1.5, y, txt_, color=TXT, fontsize=9, fontweight='bold', ha='left', va='center', zorder=11, bbox=dict(boxstyle='round,pad=0.22', fc=BG, ec=col, lw=0.9))
    ax.scatter([ent - a], [c[ent]], s=90, color=GOLD, zorder=13, edgecolors=BG)
    tag(ax, f'Entry: close above D {c[ent]:,.0f}', (ent - a, c[ent]), (ent - a - 2, c[ent] + 0.12 * yr), color=GOLD, fs=9.5)
    ring(ax, stp - a, P[6][1], nb, yr, DN); tag(ax, f'Stop hit ({str(df.index[stp])[:10]})', (stp - a, P[6][1]), (stp - a - 7, P[6][1] - 0.1 * yr), color=DN, fs=9.5)
    ring(ax, voidc - a, l[voidc] if s > 0 else h[voidc], nb, yr, DN)
    box(ax, nb * 0.62, ax.get_ylim()[0] + 0.03 * yr, f"Entry {str(df.index[ent])[:10]} (close above D)\nE broken {str(df.index[stp])[:10]}: stop hit\nC broken {str(df.index[voidc])[:10]}: triangle void\nOutcome: failed", col=DN, va='bottom')
    fn = f"{kind}_{tf}_{str(df.index[P[0][0]])[:10].replace('-', '')}_{n}.png"
    return finish(fig, fn, n, kind, sym, tf, df, P, 'failed', stp, f"{sym} · दैनिक · त्रिकोण अयशस्वी: D वर entry नंतर E तुटला (stop), मग C तुटला (एक संभाव्य काउंट)",
                  dict(entry_bar=str(df.index[ent])[:10], stop_bar=str(df.index[stp])[:10], c_broken_bar=str(df.index[voidc])[:10]))

def diag_w2022(n, kind, sym, tf, df, P, r):
    """Audit #15: stop (beyond wave 5) and invalidation (wave 5 longer than wave 3, VG p.11) are different events."""
    h = df.high.values
    w3 = P[3][1] - P[2][1]; lim = P[4][1] + w3
    stp = next(i for i in range(P[5][0] + 1, len(df)) if h[i] > P[5][1])
    inv = next(i for i in range(P[5][0] + 1, len(df)) if h[i] > lim)
    span = P[-1][0] - P[0][0]; a = max(0, P[0][0] - max(5, span // 5)); b = min(len(df), inv + max(8, span // 4))
    fig, ax, d, yr = wave_chart(sym, tf, a, b, P, ['0', '1', '2', '3', '4', '5'], f"{sym} · {TFM[tf]} · Diagonal that failed: stop hit, later invalidated (one possible count)", '', margin_frac=0.06)
    nb = len(d)
    for (p, q) in [(P[1], P[3]), (P[2], P[4])]:
        xs = [p[0] - 1, P[-1][0] + 4]; ax.plot([x - a for x in xs], [line_at(p, q, x) for x in xs], color=MUTED, ls='--', lw=1.1)
    ax.plot([P[5][0] - a, nb - 1], [P[5][1]] * 2, color=DN, ls='--', lw=1.0); ax.plot([P[5][0] - a + 3, nb - 1], [lim] * 2, color=GOLD, ls=':', lw=1.2)
    ring(ax, stp - a, h[stp], nb, yr, DN); tag(ax, f'Stop hit: above wave-5 top {P[5][1]:,.0f}', (stp - a, h[stp]), (stp - a - 14, h[stp] + 0.1 * yr), color=DN, fs=9.5)
    ring(ax, inv - a, h[inv], nb, yr, GOLD); tag(ax, f'Invalid: wave 5 > wave 3 (above {lim:,.0f})', (inv - a, h[inv]), (inv - a - 10, h[inv] + 0.19 * yr), color=GOLD, fs=9.5)
    box(ax, 1, ax.get_ylim()[1] - 0.04 * yr, f"Wedge: 4 overlaps 1\nStop hit {str(df.index[stp])[:10]} (above wave 5)\nInvalid {str(df.index[inv])[:10]}: wave 5 > wave 3\nOutcome: failed", col=DN, va='top')
    fn = f"{kind}_{tf}_{str(df.index[P[0][0]])[:10].replace('-', '')}_{n}.png"
    return finish(fig, fn, n, kind, sym, tf, df, P, 'failed', stp, f"{sym} · साप्ताहिक · डायगोनल: वेव्ह 5 पलीकडे stop लागला; नंतर वेव्ह 5 > वेव्ह 3 झाल्याने रचना रद्द (एक संभाव्य काउंट)",
                  dict(stop_bar=str(df.index[stp])[:10], invalid_bar=str(df.index[inv])[:10], invalid_level=round(lim, 1)))

def diag_2023(n, kind, sym, tf, df, P0, r):
    """Audit #16: an ending diagonal is a 5th or C wave (VG p.235). Larger degree: wave 4 = zigzag A-B-C whose C is the
    ending diagonal (i)-(v); wave 5 follows (same count as chart_abc_real)."""
    pv = zigzag(df, k=1.5); I = IDXS(df)
    at = lambda d: [p for p in pv if I[p[0]] == d][0]
    BIG = [at('2023-07-20'), at('2023-08-03'), at('2023-08-09'), at('2023-08-31'), at('2023-09-15')]   # 3, A, B, C(=4), 5
    P = [at(x) for x in ('2023-08-09', '2023-08-18', '2023-08-24', '2023-08-25', '2023-08-30', '2023-08-31')]
    assert env_ok(df, BIG) and env_ok(df, P)
    dg = diagonal(P); assert dg; w = dg['w']; assert P[4][1] > P[1][1]
    zz = zigzag_abc(BIG[:4]); assert zz
    out, io = diag_outcome(df, P); assert out == 'held'
    a = BIG[0][0] - 6; b = BIG[4][0] + 6
    fig, ax, d, yr = wave_chart(sym, tf, a, b, BIG, ['3', 'A', 'B', 'C = 4', '5'], f"{sym} · {TFM[tf]} · Ending diagonal as wave C of a wave-4 zigzag (one possible count)", '',
                                sub=P, sub_labels=['', '(i)', '(ii)', '(iii)', '(iv)', ''], margin_frac=0.06)
    nb = len(d)
    for (p, q) in [(P[1], P[3]), (P[2], P[4])]:
        xs = [p[0] - 1, P[-1][0] + 3]; ax.plot([x - a for x in xs], [line_at(p, q, x) for x in xs], color=MUTED, ls='--', lw=1.1)
    ax.plot([P[0][0] - a, io - a + 2], [P[0][1]] * 2, color=GOLD, ls=':', lw=1.1)
    ring(ax, io - a, P[0][1], nb, yr, UP); tag(ax, f'Back to diagonal origin {P[0][1]:,.0f}', (io - a, P[0][1]), (io - a - 9, P[0][1] + 0.1 * yr), color=UP, fs=9.5)
    box(ax, nb * 0.15, ax.get_ylim()[1] - 0.03 * yr, f"Wave 4 = zigzag: B {zz['rb']*100:.0f}% of A, C = {zz['rc']:.2f} x A\nC = ending diagonal (i)-(v), (iv) overlaps (i)\n(iii) {w[2]:,.0f} < (i) {w[0]:,.0f} · (v) {w[4]:,.0f} < (iii) · (iv) < (ii)\nOutcome: back to origin, then wave 5", col=UP, va='top')
    fn = f"{kind}_{tf}_{str(df.index[P0[0][0]])[:10].replace('-', '')}_{n}.png"
    return finish(fig, fn, n, kind, sym, tf, df, P, 'held', io, f"{sym} · दैनिक · वेव्ह 4 चा zigzag; त्याची C = ending diagonal; भाव diagonal च्या सुरुवातीपर्यंत परत, मग वेव्ह 5 (एक संभाव्य काउंट)",
                  dict(big=[str(df.index[p[0]])[:10] for p in BIG], big_prices=[round(p[1], 1) for p in BIG], big_labels=['3', 'A', 'B', 'C=4', '5']))

def range_1h(n, kind, sym, tf, df, P, r):
    """Audit S1: legs A->B and D->E of this 'triangle' are overnight gaps, so a 3-3-3-3-3 structure cannot be shown.
    No A-E labels: a neutral sideways range after a rise, which broke the other way (why a stop is needed)."""
    c, h, l = df.close.values, df.high.values, df.low.values
    i0, iE = P[1][0], P[6][0]
    # Audit F9: the rise starts at the true swing low after the 29 Jul 14:15 high (30 Jul 09:15, 24,187), not at the later low 24,227
    _I = [str(t)[:16] for t in df.index]; ih = _I.index('2026-07-29 14:15')
    ist = ih + int(np.argmin(l[ih:i0 + 1])); P = [(ist, l[ist], 'L')] + list(P[1:])
    assert l[ist:i0 + 1].min() == P[0][1] and h[ih:i0].max() < P[1][1]
    hi, lo = h[i0:iE + 1].max(), l[i0:iE + 1].min()
    assert hi == P[1][1] and P[0][1] < lo                       # range starts at the top of the rise; rise started below it
    br = next(i for i in range(iE + 1, len(df)) if c[i] < lo)
    assert all(c[i] <= hi for i in range(iE + 1, br + 1))        # no close above the range before the break
    i1 = br - 1
    a = P[0][0] - 6; b = min(len(df), br + 20)
    fig, ax, d, yr = wave_chart(sym, tf, a, b, [P[0], P[1]], ['', ''], f"{sym} · {TFM[tf]} · Sideways overlapping range after a rise broke the other way (no triangle count)", '', margin_frac=0.45)
    nb = len(d)
    ax.add_patch(matplotlib.patches.Rectangle((i0 - a - 0.5, lo), i1 - i0 + 1, hi - lo, color=BLUE, alpha=0.10, zorder=1))
    ax.add_patch(matplotlib.patches.Rectangle((i0 - a - 0.5, lo), i1 - i0 + 1, hi - lo, fill=False, ec=BLUE, lw=1.0, zorder=1))
    for y, txt_, col in [(hi, f'Range high {hi:,.0f}', MUTED), (lo, f'Range low {lo:,.0f}: stop for a long', DN)]:
        ax.plot([i0 - a, nb + 1], [y, y], color=col, ls='--', lw=1.1)
        ax.text(nb + 1.5, y, txt_, color=TXT, fontsize=9, fontweight='bold', ha='left', va='center', zorder=11, bbox=dict(boxstyle='round,pad=0.22', fc=BG, ec=col, lw=0.9))
    ring(ax, br - a, c[br], nb, yr, DN)
    tag(ax, f'Close below the range {str(df.index[br])[5:16]}', (br - a, c[br]), (br - a - 6, c[br] - 0.12 * yr), color=DN, fs=9.5)
    box(ax, nb * 0.2, ax.get_ylim()[0] + 0.03 * yr, f"Rise {P[0][1]:,.0f} -> {hi:,.0f}, then a sideways range\nIt broke down, not up: low {l[br:b].min():,.0f} in the next {b - br} bars\nLegs are overnight gaps: no 3-3-3-3-3 count\nLesson: a stop is needed", col=DN, va='bottom')
    fn = f"{kind}_{tf}_{str(df.index[P[0][0]])[:10].replace('-', '')}_{n}.png"
    return finish(fig, fn, n, 'Range', sym, tf, df, P, 'failed', br, f"{sym} · 1 तास · तेजीनंतरची बाजूची overlapping हालचाल उलट दिशेने तुटली: stop आवश्यक",
                  dict(range_high=round(hi, 1), range_low=round(lo, 1), break_bar=str(df.index[br])[:16], note='no triangle labels (audit S1)'))

SPECIAL = {12: tri_2018, 14: range_1h, 15: diag_2023, 17: diag_w2022}
for n, (kind, sym, tf, k, d0) in enumerate(ITEMS):
    df = load(sym, tf); nP = {'Zigzag': 4, 'Flat': 4, 'Double zigzag': 8, 'Triangle': 7, 'Diagonal': 6}[kind]
    P = pv_at(sym, tf, k, d0, nP)
    if kind == 'Zigzag': r = zigzag_abc(P); labels = ['0', 'A', 'B', 'C']
    elif kind == 'Flat':
        r = flat_abc(P); labels = ['0', 'A', 'B', 'C']
        if r and r['rb'] > 1.0 and r['rc'] > 1.0 and r['kind'] == 'regular': r['kind'] = 'expanded'   # B beyond A start, C beyond A end
    elif kind == 'Double zigzag': r = dzz(P); labels = ['0', 'a', 'b', 'W', 'X', 'a', 'b', 'Y']
    elif kind == 'Triangle': r = triangle7(P); labels = ['', '0', 'A', 'B', 'C', 'D', 'E']
    else: r = diagonal(P); labels = ['0', '1', '2', '3', '4', '5']
    assert r, (kind, sym, tf, d0)
    if kind in ('Zigzag', 'Flat', 'Double zigzag'):
        B, C = (P[2], P[3]) if nP == 4 else (P[6], P[7])
        out, io, ent = corr_outcome(df, P[0], B, C)
    else: ent = 1
    if kind == 'Triangle': out, io = tri_outcome(df, P, r['s'])
    elif kind == 'Diagonal': out, io = diag_outcome(df, P)
    assert out, (kind, sym, d0)
    if n in SPECIAL:
        MF.append(SPECIAL[n](n, kind, sym, tf, df, P, r)); continue
    span = P[-1][0] - P[0][0]
    a = max(0, P[0][0] - max(5, span // 5)); b = min(len(df), max(io, P[-1][0]) + max(8, span // 4))
    sub = kind + (f" ({r['kind']})" if kind == 'Flat' else '')
    title = f"{sym} · {TFM[tf]} · {sub}: one possible count"
    fig, ax, d, yr = wave_chart(sym, tf, a, b, P, labels, title, '', margin_frac=0.06)
    nb = len(d)
    if kind in ('Triangle', 'Diagonal'):
        prs = [(P[2], P[4]), (P[3], P[5])] if kind == 'Triangle' else [(P[1], P[3]), (P[2], P[4])]
        for (p, q) in prs:
            xs = [p[0] - 1, P[-1][0] + 4]; ax.plot([x - a for x in xs], [line_at(p, q, x) for x in xs], color=MUTED, ls='--', lw=1.1)
    yo = df.close.values[io]
    ax.add_patch(matplotlib.patches.Ellipse((io - a, yo), nb * 0.03, yr * 0.055, fill=False, ec=UP if out == 'held' else DN, lw=2, zorder=12))
    if kind == 'Zigzag': info = f"B = {r['rb']*100:.0f}% of A\nC = {r['rc']:.2f} x A"
    elif kind == 'Flat': info = f"{r['kind'].capitalize()} flat\nB = {r['rb']*100:.0f}% of A" + (' (beyond 0)' if r['rb'] > 1 else '') + f"\nC = {r['rc']:.2f} x A"
    elif kind == 'Double zigzag': info = f"X = {r['x']*100:.0f}% of W\nY = {r['y']:.2f} x W"
    elif kind == 'Triangle': info = 'Each leg inside the last\nthrust ' + ('came' if out == 'held' else 'failed: broke the other way')
    else: info = 'Wedge: 4 overlaps 1\n' + ('back to origin' if out == 'held' else 'new extreme: idea wrong')
    ok = {'held': 'Outcome: played out', 'failed': 'Outcome: failed'}[out]
    s_up = P[1][1] > P[0][1]
    box(ax, 1, ax.get_ylim()[1] - 0.04 * yr if s_up else ax.get_ylim()[0] + 0.04 * yr, info + '\n' + ok, col=UP if out == 'held' else DN, va='top' if s_up else 'bottom')
    fn = f"{kind.replace(' ', '')}_{tf}_{str(df.index[P[0][0]])[:10].replace('-', '')}_{n}.png"
    fig.savefig(OUT + fn, facecolor=BG); plt.close(fig)
    mr = {'Zigzag': 'झिगझॅग', 'Flat': 'फ्लॅट', 'Double zigzag': 'डबल झिगझॅग', 'Triangle': 'त्रिकोण', 'Diagonal': 'डायगोनल'}[kind]
    if kind in ('Zigzag', 'Flat', 'Double zigzag'):
        res_mr = 'B तुटल्यावर भाव करेक्शनच्या सुरुवातीपर्यंत गेला' if out == 'held' else ('B तुटण्याआधी C चे टोक तुटले: करेक्शन संपले नव्हते, ट्रेड झालाच नाही' if ent is None else 'B नंतर C चे टोक तुटले: स्टॉप लागला')
    elif kind == 'Triangle':
        res_mr = 'D तुटून ट्रेंडच्या दिशेने धक्का आला' if out == 'held' else 'भाव उलट्या दिशेने तुटला: त्रिकोण वाचन चुकले'
    else:
        res_mr = 'भाव डायगोनलच्या सुरुवातीपर्यंत परत गेला' if out == 'held' else 'वेव्ह 5 पलीकडे नवीन टोक: कल्पना चुकीची'
    cap = f"{sym} · {TFMR[tf]} · {mr}: {res_mr} (एक संभाव्य काउंट)"
    MF.append(dict(file=fn, label=kind, tf=TFM[tf], date=str(df.index[P[0][0]])[:16], outcome=out,
                   badge_mr='रचना चालली (Played out)' if out == 'held' else 'अपयशी (Failed)', caption_mr=cap,
                   pivots=[str(df.index[p[0]])[:16] for p in P], prices=[round(p[1], 1) for p in P], outcome_bar=str(df.index[io])[:16]))
json.dump(MF, open(OUT + 'manifest.json', 'w'), indent=1, ensure_ascii=False)
from collections import Counter
print(len(MF), Counter((m['label'], m['outcome']) for m in MF))
