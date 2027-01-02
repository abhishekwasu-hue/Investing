# Ch13 real-data charts (pattern examples + entry setups + stop management). Pivots come from the swing detector;
# every example was checked by eye. Each count is "one possible count".
import sys; sys.path.insert(0, '/home/claude/trade-data/research/course/ch13_Elliott_Advanced/charts')
from detect13 import *
import json
OUT = '/home/claude/trade-data/research/course/ch13_Elliott_Advanced/charts/'
MF = []

def pv_from(sym, tf, k, d0, n):
    df = load(sym, tf); pv = zigzag(df, k=k)
    j = [q for q, p in enumerate(pv) if str(df.index[p[0]])[:len(d0)] == d0][0]
    return pv[j:j + n]
def ds(sym, tf, i): return str(load(sym, tf).index[i])[:16]
def box(ax, x, y, s, col=GOLD, fs=10, ha='left', va='top'):
    ax.text(x, y, s, color=TXT, fontsize=fs, fontweight='bold', ha=ha, va=va, zorder=12, linespacing=1.45,
            bbox=dict(boxstyle='round,pad=0.45', fc=BG, ec=col, lw=1.0))
def hl(ax, y, x0, x1, col, ls='--', lw=1.2): ax.plot([x0, x1], [y, y], color=col, ls=ls, lw=lw, zorder=2)
def rlabel(ax, y, txt_, col, x):
    ax.text(x, y, txt_, color=TXT, fontsize=9, fontweight='bold', ha='left', va='center', zorder=11,
            bbox=dict(boxstyle='round,pad=0.22', fc=BG, ec=col, lw=0.9))
def marker(ax, x, y, col, s=90): ax.scatter([x], [y], s=s, color=col, zorder=13, edgecolors=BG, linewidths=1)
def line_at(p, q, x): return p[1] + (q[1] - p[1]) / (q[0] - p[0]) * (x - p[0])
def rec(file, **kw): kw['file'] = file; MF.append(kw)

# ---------- R1 ending diagonal + entries (NIFTY daily) ----------
# An ending diagonal can only be a fifth wave or a C wave (VG p.235), so the larger-degree count is shown:
# 0-1-2-3-4 of a falling impulse, and wave 5 = contracting ending diagonal (i)-(v). Every point is a real swing
# (checked: each segment's highs / lows stay inside its two end points).
sym, tf = 'NIFTY', 'D'; df = load(sym, tf)
c = df.close.values; h = df.high.values; l = df.low.values
IDX = [str(t)[:10] for t in df.index]
def piv(d, k): i = IDX.index(d); return (i, h[i] if k == 'H' else l[i], k)
# Audit F1: same count as Part 5 (ex_make.py): 0 = 26,373 (5 Jan), 1 = 24,572 (1 Feb), 2 = 26,341 (3 Feb), 3 = 22,955,
# 4 = 23,862, 5 = 22,183 (= (v) of the ending diagonal).
BIG = [piv('2026-01-05', 'H'), piv('2026-02-01', 'L'), piv('2026-02-03', 'H'), piv('2026-03-16', 'L'), piv('2026-03-18', 'H'), piv('2026-04-02', 'L')]
P = [BIG[4], piv('2026-03-23', 'L'), piv('2026-03-25', 'H'), piv('2026-03-30', 'L'), piv('2026-04-01', 'H'), BIG[5]]   # diagonal 0,(i)..(v)
def env_ok(Q):
    for x, y in zip(Q[:-1], Q[1:]):
        hi, lo = (x, y) if x[2] == 'H' else (y, x)
        if h[x[0]:y[0] + 1].max() > hi[1] + 1e-9 or l[x[0]:y[0] + 1].min() < lo[1] - 1e-9: return False
    return True
assert env_ok(BIG[:5]) and env_ok(P), 'pivot is not a true swing extreme'
ib = impulse_check(BIG); assert ib['valid'] and ib['new5'], ib
dg = diagonal(P); assert dg, 'diagonal rules fail'
w = dg['w']; assert P[4][1] > P[1][1]          # (iv) overlaps (i)
out, io = diag_outcome(df, P)
ent_c = next(i for i in range(P[5][0] + 1, len(df)) if c[i] > P[4][1])                  # close above wave-(iv) high
assert all(l[i] > P[5][1] for i in range(P[5][0] + 1, ent_c + 1))
hit = next(i for i in range(ent_c, len(df)) if h[i] >= P[0][1] or l[i] <= P[5][1])
a, b = BIG[0][0] - 6, hit + 8
fig, ax, d, yr = wave_chart(sym, tf, a, b, BIG, ['0', '1', '2', '3', '4', '5 = (v)'], 'NIFTY · Daily · Ending diagonal as wave 5 of a falling impulse, then reversal (one possible count)', '',
                            sub=P, sub_labels=['', '(i)', '(ii)', '(iii)', '(iv)', ''], margin_frac=0.62)
