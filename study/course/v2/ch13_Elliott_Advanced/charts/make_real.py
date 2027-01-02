# Ch13 real-data charts (pattern examples + entry setups + stop management). Pivots come from the swing detector;
# every example was checked by eye. Each count is "one possible count".
import sys; sys.path.insert(0, '/home/claude/trade-data/research/course/v2/ch13_Elliott_Advanced/charts')
from detect13 import *
import json
OUT = '/home/claude/trade-data/research/course/v2/ch13_Elliott_Advanced/charts/'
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
sym, tf = 'NIFTY', 'D'; P = pv_from(sym, tf, 3.0, '2016-09-07', 6); df = load(sym, tf)
out, io = diag_outcome(df, P)
c = df.close.values; h = df.high.values; l = df.low.values
ent_c = next(i for i in range(P[5][0] + 1, len(df)) if c[i] > P[4][1])        # conservative: close above wave-4 high
ent_l = next(i for i in range(P[5][0] + 1, len(df)) if c[i] > line_at(P[2], P[4], i))  # close above 2-4 line
a, b = P[0][0] - 8, io + 10
fig, ax, d, yr = wave_chart(sym, tf, a, b, P, ['0', '1', '2', '3', '4', '5'], 'NIFTY · Daily · Ending diagonal: overlapping wedge, then reversal (one possible count)', '', margin_frac=0.18)
nb = len(d)
for (p, q, col) in [(P[1], P[3], MUTED), (P[2], P[4], BLUE)]:
    xs = [p[0] - 2, P[5][0] + 6]; ax.plot([x - a for x in xs], [line_at(p, q, x) for x in xs], color=col, ls='--', lw=1.1)
hl(ax, P[0][1], P[0][0] - a, nb + 2, GOLD, ls=':'); rlabel(ax, P[0][1], f'Origin / target {fmt(P[0][1])}', GOLD, nb + 2.5)
hl(ax, P[4][1], P[4][0] - a, nb + 2, UP); rlabel(ax, P[4][1], f'Wave-4 high {fmt(P[4][1])}: entry trigger', UP, nb + 2.5)
hl(ax, P[5][1], P[5][0] - a, nb + 2, DN); rlabel(ax, P[5][1], f'Stop: below wave-5 low {fmt(P[5][1])}', DN, nb + 2.5)
marker(ax, ent_l - a, c[ent_l], BLUE); marker(ax, ent_c - a, c[ent_c], GOLD)
tag(ax, f'A: close above 2-4 line {fmt(c[ent_l])}', (ent_l - a, c[ent_l]), (ent_l - a + 6, c[ent_l] - 0.12 * yr), color=BLUE)
tag(ax, f'B: close above wave 4 {fmt(c[ent_c])}', (ent_c - a, c[ent_c]), (ent_c - a + 4, c[ent_c] + 0.16 * yr), color=GOLD)
save(fig, OUT + 'chart_ending_diag.png')
rec('chart_ending_diag.png', sym=sym, tf=tf, pivots=[ds(sym, tf, p[0]) for p in P], prices=[round(p[1]) for p in P], outcome=out,
    target_hit=ds(sym, tf, io), entry_line=round(c[ent_l]), entry_w4=round(c[ent_c]), entry_line_bar=ds(sym, tf, ent_l), entry_w4_bar=ds(sym, tf, ent_c))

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
sym, tf = 'NIFTY', 'D'; P = pv_from(sym, tf, 2.0, '2015-10-26', 8); df = load(sym, tf)
r = dzz(P); a, b = P[0][0] - 10, P[7][0] + 25
fig, ax, d, yr = wave_chart(sym, tf, a, b, P, ['0', 'a', 'b', 'W', 'X', 'a', 'b', 'Y'], 'NIFTY · Daily · Double zigzag W-X-Y (one possible count)', '', margin_frac=0.05)
W = P[0][1] - P[3][1]; Y = P[4][1] - P[7][1]
box(ax, len(d) * 0.98, ax.get_ylim()[1] - 0.04 * yr, f'W = {fmt(W)} pts\nX = {r["x"]*100:.0f}% of W\nY = {fmt(Y)} pts = {Y/W:.2f} x W', ha='right')
save(fig, OUT + 'chart_dzz.png')
rec('chart_dzz.png', sym=sym, tf=tf, pivots=[ds(sym, tf, p[0]) for p in P], prices=[round(p[1]) for p in P], x=round(r['x'], 3), y=round(Y / W, 3))

