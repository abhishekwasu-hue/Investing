# Ch12 real-data charts. Every count is "one possible count" found by the swing detector + rule checks (ewlib / ewdetect),
# then checked by eye. Pivots are recomputed from data here (no hand-typed prices).
from ewlib import *
import json
OUT = '/home/claude/trade-data/research/course/ch12_Elliott_Basics/charts/'
MF = []

def pv_from(sym, tf, k, d0, n):
    df = load(sym, tf); pv = zigzag(df, k=k)
    j = [q for q, p in enumerate(pv) if str(df.index[p[0]])[:10] == d0][0]
    return pv[j:j + n]

def dstr(sym, tf, i):
    return str(load(sym, tf).index[i])[:16 if tf in ('1H', '15M') else 10]


def later_note(ax, sym, tf, P5, b, a, yr, nb):
    """Audit F10: after the window, price went beyond the labelled 5; say so on the chart (dates of the first new high
    beyond it and of the highest high before the next chart-relevant decline, from the data)."""
    df_ = load(sym, tf); h_ = df_.high.values
    i1 = next(i for i in range(b, len(df_)) if h_[i] > P5[1])
    j = int(np.argmax(h_[i1:i1 + 40])) + i1
    note(ax, nb * 0.98, ax.get_ylim()[0] + 0.04 * yr, f"After this window price went beyond 5:\n{fmt(h_[i1])} ({str(df_.index[i1])[:10]}), {fmt(h_[j])} ({str(df_.index[j])[:10]})\nso this 5 was not the final top (re-count)", color=GOLD, fs=9.5, ha='right', va='bottom')
    return str(df_.index[i1])[:10], round(h_[i1], 1), str(df_.index[j])[:10], round(h_[j], 1)

def box(ax, x, y, s, col=GOLD, fs=10, ha='left', va='top'):
    ax.text(x, y, s, color=TXT, fontsize=fs, fontweight='bold', ha=ha, va=va, zorder=12, linespacing=1.45,
            bbox=dict(boxstyle='round,pad=0.45', fc=BG, ec=col, lw=1.0))

# R1: full cycle, BANKNIFTY weekly
P = pv_from('BANKNIFTY', 'W', 2.5, '2020-03-27', 9)
a, b = P[0][0] - 12, P[-1][0] + 8
fig, ax, d, yr = wave_chart('BANKNIFTY', 'W', a, b, P, ['0', '1', '2', '3', '4', '5', 'A', 'B', 'C'],
                            'BANKNIFTY · Weekly · One possible count: 5 waves up, then A-B-C down', OUT + 'x.png', margin_frac=0.08)
box(ax, 1, ax.get_ylim()[1] - 0.04 * yr, 'Motive: 0 -> 5 (with the trend)\nCorrective: 5 -> C (against it)\nC ended above wave 4 low', fs=10)
save(fig, OUT + 'chart_cycle_real.png')
MF.append(dict(file='chart_cycle_real.png', sym='BANKNIFTY', tf='W', pivots=[dstr('BANKNIFTY', 'W', p[0]) for p in P],
               prices=[round(p[1]) for p in P], caption_en='Impulse 0-5 and A-B-C correction; one possible count'))

# R2: degrees, NIFTY daily with wave 3 subdivided
P = pv_from('NIFTY', 'D', 4.0, '2020-03-24', 6)
df = load('NIFTY', 'D'); sub, ksub = find_sub(df, P[2][0], P[3][0], True)
# Audit #7: price went above the old '5' (Jan 2021) right after it, so wave 5 had not ended there. Wave 5 is placed at the
# true high of the advance (Oct 2021); the window ends at the next swing low, and no bar in the window trades above it.
I = [str(t)[:10] for t in df.index]; h_ = df.high.values
i5 = P[4][0] + int(np.argmax(h_[P[4][0]:I.index('2021-12-31')]))
P[5] = (i5, h_[i5], 'H')
b = I.index('2021-12-20') + 4
assert h_[P[4][0]:b].max() <= P[5][1] and df.low.values[P[4][0]:i5 + 1].min() >= P[4][1]
r5 = impulse_check(P); assert r5['valid'] and r5['new5'], r5
a = P[0][0] - 10
fig, ax, d, yr = wave_chart('NIFTY', 'D', a, b, P, ['0', '1', '2', '3', '4', '5'],
                            'NIFTY · Daily 2020-21 · Degrees: wave 3 is itself five smaller waves (one possible count)', '', sub=sub,
                            sub_labels=['', 'i', 'ii', 'iii', 'iv', ''], margin_frac=0.06)