nb = len(d)
for (p, q, col) in [(P[1], P[3], MUTED), (P[2], P[4], BLUE)]:
    xs = [p[0] - 2, P[5][0] + 4]; ax.plot([x - a for x in xs], [line_at(p, q, x) for x in xs], color=col, ls='--', lw=1.1)
hl(ax, P[0][1], P[0][0] - a, nb + 1, GOLD, ls=':'); rlabel(ax, P[0][1], f'Diagonal origin {fmt(P[0][1])}: minimum target', GOLD, nb + 1.5)
hl(ax, P[4][1], P[4][0] - a, nb + 1, UP); rlabel(ax, P[4][1], f'Wave-(iv) high {fmt(P[4][1])}: entry trigger', UP, nb + 1.5)
hl(ax, P[5][1], P[5][0] - a, nb + 1, DN); rlabel(ax, P[5][1], f'Stop: below wave-5 low {fmt(P[5][1])}', DN, nb + 1.5)
marker(ax, ent_c - a, c[ent_c], GOLD)
tag(ax, f'Entry: close above (iv) {fmt(c[ent_c])}', (ent_c - a, c[ent_c]), (ent_c - a + 9, c[ent_c] + 0.1 * yr), color=GOLD)
if h[hit] >= P[0][1]:
    marker(ax, hit - a, P[0][1], UP); tag(ax, f'Origin reached ({str(df.index[hit])[:10]})', (hit - a, P[0][1]), (hit - a - 4, P[0][1] + 0.12 * yr), color=UP)
box(ax, 1, ax.get_ylim()[0] + 0.04 * yr, f'Larger degree: 0-5 falling impulse (as in Part 5)\nWave 5 = ending diagonal (i)-(v)\n(iii) {fmt(w[2])} < (i) {fmt(w[0])} · (v) {fmt(w[4])} < (iii)\n(iv) {fmt(w[3])} < (ii) {fmt(w[1])} · (iv) overlaps (i)', va='bottom')
save(fig, OUT + 'chart_ending_diag.png')
rec('chart_ending_diag.png', sym=sym, tf=tf, big=[ds(sym, tf, p[0]) for p in BIG], big_prices=[round(p[1], 1) for p in BIG],
    pivots=[ds(sym, tf, p[0]) for p in P], prices=[round(p[1], 1) for p in P], outcome=out, origin_hit=ds(sym, tf, hit) if h[hit] >= P[0][1] else None,
    entry_w4=round(c[ent_c], 1), entry_w4_bar=ds(sym, tf, ent_c), legs=[round(x) for x in w],
    entry_line=round(c[ent_c], 1), entry_line_note='same bar: close above wave (iv) is also beyond the 2-4 line')

# ---------- R2 zigzag with Fibonacci (NIFTY daily) ----------
sym, tf = 'NIFTY', 'D'; P = pv_from(sym, tf, 3.0, '2022-12-01', 4); df = load(sym, tf)
p0, pA, pB, pC = [p[1] for p in P]; A = p0 - pA
fibs = [(pA + A * r, f'B {r*100:.1f}% of A {fmt(pA + A * r)}', MUTED, P[1][0]) for r in (0.5, 0.618, 0.786)]
fibs += [(pB - A * r, f'C = {r} x A  {fmt(pB - A * r)}', DN, P[2][0]) for r in (0.618, 1.0, 1.618)]
a, b = P[0][0] - 25, P[3][0] + 25
fig, ax, d, yr = wave_chart(sym, tf, a, b, P, ['0', 'A', 'B', 'C'], 'NIFTY · Daily · Zigzag 5-3-5 with Fibonacci checks (one possible count)', '', fibs=fibs, margin_frac=0.32, pad=0.06, extra_y=[f[0] for f in fibs])
box(ax, 1, ax.get_ylim()[0] + 0.04 * yr, f'A = {fmt(A)} pts\nB = {(pB-pA)/A*100:.0f}% of A\nC = {(pB-pC)/A:.2f} x A', va='bottom')
save(fig, OUT + 'chart_zigzag.png')
rec('chart_zigzag.png', sym=sym, tf=tf, pivots=[ds(sym, tf, p[0]) for p in P], prices=[round(x) for x in (p0, pA, pB, pC)], rb=round((pB - pA) / A, 3), rc=round((pB - pC) / A, 3))