# ---------- R4/R5 flats (NIFTY weekly) ----------
for fn, d0, kind in [('chart_flat_regular.png', '2022-01-21', 'Regular'), ('chart_flat_expanded.png', '2019-04-19', 'Expanded')]:
    sym, tf = 'NIFTY', 'W'; P = pv_from(sym, tf, 2.0, d0, 4); r = flat_abc(P); df = load(sym, tf)
    a, b = P[0][0] - 14, P[3][0] + 14
    fig, ax, d, yr = wave_chart(sym, tf, a, b, P, ['0', 'A', 'B', 'C'], f'NIFTY · Weekly · {kind} flat 3-3-5 (one possible count)', '', margin_frac=0.25)
    nb = len(d)
    hl(ax, P[0][1], P[0][0] - a, nb + 1, GOLD, ls=':'); rlabel(ax, P[0][1], f'Start 0: {fmt(P[0][1])}', GOLD, nb + 1.5)
    hl(ax, P[1][1], P[1][0] - a, nb + 1, BLUE, ls=':'); rlabel(ax, P[1][1], f'End of A: {fmt(P[1][1])}', BLUE, nb + 1.5)
    box(ax, 1, ax.get_ylim()[1] - 0.04 * yr, f'B = {r["rb"]*100:.0f}% of A\nC = {r["rc"]:.2f} x A')
    save(fig, OUT + fn)
    rec(fn, sym=sym, tf=tf, pivots=[ds(sym, tf, p[0]) for p in P], prices=[round(p[1]) for p in P], rb=round(r['rb'], 3), rc=round(r['rc'], 3), kind=kind)

# ---------- R6 triangle + thrust (BANKNIFTY 1 hour) ----------
sym, tf = 'BANKNIFTY', '1H'; P = pv_from(sym, tf, 2.5, '2026-09-03 09:15', 7); t = triangle7(P); df = load(sym, tf)
w, ac0, bd0 = tri_width(P); s = t['s']; tgt = P[6][1] + s * w
out, io = tri_outcome(df, P, s)
a, b = P[0][0] - 4, min(len(df), io + 30)
fig, ax, d, yr = wave_chart(sym, tf, a, b, P, ['', '0', 'A', 'B', 'C', 'D', 'E'], 'BANKNIFTY · 1 Hour · Contracting triangle in a falling trend, then the thrust', '', margin_frac=0.25, extra_y=[tgt])
nb = len(d)
for (p, q) in [(P[2], P[4]), (P[3], P[5])]:
    xs = [P[1][0], P[6][0] + 6]; ax.plot([x - a for x in xs], [line_at(p, q, x) for x in xs], color=MUTED, ls='--', lw=1.1)
ax.annotate('', (P[1][0] - a, bd0), (P[1][0] - a, ac0), arrowprops=dict(arrowstyle='<->', color=BLUE, lw=1.4))
hl(ax, tgt, P[6][0] - a, nb + 1, GOLD, ls=':'); rlabel(ax, tgt, f'Thrust target {fmt(tgt)}', GOLD, nb + 1.5)
hl(ax, P[5][1], P[5][0] - a, nb + 1, UP); rlabel(ax, P[5][1], f'Wave D {fmt(P[5][1])}: entry below', UP, nb + 1.5)
hl(ax, P[6][1], P[6][0] - a, nb + 1, DN); rlabel(ax, P[6][1], f'Wave E {fmt(P[6][1])}: stop above', DN, nb + 1.5)
tag(ax, f'Width {fmt(w)} pts', (P[1][0] - a, (ac0 + bd0) / 2), (P[1][0] - a - 2, (ac0 + bd0) / 2 + 0.22 * yr), color=BLUE)
marker(ax, io - a, df.close.values[io], GOLD)
save(fig, OUT + 'chart_triangle.png')
lowafter = df.low.values[io:b].min()
rec('chart_triangle.png', sym=sym, tf=tf, pivots=[ds(sym, tf, p[0]) for p in P], prices=[round(p[1]) for p in P], width=round(w), target=round(tgt),
    outcome=out, entry_bar=ds(sym, tf, io), entry=round(df.close.values[io]), low_after=round(lowafter))