box(ax, 2, ax.get_ylim()[1] - 0.04 * yr, f"Gold 0-5 = larger degree\nBlue i-v = smaller degree inside wave 3\n(sub-wave v ends at wave 3)\nW1 {fmt(r5['w1'])} · W3 {fmt(r5['w3'])} · W5 {fmt(r5['w5'])} (extended)", fs=10)
save(fig, OUT + 'chart_degrees.png')
MF.append(dict(file='chart_degrees.png', sym='NIFTY', tf='D', pivots=[dstr('NIFTY', 'D', p[0]) for p in P], prices=[round(p[1]) for p in P],
               sub=[dstr('NIFTY', 'D', p[0]) for p in sub], caption_en='Impulse with wave 3 subdivided i-v'))

# R3: three rules checked on a real count, BANKNIFTY daily
P = pv_from('BANKNIFTY', 'D', 2.5, '2025-09-03', 6); r = impulse_check(P)
a, b = P[0][0] - 8, P[5][0] + 10
fig, ax, d, yr = wave_chart('BANKNIFTY', 'D', a, b, P, ['0', '1', '2', '3', '4', '5'],
                            'BANKNIFTY · Daily · Checking the three rules on one possible count', '', margin_frac=0.3)
nb = len(d)
ax.plot([P[0][0] - a, P[2][0] - a + 6], [P[0][1]] * 2, color=GOLD, ls='--', lw=1.2)
ax.plot([P[1][0] - a, P[4][0] - a + 6], [P[1][1]] * 2, color=BLUE, ls='--', lw=1.2)
xl = nb + 0.6
box(ax, xl, P[0][1] + 0.12 * yr, f'Rule 1 OK\nWave 2 low {fmt(P[2][1])}\nabove start {fmt(P[0][1])}', col=GOLD, fs=9.5, va='center')
box(ax, xl, P[1][1] + 0.16 * yr, f'Rule 3 OK\nWave 4 low {fmt(P[4][1])}\nabove wave-1 top {fmt(P[1][1])}', col=BLUE, fs=9.5, va='center')
box(ax, xl, P[5][1] - 0.02 * yr, f"Rule 2 OK\nW1 {fmt(r['w1'])} · W3 {fmt(r['w3'])}\nW5 {fmt(r['w5'])}\nW3 is not the shortest", col=UP, fs=9.5, va='top')
_ln = later_note(ax, 'BANKNIFTY', 'D', P[5], b, a, yr, nb)
save(fig, OUT + 'chart_rules_real.png')
MF.append(dict(file='chart_rules_real.png', sym='BANKNIFTY', tf='D', pivots=[dstr('BANKNIFTY', 'D', p[0]) for p in P], prices=[round(p[1]) for p in P],
               w=[round(r[k]) for k in ('w1', 'w2', 'w3', 'w4', 'w5')]))

# R4: invalid count, NIFTY daily: 0-1-2-3 up then price falls into wave 1 territory
P = pv_from('NIFTY', 'D', 2.5, '2024-08-05', 5); df = load('NIFTY', 'D')
brk = next(i for i in range(P[3][0] + 1, len(df)) if df.low.values[i] < P[1][1])
a, b = P[0][0] - 10, P[4][0] + 6
fig, ax, d, yr = wave_chart('NIFTY', 'D', a, b, P[:4], ['0', '1', '2', '3'],
                            'NIFTY · Daily · A count that failed: price fell into wave-1 territory', '', margin_frac=0.12)