# ---------- R3 double zigzag (NIFTY daily) ----------
# Audit R1 N9: Y ends at the true low of the correction, 29 Feb 2016 (6,826), not at 12 Feb (6,870). The c wave of Y
# (7,600 -> 6,826) is shown as five smaller waves (i)-(v) from the k 1.0 swings, and every point is checked as a true extreme.
sym, tf = 'NIFTY', 'D'; df = load(sym, tf); P = pv_from(sym, tf, 2.0, '2015-10-26', 8)
_I = [str(t)[:10] for t in df.index]; _pv1 = zigzag(df, k=1.0); _at = lambda dd: [q for q in _pv1 if _I[q[0]] == dd][0]
P[7] = _at('2016-02-29')
SUBC = [P[6], _at('2016-02-03'), _at('2016-02-08'), _at('2016-02-12'), _at('2016-02-22'), P[7]]
def _env(Q):
    for x, y in zip(Q[:-1], Q[1:]):
        hi, lo = (x, y) if x[2] == 'H' else (y, x)
        if df.high.values[x[0]:y[0] + 1].max() > hi[1] + 1e-9 or df.low.values[x[0]:y[0] + 1].min() < lo[1] - 1e-9: return False
    return True
assert _env(P) and _env(SUBC)
r = dzz(P); assert r, 'double zigzag rules fail'
rc5 = impulse_check(SUBC); assert rc5['valid'] and rc5['new5'], rc5
a, b = P[0][0] - 10, P[7][0] + 25
assert df.low.values[P[7][0]:b].min() >= P[7][1]
fig, ax, d, yr = wave_chart(sym, tf, a, b, P, ['0', 'a', 'b', 'W', 'X', 'a', 'b', 'Y'], 'NIFTY · Daily · Double zigzag W-X-Y, Y ends at the true low (one possible count)', '',
                            sub=SUBC, sub_labels=['', '(i)', '(ii)', '(iii)', '(iv)', ''], margin_frac=0.05)
W = P[0][1] - P[3][1]; Y = P[4][1] - P[7][1]
box(ax, len(d) * 0.98, ax.get_ylim()[1] - 0.04 * yr, f'W = {fmt(W)} pts\nX = {r["x"]*100:.0f}% of W\nY = {fmt(Y)} pts = {Y/W:.2f} x W\nc of Y = five waves (i)-(v)', ha='right')
save(fig, OUT + 'chart_dzz.png')
rec('chart_dzz.png', sym=sym, tf=tf, pivots=[ds(sym, tf, p[0]) for p in P], prices=[round(p[1]) for p in P], x=round(r['x'], 3), y=round(Y / W, 3))

# ---------- R4/R5 flats (NIFTY weekly) ----------
for fn, d0, kind in [('chart_flat_regular.png', '2022-01-21', 'Regular'), ('chart_flat_expanded.png', '2019-04-19', 'Expanded')]:
    sym, tf = 'NIFTY', 'W'; P = pv_from(sym, tf, 2.0, d0, 4); r = flat_abc(P); df = load(sym, tf)
    # Audit R1 N10: no bar before 0 inside the window may be beyond 0; the window starts after the last such bar.
    s_ = 1 if P[1][1] < P[0][1] else -1; hv = df.high.values if s_ > 0 else -df.low.values
    prior = [i for i in range(P[0][0] - 14, P[0][0]) if hv[i] > (P[0][1] if s_ > 0 else -P[0][1])]
    a, b = (max(prior) + 1 if prior else P[0][0] - 14), P[3][0] + 14
    fig, ax, d, yr = wave_chart(sym, tf, a, b, P, ['0', 'A', 'B', 'C'], f'NIFTY · Weekly · {kind} flat 3-3-5 (one possible count)', '', margin_frac=0.25)
    nb = len(d)
    hl(ax, P[0][1], P[0][0] - a, nb + 1, GOLD, ls=':'); rlabel(ax, P[0][1], f'Start 0: {fmt(P[0][1])}', GOLD, nb + 1.5)
    hl(ax, P[1][1], P[1][0] - a, nb + 1, BLUE, ls=':'); rlabel(ax, P[1][1], f'End of A: {fmt(P[1][1])}', BLUE, nb + 1.5)
    note_ = (f'\nEarlier high {fmt(df.high.values[max(prior)])} ({str(df.index[max(prior)])[:7]}) is before this window' if prior else '')
    note_ = (f'\nEarlier high {fmt(df.high.values[max(prior)])}\n({df.index[max(prior)]:%b %Y}) is before\nthis window' if prior else '')
    if prior: box(ax, len(d) * 1.235, P[0][1] - 0.07 * yr, f'B = {r["rb"]*100:.0f}% of A\nC = {r["rc"]:.2f} x A' + note_, va='top', ha='right')
    else: box(ax, 1, ax.get_ylim()[0] + 0.04 * yr, f'B = {r["rb"]*100:.0f}% of A\nC = {r["rc"]:.2f} x A', va='bottom')
    save(fig, OUT + fn)
    rec(fn, sym=sym, tf=tf, pivots=[ds(sym, tf, p[0]) for p in P], prices=[round(p[1]) for p in P], rb=round(r['rb'], 3), rc=round(r['rc'], 3), kind=kind)