# v2: the wave-3 (R7) and wave-5 (R8) entry charts left this chapter (our entries -> entry chapter 26).
# ---------- R9 C-wave end entry (zigzag, NIFTY daily): the book's two triggers, book target = next projected zone ----------
sym, tf = 'NIFTY', 'D'; df = load(sym, tf); pvall = zigzag(df, k=3.0)
j0 = [q for q, p in enumerate(pvall) if str(df.index[p[0]])[:10] == '2022-12-01'][0]; P = pvall[j0:j0 + 4]; PRE = pvall[j0 - 1]
c = df.close.values; h = df.high.values; l = df.low.values
s = 1 if P[1][1] < P[0][1] else -1   # correction down -> long
# primary trigger (VG 4): break of wave [iv] of C, if that level lies beyond A's end; lower-degree swings inside C (v2 D0 swings)
sub = [p for p in zigzag(df, degree=0) if P[2][0] < p[0] < P[3][0] and p[2] == ('H' if s > 0 else 'L')]
iv = sub[-1] if sub else None
iv_ok = iv is not None and ((iv[1] < P[1][1]) if s > 0 else (iv[1] > P[1][1]))
trig = iv[1] if iv_ok else P[2][1]; trig_kind = 'wave [iv] of C' if iv_ok else 'B'
entC = next(i for i in range(P[3][0] + 1, len(df)) if (c[i] - trig) * s > 0)
entB = next(i for i in range(P[3][0] + 1, len(df)) if (c[i] - P[2][1]) * s > 0)
stopC = P[3][1]
prior = abs(P[0][1] - PRE[1]); tgtC = P[3][1] + s * prior          # Sanden p.31 / p.42: next wave = 100% of the prior leg from the end of the correction
assert all((l[i] > stopC if s > 0 else h[i] < stopC) for i in range(P[3][0] + 1, entC + 1)), 'C broken before entry'
res = None
for i in range(entC + 1, len(df)):
    if (l[i] <= stopC if s > 0 else h[i] >= stopC): res = ('stop', i); break
    if (h[i] >= tgtC if s > 0 else l[i] <= tgtC): res = ('target', i); break
a, b = P[0][0] - 10, (res[1] if res else P[3][0] + 40) + 8
fig, ax, d, yr = wave_chart(sym, tf, a, b, P, ['0', 'A', 'B', 'C'], "NIFTY · Daily · End of a zigzag: the book's entry triggers, stop under C", '',
                            margin_frac=0.3, extra_y=[tgtC])
nb = len(d)
if iv is not None: wave_label(ax, iv[0] - a, iv[1], 'iv', True, yr, color=BLUE, fs=9.5, off=0.035)
hl(ax, c[entC], entC - a, nb + 1, GOLD); rlabel(ax, c[entC], f"Entry {fmt(c[entC])} (close beyond {trig_kind})", GOLD, nb + 1.5)
if entB != entC:
    hl(ax, c[entB], entB - a, nb + 1, BLUE, ls=':'); rlabel(ax, c[entB], f'Conservative: close above B {fmt(c[entB])}', BLUE, nb + 1.5)
hl(ax, stopC, P[3][0] - a, nb + 1, DN); rlabel(ax, stopC, f'Stop {fmt(stopC)} (C low)', DN, nb + 1.5)
hl(ax, tgtC, entC - a, nb + 1, UP); rlabel(ax, tgtC, f'Next zone {fmt(tgtC)} (1.0 x prior leg)', UP, nb + 1.5)
marker(ax, entC - a, c[entC], GOLD)
if res: marker(ax, res[1] - a, tgtC if res[0] == 'target' else stopC, UP if res[0] == 'target' else DN)
save(fig, OUT + 'chart_entry_c.png')
rec('chart_entry_c.png', sym=sym, tf=tf, pivots=[ds(sym, tf, p[0]) for p in P], prices=[round(p[1]) for p in P], entry=round(c[entC]),
    entry_bar=ds(sym, tf, entC), trigger=round(trig), trigger_kind=trig_kind, iv=round(iv[1]) if iv else None, iv_beyond_A=bool(iv_ok),
    entry_B=round(c[entB]), entry_B_bar=ds(sym, tf, entB), stop=round(stopC), prior_leg=round(prior), target=round(tgtC),
    result=res[0] if res else None, result_bar=ds(sym, tf, res[1]) if res else None)

# ---------- R12 stop management on the SAME book-entry trade (VG 4 / Sanden p.22 stop phases) ----------
# trail below confirmed lower-degree swing lows: a swing counts only at the bar where it became known (no look-ahead)
kn = zigzag_known(df, 0)
stop = stopC; ladder = [(entC, stop, 'Initial')]; exit_i = None; be = False; risk = abs(c[entC] - stopC)
end_i = min(len(df), (res[1] if res else entC + 60) + 25)
for i in range(entC + 1, end_i):
    if (l[i] <= stop if s > 0 else h[i] >= stop): exit_i = i; break
    for p in kn:
        if p[3] == i and p[0] > entC and p[2] == ('L' if s > 0 else 'H') and ((p[1] > stop) if s > 0 else (p[1] < stop)):
            stop = p[1]; ladder.append((i, stop, 'Trail'))
    if not be and ((h[i] >= c[entC] + risk) if s > 0 else (l[i] <= c[entC] - risk)) and ((c[entC] > stop) if s > 0 else (c[entC] < stop)):
        stop = c[entC]; be = True; ladder.append((i, stop, 'Break-even'))