nb = len(d)
ax.plot([P[3][0] - a, P[4][0] - a], [P[3][1], P[4][1]], color=DN, lw=1.4, ls=(0, (4, 3)), zorder=6)
ax.plot([P[1][0] - a, nb - 1], [P[1][1]] * 2, color=DN, ls='--', lw=1.3)
ax.add_patch(matplotlib.patches.Ellipse((brk - a, df.low.values[brk]), nb * 0.035, yr * 0.06, fill=False, ec=GOLD, lw=2, zorder=12))
tag(ax, f'Wave-1 top {fmt(P[1][1])}: wave 4 may not trade below', (P[1][0] - a + 10, P[1][1]), (P[1][0] - a + 6, P[1][1] + 0.2 * yr), color=DN)
tag(ax, 'Break: the 1-2-3 up count is wrong -> re-count', (brk - a, df.low.values[brk]), (brk - a + 2, df.low.values[brk] - 0.12 * yr), color=GOLD)
save(fig, OUT + 'chart_invalid.png')
MF.append(dict(file='chart_invalid.png', sym='NIFTY', tf='D', pivots=[dstr('NIFTY', 'D', p[0]) for p in P], prices=[round(p[1]) for p in P], break_bar=dstr('NIFTY', 'D', brk)))

# R5: extended wave 3, NIFTY 1 hour (down impulse)
P = pv_from('NIFTY', '1H', 4.0, '2026-09-15', 6); r = impulse_check(P); df = load('NIFTY', '1H')
sub = find_sub(df, P[2][0], P[3][0], False)
a, b = P[0][0] - 8, min(len(df), P[5][0] + 14)
fig, ax, d, yr = wave_chart('NIFTY', '1H', a, b, P, ['0', '1', '2', '3', '4', '5'],
                            'NIFTY · 1 Hour · Extended wave 3 in a falling impulse (one possible count)', '', sub=sub[0] if sub else None,
                            sub_labels=['', 'i', 'ii', 'iii', 'iv', ''], margin_frac=0.12)
box(ax, 1, ax.get_ylim()[0] + 0.05 * yr, f"W1 {fmt(r['w1'])} pts · W3 {fmt(r['w3'])} pts\nW3 = {r['x3']:.2f} x W1 (extended)\nW5 {fmt(r['w5'])} pts", fs=10, va='bottom')
save(fig, OUT + 'chart_ext_real.png')
MF.append(dict(file='chart_ext_real.png', sym='NIFTY', tf='1H', pivots=[dstr('NIFTY', '1H', p[0]) for p in P], prices=[round(p[1]) for p in P], x3=round(r['x3'], 2)))

# R6: alternation, BANKNIFTY daily k3
# Audit #18/#30: same count as chart_rules_real (k 2.5), so the book shows one count of this rally; wave 4 is the true low of its range.
P = pv_from('BANKNIFTY', 'D', 2.5, '2025-09-03', 6); r = impulse_check(P); assert r['valid']
a, b = P[0][0] - 8, P[5][0] + 8
_d = load('BANKNIFTY', 'D'); assert _d.low.values[P[3][0]:P[5][0] + 1].min() >= P[4][1] and _d.high.values[P[5][0]:b].max() <= P[5][1]
fig, ax, d, yr = wave_chart('BANKNIFTY', 'D', a, b, P, ['0', '1', '2', '3', '4', '5'],
                            'BANKNIFTY · Daily · Alternation: wave 2 sharp, wave 4 sideways', '', margin_frac=0.05)
df = load('BANKNIFTY', 'D')
for (i0, i1, col, t, up) in [(P[1][0], P[2][0], DN, f"Wave 2: sharp\n{P[2][0]-P[1][0]} bars, {r['r2']*100:.0f}% of wave 1", True),
                             (P[3][0], P[4][0], BLUE, f"Wave 4: sideways\n{P[4][0]-P[3][0]} bars, {r['r4']*100:.0f}% of wave 3", False)]:
    lo = df.low.values[i0:i1 + 1].min(); hi = df.high.values[i0:i1 + 1].max()
    ax.add_patch(Rectangle((i0 - a - 0.5, lo), i1 - i0 + 1, hi - lo, color=col, alpha=0.13, zorder=1))
    ax.add_patch(Rectangle((i0 - a - 0.5, lo), i1 - i0 + 1, hi - lo, fill=False, ec=col, lw=1.0, zorder=1))
    bx = (i1 - a - 7) if up else (i1 - a + 9)          # beside the wave label, not on it
    box(ax, bx, lo - 0.04 * yr, t, col=col, fs=9.5, ha='center', va='top')