# ---------- R6 overlapping correction + break (BANKNIFTY 1 hour) ----------
# Audit R5 N1: this sideways move was labelled a contracting triangle, but Part 5 counts the same move as wave 2 (W-X-Y),
# leg A is a single leg (not a three), and a triangle cannot be wave 2. No triangle in the intraday data passes every rule
# with all five legs verifiable as threes (scan logged in fixlog_A.md), so the triangle chart is retired.
# This neutral chart keeps the Sadowski idea only: overlap + contraction = correction; entry on the first close beyond
# the last minor swing of the correction, in the direction of the prior move; stop at the nearest minor swing.
sym, tf = 'BANKNIFTY', '1H'; P = pv_from(sym, tf, 2.5, '2026-09-03 09:15', 7); df = load(sym, tf)
c, h, l = df.close.values, df.high.values, df.low.values
i0, iL = P[1][0], P[6][0]                                   # correction: from the low after the fall to the last minor high
lo_c, hi_c = l[i0:iL + 1].min(), h[i0:iL + 1].max()
assert lo_c == P[1][1] and P[0][1] > hi_c                    # prior fall from P0; the correction stays below its start
swl, swh = P[5], P[6]                                       # last minor swing low / high inside the correction
assert swl[2] == 'L' and swh[2] == 'H'
io = next(i for i in range(iL + 1, len(df)) if c[i] < swl[1])
assert h[iL + 1:io + 1].max() <= swh[1]
ex = next((i for i in range(io + 1, len(df)) if h[i] >= swh[1]), None)
a, b = P[0][0] - 4, min(len(df), io + 30)
fig, ax, d, yr = wave_chart(sym, tf, a, b, [P[0], P[1]], ['', ''], 'BANKNIFTY · 1 Hour · Overlapping correction, then the break in the direction of the fall', '', margin_frac=0.55, connect=True)
nb = len(d)
ax.add_patch(Rectangle((i0 - a - 0.5, lo_c), iL - i0 + 1, hi_c - lo_c, color=BLUE, alpha=0.10, zorder=1))
ax.add_patch(Rectangle((i0 - a - 0.5, lo_c), iL - i0 + 1, hi_c - lo_c, fill=False, ec=BLUE, lw=1.0, zorder=1))
tag(ax, 'Correction: overlapping, narrowing candles', ((i0 + iL) / 2 - a, hi_c), ((i0 + iL) / 2 - a, hi_c + 0.1 * yr), color=BLUE)
hl(ax, swl[1], swl[0] - a, nb + 1, GOLD); rlabel(ax, swl[1], f'Minor swing low {fmt(swl[1])}: entry on close below', GOLD, nb + 1.5)
hl(ax, swh[1], swh[0] - a, nb + 1, DN); rlabel(ax, swh[1], f'Stop {fmt(swh[1])} (minor swing high)', DN, nb + 1.5)
marker(ax, io - a, c[io], GOLD); tag(ax, f'Entry {fmt(c[io])}', (io - a, c[io]), (io - a + 6, c[io] + 0.06 * yr), color=GOLD)
lowafter = l[io:b].min()
box(ax, 1, ax.get_ylim()[0] + 0.04 * yr, f'Prior fall {fmt(P[0][1])} -> {fmt(P[1][1])}\nEntry {str(df.index[io])[:16]}\nLowest after entry in window {fmt(lowafter)}' + ('' if ex is None or ex >= b else f'\nStop hit {str(df.index[ex])[:16]}'), va='bottom')
save(fig, OUT + 'chart_overlap_break.png')
rec('chart_overlap_break.png', sym=sym, tf=tf, prior_fall=[ds(sym, tf, P[0][0]), round(P[0][1], 1), ds(sym, tf, P[1][0]), round(P[1][1], 1)],
    correction=[ds(sym, tf, i0), ds(sym, tf, iL)], swing_low=round(swl[1], 1), swing_high=round(swh[1], 1), entry=round(c[io], 1), entry_bar=ds(sym, tf, io),
    stop_hit=ds(sym, tf, ex) if ex is not None and ex < b else None, low_after=round(lowafter, 1))