a2, b2 = P[2][0] - 4, max(exit_i or 0, P[3][0] + 10) + 6
fig, ax, d, yr = wave_chart(sym, tf, a2, b2, [P[2], P[3]], ['B', 'C'], 'NIFTY · Daily · Same zigzag trade: moving the stop step by step', '', margin_frac=0.05)
nb = len(d); xs = [x - a2 for x, _, _ in ladder] + [(exit_i or b2 - 1) - a2]
ys = [y for _, y, _ in ladder]
ax.step(xs, ys + [ys[-1]], where='post', color=DN, lw=1.6, zorder=7)
marker(ax, entC - a2, c[entC], GOLD)
tag(ax, f'Entry {fmt(c[entC])}', (entC - a2, c[entC]), (entC - a2 - 4, c[entC] + 0.14 * yr), color=GOLD)
tag(ax, f'Initial stop {fmt(stopC)} (C low)', (entC - a2, stopC), (entC - a2 + 6, stopC - 0.06 * yr), color=DN)
bei = [x for x, y, k in ladder if k == 'Break-even']
if bei: tag(ax, 'Stop to entry (risk removed)', (bei[0] - a2, c[entC]), (bei[0] - a2 + 4, c[entC] - 0.1 * yr), color=BLUE)
if exit_i:
    marker(ax, exit_i - a2, stop, UP if (stop - c[entC]) * s >= 0 else DN)
    tag(ax, f'Trailed stop hit {fmt(stop)}', (exit_i - a2, stop), (exit_i - a2 - 8, stop - 0.2 * yr), color=UP)
save(fig, OUT + 'chart_stops_real.png')
rec('chart_stops_real.png', sym=sym, tf=tf, entry=round(c[entC]), ladder=[(ds(sym, tf, x), round(y), k) for x, y, k in ladder],
    exit_bar=ds(sym, tf, exit_i) if exit_i else None, exit=round(stop), n_trail=sum(1 for _, _, k in ladder if k == 'Trail'))

# ---------- R10 triangle entry (BANKNIFTY 15 min) ----------
sym, tf = 'BANKNIFTY', '15M'; P = pv_from(sym, tf, 1.5, '2026-07-17 15:15', 7); t = triangle7(P); df = load(sym, tf)
w, ac0, bd0 = tri_width(P); s = t['s']; tgt = P[6][1] + s * w; out, io = tri_outcome(df, P, s)
c = df.close.values
a, b = P[0][0] - 4, min(len(df), io + 30)
fig, ax, d, yr = wave_chart(sym, tf, a, b, P, ['', '0', 'A', 'B', 'C', 'D', 'E'], 'BANKNIFTY · 15 Min · Triangle trade: sell the break of D, stop above E', '', margin_frac=0.28, extra_y=[tgt])
nb = len(d)
for (p, q) in [(P[2], P[4]), (P[3], P[5])]:
    xs = [P[1][0], P[6][0] + 4]; ax.plot([x - a for x in xs], [line_at(p, q, x) for x in xs], color=MUTED, ls='--', lw=1.1)
hl(ax, c[io], io - a, nb + 1, GOLD); rlabel(ax, c[io], f'Entry {fmt(c[io])} (close below D)', GOLD, nb + 1.5)
hl(ax, P[6][1], P[6][0] - a, nb + 1, DN); rlabel(ax, P[6][1], f'Stop {fmt(P[6][1])} (E high)', DN, nb + 1.5)
hl(ax, tgt, io - a, nb + 1, UP); rlabel(ax, tgt, f'Thrust target {fmt(tgt)} (width {fmt(w)})', UP, nb + 1.5)
marker(ax, io - a, c[io], GOLD)
save(fig, OUT + 'chart_entry_tri.png')
rec('chart_entry_tri.png', sym=sym, tf=tf, pivots=[ds(sym, tf, p[0]) for p in P], prices=[round(p[1]) for p in P], entry=round(c[io]), stop=round(P[6][1]),
    target=round(tgt), width=round(w), outcome=out, low_after=round(df.low.values[io:b].min()))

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
marker(ax, io - a, P[5][1], DN); tag(ax, 'New low: diagonal idea wrong, exit', (io - a, P[5][1]), (io - a - 10, P[5][1] - 0.12 * yr), color=DN)
save(fig, OUT + 'chart_diag_fail.png')
rec('chart_diag_fail.png', sym=sym, tf=tf, pivots=[ds(sym, tf, p[0]) for p in P], prices=[round(p[1]) for p in P], outcome=out, fail_bar=ds(sym, tf, io))
json.dump(MF, open(OUT + 'manifest.json', 'w'), indent=1)
for m in MF: print({k: v for k, v in m.items() if k not in ('pivots',)})