_ln2 = later_note(ax, 'BANKNIFTY', 'D', P[5], b, a, yr, len(d))
save(fig, OUT + 'chart_alternation.png')
MF.append(dict(file='chart_alternation.png', sym='BANKNIFTY', tf='D', pivots=[dstr('BANKNIFTY', 'D', p[0]) for p in P], prices=[round(p[1]) for p in P],
               bars2=P[2][0] - P[1][0], bars4=P[4][0] - P[3][0], r2=round(r['r2'], 2), r4=round(r['r4'], 2)))

# R7: channel, BANKNIFTY daily
P = pv_from('BANKNIFTY', 'D', 2.5, '2019-01-29', 6)
a, b = P[0][0] - 8, P[5][0] + 12
fig, ax, d, yr = wave_chart('BANKNIFTY', 'D', a, b, P, ['0', '1', '2', '3', '4', '5'],
                            'BANKNIFTY · Daily · Channel: base line 2-4, parallel through 3; wave 5 ends near it', '', margin_frac=0.06)
sl = (P[4][1] - P[2][1]) / (P[4][0] - P[2][0]); x0, x1 = P[2][0] - 4, P[5][0] + 8
ax.plot([x0 - a, x1 - a], [P[2][1] + sl * (x0 - P[2][0]), P[2][1] + sl * (x1 - P[2][0])], color=BLUE, lw=1.4, zorder=2)
ax.plot([x0 - a, x1 - a], [P[3][1] + sl * (x0 - P[3][0]), P[3][1] + sl * (x1 - P[3][0])], color=BLUE, lw=1.4, ls='--', zorder=2)
up5 = P[3][1] + sl * (P[5][0] - P[3][0])
tag(ax, 'Base line through 2 and 4', (P[4][0] - a + 4, P[4][1] + sl * 4), (P[4][0] - a + 2, P[4][1] - 0.13 * yr), color=BLUE)
tag(ax, f'Parallel through 3: at wave 5 = {fmt(up5)}\nwave 5 high {fmt(P[5][1])}', (P[5][0] - a, up5), (P[5][0] - a - 30, up5 - 0.02 * yr), color=GOLD)
save(fig, OUT + 'chart_channel.png')
MF.append(dict(file='chart_channel.png', sym='BANKNIFTY', tf='D', pivots=[dstr('BANKNIFTY', 'D', p[0]) for p in P], prices=[round(p[1]) for p in P], upper_at5=round(up5)))

# R8: impulse then zigzag, NIFTY daily
P = pv_from('NIFTY', 'D', 2.5, '2023-03-20', 9)
A = P[5][1] - P[6][1]; B = P[7][1] - P[6][1]; C = P[7][1] - P[8][1]
a, b = P[0][0] - 6, P[8][0] + 10
fig, ax, d, yr = wave_chart('NIFTY', 'D', a, b, P, ['0', '1', '2', '3', '4', '5', 'A', 'B', 'C'],
                            'NIFTY · Daily · Five up, then a zigzag A-B-C (one possible count)', '', margin_frac=0.05)
box(ax, 2, ax.get_ylim()[1] - 0.04 * yr, f'A = {fmt(A)} pts\nB retraced {B/A*100:.0f}% of A\nC = {fmt(C)} pts = {C/A:.2f} x A', fs=10)
save(fig, OUT + 'chart_abc_real.png')
MF.append(dict(file='chart_abc_real.png', sym='NIFTY', tf='D', pivots=[dstr('NIFTY', 'D', p[0]) for p in P], prices=[round(p[1]) for p in P],
               rb=round(B / A, 2), rc=round(C / A, 2)))