# retired triangle chart: manifest alias kept only so the course PPTX script still runs (its slide text must be rewritten)
rec('chart_triangle.png', retired=True, note='retired after audit R5 N1: not a triangle (wave 2 W-X-Y in Part 5); use chart_overlap_break.png',
    sym=sym, tf=tf, pivots=[ds(sym, tf, p[0]) for p in P], prices=[round(p[1]) for p in P], width=0, target=0, outcome=None, entry_bar=ds(sym, tf, io), entry=round(c[io]), low_after=round(lowafter))

# ---------- R7 wave-3 entry + R12 stop management (BANKNIFTY daily) ----------
sym, tf = 'BANKNIFTY', 'D'; P = pv_from(sym, tf, 2.5, '2025-03-11', 6); df = load(sym, tf)
c = df.close.values; h = df.high.values; l = df.low.values
# Audit R1 N11: price went above the old '5' (57,050, 9 Jun 2025) right after it; wave 5 ends at the true high of the
# advance, 57,628 (2 Jul 2025). Checked: no low below wave 4 before it, and no later bar in the windows above it.
_I = [str(t)[:10] for t in df.index]
P[5] = [q for q in zigzag(df, k=2.5) if _I[q[0]] == '2025-07-02'][0]
assert l[P[4][0]:P[5][0] + 1].min() >= P[4][1] and h[P[4][0]:P[5][0] + 1].max() == P[5][1]
_ri = impulse_check(P); assert _ri['valid'] and _ri['new5'], _ri
W1 = P[1][1] - P[0][1]; ent = next(i for i in range(P[2][0] + 1, len(df)) if c[i] > P[1][1])
sl = P[2][1]; t1 = P[2][1] + 1.0 * W1; t2 = P[2][1] + 1.618 * W1
hit2 = next((i for i in range(ent, len(df)) if h[i] >= t2), None)
a, b = P[0][0] - 6, P[3][0] + 10
fig, ax, d, yr = wave_chart(sym, tf, a, b, P[:4], ['0', '1', '2', '3'], 'BANKNIFTY · Daily · Wave-3 setup: buy the break of wave 1, stop under wave 2', '', margin_frac=0.3)
nb = len(d)
hl(ax, c[ent], ent - a, nb + 1, GOLD); rlabel(ax, c[ent], f'Entry {fmt(c[ent])} (close above wave 1)', GOLD, nb + 1.5)
hl(ax, sl, P[2][0] - a, nb + 1, DN); rlabel(ax, sl, f'Stop {fmt(sl)} (wave-2 low)', DN, nb + 1.5)
hl(ax, t1, ent - a, nb + 1, UP, ls=':'); rlabel(ax, t1, f'W3 = 1.0 x W1  {fmt(t1)}', UP, nb + 1.5)
hl(ax, t2, ent - a, nb + 1, UP); rlabel(ax, t2, f'W3 = 1.618 x W1  {fmt(t2)}', UP, nb + 1.5)
hl(ax, P[0][1], P[0][0] - a, P[2][0] - a + 6, MUTED, ls=':');
marker(ax, ent - a, c[ent], GOLD)
box(ax, 1, ax.get_ylim()[1] - 0.04 * yr, f'Risk {fmt(c[ent]-sl)} pts\nTo 1.618 target {fmt(t2-c[ent])} pts\nWave 3 high {fmt(P[3][1])}')
save(fig, OUT + 'chart_entry_w3.png')
rec('chart_entry_w3.png', sym=sym, tf=tf, pivots=[ds(sym, tf, p[0]) for p in P], prices=[round(p[1]) for p in P], entry=round(c[ent]), entry_bar=ds(sym, tf, ent),
    stop=round(sl), t1=round(t1), t2=round(t2), hit_t2=ds(sym, tf, hit2) if hit2 else None)
# stop management on the same trade: trail below confirmed small swing lows (pivot confirmed when the swing reverses)
sub = zigzag(df.iloc[P[2][0]:P[5][0] + 25], k=1.0); sub = [(p[0] + P[2][0], p[1], p[2]) for p in sub]
stop = sl; ladder = [(ent, stop, 'Initial')]; exit_i = None; be = False
lows = [p for p in sub if p[2] == 'L' and p[0] > ent]
for i in range(ent + 1, min(len(df), P[5][0] + 25)):
    if l[i] <= stop: exit_i = i; break
    for p in lows:   # a low counts once price has closed above the high that followed it (swing confirmed) -> use 3 bars after
        if p[0] + 3 == i and p[1] - 1 > stop:
            stop = p[1] - 1; ladder.append((i, stop, 'Trail'))
    if not be and h[i] >= c[ent] + (c[ent] - sl) and c[ent] > stop:
        stop = c[ent]; be = True; ladder.append((i, stop, 'Break-even'))
a2, b2 = P[2][0] - 4, max(exit_i or 0, P[5][0]) + 6
fig, ax, d, yr = wave_chart(sym, tf, a2, b2, [P[2], P[3], P[4], P[5]], ['2', '3', '4', '5'], 'BANKNIFTY · Daily · Same trade: moving the stop step by step', '', margin_frac=0.05)
nb = len(d); xs = [x - a2 for x, _, _ in ladder] + [(exit_i or b2 - 1) - a2]
ys = [y for _, y, _ in ladder]
ax.step(xs, ys + [ys[-1]], where='post', color=DN, lw=1.6, zorder=7)
marker(ax, ent - a2, c[ent], GOLD)
tag(ax, f'Entry {fmt(c[ent])}', (ent - a2, c[ent]), (ent - a2 - 4, c[ent] + 0.14 * yr), color=GOLD)
tag(ax, f'Initial stop {fmt(sl)}', (ent - a2, sl), (ent - a2 + 6, sl - 0.06 * yr), color=DN)
bei = [x for x, y, k in ladder if k == 'Break-even']
if bei: tag(ax, 'Stop to entry (risk removed)', (bei[0] - a2, c[ent]), (bei[0] - a2 + 4, c[ent] - 0.1 * yr), color=BLUE)
if exit_i:
    marker(ax, exit_i - a2, stop, UP); tag(ax, f'Trailed stop hit {fmt(stop)}', (exit_i - a2, stop), (exit_i - a2 + 5, stop - 0.2 * yr), color=UP)
save(fig, OUT + 'chart_stops_real.png')
rec('chart_stops_real.png', sym=sym, tf=tf, entry=round(c[ent]), ladder=[(ds(sym, tf, x), round(y), k) for x, y, k in ladder],
    exit_bar=ds(sym, tf, exit_i) if exit_i else None, exit=round(stop))

# ---------- R8 wave-5 entry (same count) ----------
seg = zigzag(df.iloc[P[3][0]:P[4][0] + 1], k=0.8); seg = [(p[0] + P[3][0], p[1], p[2]) for p in seg]
hs = [p for p in seg if p[2] == 'H' and P[3][0] < p[0] < P[4][0]]
trig = hs[-1][1] if hs else P[3][1]
ent5 = next(i for i in range(P[4][0] + 1, len(df)) if c[i] > trig)
W1 = P[1][1] - P[0][1]; T5a = P[4][1] + 0.618 * W1; T5b = P[4][1] + 1.0 * W1
a, b = P[0][0] - 6, P[5][0] + 20
assert h[P[5][0] + 1:b].max() < P[5][1]
fig, ax, d, yr = wave_chart(sym, tf, a, b, P, ['0', '1', '2', '3', '4', '5'], 'BANKNIFTY · Daily · Wave-5 setup: buy when wave 4 ends, stop under wave 4', '', margin_frac=0.3)
nb = len(d)
hl(ax, c[ent5], ent5 - a, nb + 1, GOLD); rlabel(ax, c[ent5], f'Entry {fmt(c[ent5])} (break of last wave-4 swing)', GOLD, nb + 1.5)
hl(ax, P[4][1], P[4][0] - a, nb + 1, DN); rlabel(ax, P[4][1], f'Stop {fmt(P[4][1])} (wave-4 low)', DN, nb + 1.5)
hl(ax, P[1][1], P[1][0] - a, nb + 1, MUTED, ls=':'); rlabel(ax, P[1][1], f'Wave-1 top {fmt(P[1][1])}: count dies below', MUTED, nb + 1.5)
hl(ax, T5a, ent5 - a, nb + 1, UP, ls=':'); rlabel(ax, T5a, f'W5 = 0.618 x W1  {fmt(T5a)}', UP, nb + 1.5)
_hit5b = h[ent5:b].max() >= T5b; _hit5a = next((i for i in range(ent5, b) if h[i] >= T5a), None)
hl(ax, T5b, ent5 - a, nb + 1, UP); rlabel(ax, T5b, f'W5 = 1.0 x W1  {fmt(T5b)}' + ('' if _hit5b else ' (not reached)'), UP, nb + 1.5)
if _hit5a: marker(ax, _hit5a - a, T5a, UP)
marker(ax, ent5 - a, c[ent5], GOLD)
save(fig, OUT + 'chart_entry_w5.png')
rec('chart_entry_w5.png', sym=sym, tf=tf, entry=round(c[ent5]), entry_bar=ds(sym, tf, ent5), trigger=round(trig), stop=round(P[4][1]),
    t618=round(T5a), t100=round(T5b), w5_high=round(P[5][1]), w5_bar=ds(sym, tf, P[5][0]), t618_hit=ds(sym, tf, _hit5a) if _hit5a else None, t100_hit=bool(_hit5b))