# R9: Fibonacci on a real count, BANKNIFTY daily 2025
P = pv_from('BANKNIFTY', 'D', 2.5, '2025-03-11', 6)
# same count as ch13 chart_entry_w5 (audit R1 N11): wave 5 ends at the true high of the advance, 2 Jul 2025
_d9 = load('BANKNIFTY', 'D'); _I9 = [str(t)[:10] for t in _d9.index]
P[5] = [q for q in zigzag(_d9, k=2.5) if _I9[q[0]] == '2025-07-02'][0]
assert _d9.low.values[P[4][0]:P[5][0] + 1].min() >= P[4][1] and _d9.high.values[P[4][0]:P[5][0] + 1].max() == P[5][1]
r = impulse_check(P); assert r['valid'] and r['new5']
p0, p1, p2, p3, p4, p5 = [p[1] for p in P]
fibs = [(fib_ret(p0, p1, 0.5), 'W2 50% ' + fmt(fib_ret(p0, p1, 0.5)), DN, P[1][0]),
        (fib_ret(p0, p1, 0.618), 'W2 61.8% ' + fmt(fib_ret(p0, p1, 0.618)), DN, P[1][0]),
        (fib_ret(p0, p1, 0.786), 'W2 78.6% ' + fmt(fib_ret(p0, p1, 0.786)), DN, P[1][0]),
        (fib_proj(p0, p1, p2, 1.0), 'W3 = 1.0 x W1 ' + fmt(fib_proj(p0, p1, p2, 1.0)), UP, P[2][0]),
        (fib_proj(p0, p1, p2, 1.618), 'W3 = 1.618 x W1 ' + fmt(fib_proj(p0, p1, p2, 1.618)), UP, P[2][0]),
        (fib_ret(p2, p3, 0.382), 'W4 38.2% ' + fmt(fib_ret(p2, p3, 0.382)), BLUE, P[3][0])]
a, b = P[0][0] - 6, P[5][0] + 20
assert _d9.high.values[P[5][0] + 1:b].max() < P[5][1]
fig, ax, d, yr = wave_chart('BANKNIFTY', 'D', a, b, P, ['0', '1', '2', '3', '4', '5'],
                            'BANKNIFTY · Daily · Fibonacci measures on one possible count', '', fibs=fibs, margin_frac=0.3, pad=0.08)
box(ax, 1, ax.get_ylim()[1] - 0.04 * yr, f"Wave 2 = {r['r2']*100:.0f}% of W1\nWave 3 = {r['x3']:.2f} x W1\nWave 4 = {r['r4']*100:.0f}% of W3", fs=10)
save(fig, OUT + 'chart_fib_real.png')
MF.append(dict(file='chart_fib_real.png', sym='BANKNIFTY', tf='D', pivots=[dstr('BANKNIFTY', 'D', p[0]) for p in P], prices=[round(p[1]) for p in P],
               r2=round(r['r2'], 3), x3=round(r['x3'], 3), r4=round(r['r4'], 3)))

# R11: personality, NIFTY weekly 2016-2018
P = pv_from('NIFTY', 'W', 3.0, '2016-03-04', 7)
a, b = P[0][0] - 6, P[6][0] + 4
fig, ax, d, yr = wave_chart('NIFTY', 'W', a, b, P, ['0', '1', '2', '3', '4', '5', 'A'],
                            'NIFTY · Weekly · Wave personality on one possible count', '', margin_frac=0.04)
# Audit S3: the tags state what this chart's data show (depth and duration computed here)
_ri = impulse_check(P[:6]); assert _ri['valid'] and _ri['new5'] and P[4][1] > P[1][1]
_b2, _b4 = P[2][0] - P[1][0], P[4][0] - P[3][0]
tx = [(1, 'Wave 1: start, few believe', 0.16, -18), (2, f"Wave 2: deep ({_ri['r2']*100:.0f}% of W1, {_b2} weeks)", -0.16, 6),
      (3, 'Wave 3: longest, broad, strong', 0.07, -30), (4, f"Wave 4: shallower ({_ri['r4']*100:.0f}% of W3, {_b4} weeks), above wave 1", -0.2, -14),
      (5, 'Wave 5: new high, less force', 0.10, -16), (6, 'A: first real drop', -0.14, -14)]
for k, s, dy, dx in tx:
    tag(ax, s, (P[k][0] - a, P[k][1] + (0.07 * yr if P[k][2] == 'H' else -0.07 * yr)), (P[k][0] - a + dx, P[k][1] + dy * yr), color=TXT)
save(fig, OUT + 'chart_personality.png')
MF.append(dict(file='chart_personality.png', sym='NIFTY', tf='W', pivots=[dstr('NIFTY', 'W', p[0]) for p in P], prices=[round(p[1]) for p in P]))

json.dump(MF, open(OUT + 'manifest.json', 'w'), indent=1)
print('ok')