# ---------- R9 C-wave end entry (zigzag, NIFTY daily) ----------
sym, tf = 'NIFTY', 'D'; P = pv_from(sym, tf, 3.0, '2022-12-01', 4); df = load(sym, tf)
c = df.close.values; h = df.high.values; l = df.low.values
s = 1 if P[1][1] < P[0][1] else -1   # correction down -> long
entC = next(i for i in range(P[3][0] + 1, len(df)) if (c[i] - P[2][1]) * s > 0)
stopC = P[3][1]; tgtC = P[0][1]
assert all((l[i] > stopC if s > 0 else h[i] < stopC) for i in range(P[3][0] + 1, entC + 1)), 'C broken before entry'
res = None
for i in range(entC + 1, len(df)):
    if (l[i] <= stopC if s > 0 else h[i] >= stopC): res = ('stop', i); break
    if (h[i] >= tgtC if s > 0 else l[i] <= tgtC): res = ('target', i); break
a, b = P[0][0] - 10, (res[1] if res else P[3][0] + 40) + 8
fig, ax, d, yr = wave_chart(sym, tf, a, b, P, ['0', 'A', 'B', 'C'], 'NIFTY · Daily · End of a zigzag: buy the break of B, stop under C', '', margin_frac=0.25)
nb = len(d)
hl(ax, c[entC], entC - a, nb + 1, GOLD); rlabel(ax, c[entC], f'Entry {fmt(c[entC])} (close above B)', GOLD, nb + 1.5)
hl(ax, stopC, P[3][0] - a, nb + 1, DN); rlabel(ax, stopC, f'Stop {fmt(stopC)} (C low)', DN, nb + 1.5)
hl(ax, tgtC, entC - a, nb + 1, UP); rlabel(ax, tgtC, f'Target {fmt(tgtC)} (start of correction)', UP, nb + 1.5)
marker(ax, entC - a, c[entC], GOLD)
if res: marker(ax, res[1] - a, tgtC if res[0] == 'target' else stopC, UP if res[0] == 'target' else DN)
save(fig, OUT + 'chart_entry_c.png')
rec('chart_entry_c.png', sym=sym, tf=tf, pivots=[ds(sym, tf, p[0]) for p in P], prices=[round(p[1]) for p in P], entry=round(c[entC]),
    entry_bar=ds(sym, tf, entC), stop=round(stopC), target=round(tgtC), result=res[0] if res else None, result_bar=ds(sym, tf, res[1]) if res else None)

# ---------- R10 triangle entry (NIFTY 15 min) ----------
# VG p.13-14: entry when price breaks the extreme of D (here: a 15-min close beyond D), initial stop at the end of E,
# minimum target = post-triangle thrust (width at the start of A, measured from E). A, C, E (and B, D) are true extremes.
sym, tf = 'NIFTY', '15M'; P = pv_from(sym, tf, 2.5, '2026-08-04 09:15', 7); t = triangle7(P); df = load(sym, tf)
assert t, 'not a contracting triangle'
hh, ll = df.high.values, df.low.values
for x, y in zip(P[1:-1], P[2:]):
    hi, lo = (x, y) if x[2] == 'H' else (y, x)
    assert hh[x[0]:y[0] + 1].max() <= hi[1] + 1e-9 and ll[x[0]:y[0] + 1].min() >= lo[1] - 1e-9, 'pivot not a true extreme'
w, ac0, bd0 = tri_width(P); s = t['s']; tgt = P[6][1] + s * w
c = df.close.values
io = None
for i in range(P[6][0] + 1, len(df)):
    assert not ((hh[i] > P[6][1]) if s < 0 else (ll[i] < P[6][1])), 'E broken before entry'
    if (c[i] - P[5][1]) * s > 0: io = i; break
res = None
for i in range(io + 1, len(df)):
    if (hh[i] >= P[6][1] if s < 0 else ll[i] <= P[6][1]): res = ('stop', i); break
    if (ll[i] <= tgt if s < 0 else hh[i] >= tgt): res = ('target', i); break
a, b = P[0][0] - 4, min(len(df), res[1] + 10)
fig, ax, d, yr = wave_chart(sym, tf, a, b, P, ['', '0', 'A', 'B', 'C', 'D', 'E'], 'NIFTY · 15 Min · Triangle trade: sell the break of D, stop above E, thrust target', '', margin_frac=0.3, extra_y=[tgt])
nb = len(d)
for (p, q) in [(P[2], P[4]), (P[3], P[5])]:
    xs = [P[1][0], P[6][0] + 4]; ax.plot([x - a for x in xs], [line_at(p, q, x) for x in xs], color=MUTED, ls='--', lw=1.1)
ax.annotate('', (P[1][0] - a, bd0), (P[1][0] - a, ac0), arrowprops=dict(arrowstyle='<->', color=BLUE, lw=1.4))
hl(ax, c[io], io - a, nb + 1, GOLD); rlabel(ax, c[io], f'Entry {fmt(c[io])} (close below D {fmt(P[5][1])})', GOLD, nb + 1.5)
hl(ax, P[6][1], P[6][0] - a, nb + 1, DN); rlabel(ax, P[6][1], f'Stop {fmt(P[6][1])} (E high)', DN, nb + 1.5)
hl(ax, tgt, io - a, nb + 1, UP); rlabel(ax, tgt, f'Thrust target {fmt(tgt)} (width {fmt(w)})', UP, nb + 1.5)
marker(ax, io - a, c[io], GOLD)
marker(ax, res[1] - a, tgt if res[0] == 'target' else P[6][1], UP if res[0] == 'target' else DN)
tag(ax, ('Target reached ' if res[0] == 'target' else 'Stop hit ') + str(df.index[res[1]])[5:16], (res[1] - a, tgt if res[0] == 'target' else P[6][1]),
    (res[1] - a - 14, (tgt if res[0] == 'target' else P[6][1]) - 0.1 * yr), color=UP if res[0] == 'target' else DN)
box(ax, 1, ax.get_ylim()[0] + 0.04 * yr, f'Contracting: C {fmt(P[4][1])} ≤ A {fmt(P[2][1])}\nD {fmt(P[5][1])} ≥ B {fmt(P[3][1])} · E {fmt(P[6][1])} ≤ C', va='bottom')
save(fig, OUT + 'chart_entry_tri.png')
rec('chart_entry_tri.png', sym=sym, tf=tf, pivots=[ds(sym, tf, p[0]) for p in P], prices=[round(p[1], 1) for p in P], entry=round(c[io], 1), entry_bar=ds(sym, tf, io),
    stop=round(P[6][1], 1), target=round(tgt), width=round(w), result=res[0], result_bar=ds(sym, tf, res[1]), low_after=round(ll[io:b].min(), 1))

# ---------- R11 failed diagonal (NIFTY daily) ----------
sym, tf = 'NIFTY', 'D'; P = pv_from(sym, tf, 3.0, '2024-09-27', 6); df = load(sym, tf); out, io = diag_outcome(df, P)
c = df.close.values
a, b = P[0][0] - 8, io + 15
fig, ax, d, yr = wave_chart(sym, tf, a, b, P, ['0', '1', '2', '3', '4', '5'], "NIFTY · Daily · A 'diagonal' that failed: price made a new low", '', margin_frac=0.22)
nb = len(d)
for (p, q, col) in [(P[1], P[3], MUTED), (P[2], P[4], BLUE)]:
    xs = [p[0] - 2, P[5][0] + 6]; ax.plot([x - a for x in xs], [line_at(p, q, x) for x in xs], color=col, ls='--', lw=1.1)
hl(ax, P[5][1], P[5][0] - a, nb + 1, DN); rlabel(ax, P[5][1], f'Wave-5 low {fmt(P[5][1])} = stop', DN, nb + 1.5)
hl(ax, P[0][1], P[0][0] - a, nb + 1, GOLD, ls=':'); rlabel(ax, P[0][1], f'Origin {fmt(P[0][1])} (not reached)', GOLD, nb + 1.5)
# VG entry for an ending diagonal = break of the wave-4 extreme; stop = beyond the wave-5 extreme
ib4 = next(i for i in range(P[5][0] + 1, len(df)) if df.high.values[i] > P[4][1])
assert ib4 < io
hl(ax, P[4][1], P[4][0] - a, nb + 1, UP); rlabel(ax, P[4][1], f'Wave-4 high {fmt(P[4][1])}: entry on break', UP, nb + 1.5)
marker(ax, ib4 - a, P[4][1], GOLD); tag(ax, f'Wave 4 broken ({str(df.index[ib4])[:10]}): entry', (ib4 - a, P[4][1]), (ib4 - a - 12, P[4][1] + 0.1 * yr), color=GOLD)
marker(ax, io - a, P[5][1], DN); tag(ax, 'Then a new low: diagonal reading wrong, stop hit', (io - a, P[5][1]), (io - a - 12, P[5][1] - 0.12 * yr), color=DN)
save(fig, OUT + 'chart_diag_fail.png')
rec('chart_diag_fail.png', sym=sym, tf=tf, pivots=[ds(sym, tf, p[0]) for p in P], prices=[round(p[1]) for p in P], outcome=out, fail_bar=ds(sym, tf, io), w4_break_bar=ds(sym, tf, ib4))
json.dump(MF, open(OUT + 'manifest.json', 'w'), indent=1)
for m in MF: print({k: v for k, v in m.items() if k not in ('pivots',)})
