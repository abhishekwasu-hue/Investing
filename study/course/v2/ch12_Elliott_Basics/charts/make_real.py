# Ch12 real-data charts. Every count is "one possible count" found by the swing detector + rule checks (ewlib / ewdetect),
# then checked by eye. Pivots are recomputed from data here (no hand-typed prices).
from ewlib import *
import json
OUT = '/home/claude/trade-data/research/course/v2/ch12_Elliott_Basics/charts/'
MF = []

USED = set()
def pv_from(sym, tf, kind, n, test=None, degrees=(1, 2, 0)):
    """v2: FIND the example on the swings2 D1 / D2 (then D0) pivots of this symbol / timeframe by its rule test.
    No hand-picked dates and no ATR multiples. The first fitting example not used by another chart is taken."""
    df = load(sym, tf)
    for deg in degrees:
        pv = zigzag(df, degree=deg)[:-1]
        for j in range(len(pv) - n + 1):
            P = pv[j:j + n]; key = (sym, tf, P[0][0], P[-1][0])
            if key in USED: continue
            if kind_ok(kind, P, df) and (test is None or test(P, df)):
                USED.add(key); P = list(P); DEGU[id(P)] = deg; return P
    raise SystemExit(f'no {kind} example on {sym} {tf}')
DEGU = {}

def kind_ok(kind, P, df):
    if kind == 'fail':
        sg = 1 if P[0][2] == 'L' else -1; q = [x[1] * sg for x in P]
        return q[2] > q[0] and q[3] > q[1] and (q[3] - q[2]) >= (q[1] - q[0]) and q[4] <= q[1]
    r = impulse_check(P[:6])
    if not (r['valid'] and r['new5']): return False
    if kind == 'imp': return True
    if kind == 'imp7': return True
    if kind == 'cycle':   # 5 up then a zigzag A-B-C (book rules: B not beyond 5's start of A, C beyond A's end)
        from ewdetect import zigzag_abc
        return zigzag_abc(P[5:9]) is not None
    return False

def dstr(sym, tf, i):
    return str(load(sym, tf).index[i])[:16 if tf in ('1H', '15M') else 10]

def box(ax, x, y, s, col=GOLD, fs=10, ha='left', va='top'):
    ax.text(x, y, s, color=TXT, fontsize=fs, fontweight='bold', ha=ha, va=va, zorder=12, linespacing=1.45,
            bbox=dict(boxstyle='round,pad=0.45', fc=BG, ec=col, lw=1.0))

# R1: full cycle, NIFTY weekly (v2: no BANKNIFTY weekly 5 + zigzag on the new swings)
P = pv_from('NIFTY', 'W', 'cycle', 9)
a, b = P[0][0] - 12, P[-1][0] + 8
fig, ax, d, yr = wave_chart('NIFTY', 'W', a, b, P, ['0', '1', '2', '3', '4', '5', 'A', 'B', 'C'],
                            f"NIFTY · Weekly · One possible count: 5 waves {'up' if P[0][2] == 'L' else 'down'}, then A-B-C {'down' if P[0][2] == 'L' else 'up'}", OUT + 'x.png', margin_frac=0.08)
w4lo, w4hi = sorted([P[3][1], P[4][1]]); cin = w4lo <= P[8][1] <= w4hi
cpos = 'inside' if cin else ('beyond' if (P[8][1] < w4lo if P[0][2] == 'L' else P[8][1] > w4hi) else 'short of')
bx, by, bha, bva = free_corner(ax, d, [(p[0] - a, p[1]) for p in P])
box(ax, bx, by, f'Motive: 0 -> 5 (with the trend)\nCorrective: 5 -> C (against it)\nC ended {cpos} the wave-4 span\n(wave 4 = one degree smaller than A-B-C)', fs=10, ha=bha, va=bva)
CYC = dict(c_in_w4_span=bool(cin), c_pos=cpos)
save(fig, OUT + 'chart_cycle_real.png')
MF.append(dict(file='chart_cycle_real.png', sym='NIFTY', tf='W', pivots=[dstr('NIFTY', 'W', p[0]) for p in P],
               prices=[round(p[1], 2) for p in P], caption_en='Impulse 0-5 and A-B-C correction; one possible count', **CYC))

# R2: degrees, NIFTY daily with wave 3 subdivided
P = pv_from('NIFTY', 'D', 'imp', 6, test=lambda P, df: find_sub(df, P[2][0], P[3][0], P[0][2] == 'L') is not None)
df = load('NIFTY', 'D'); sub, ksub = find_sub(df, P[2][0], P[3][0], P[0][2] == 'L')
a, b = P[0][0] - 10, P[5][0] + 12
fig, ax, d, yr = wave_chart('NIFTY', 'D', a, b, P, ['0', '1', '2', '3', '4', '5'],
                            'NIFTY · Daily · Degrees: wave 3 is itself five smaller waves (one possible count)', '', sub=sub,
                            sub_labels=['', 'i', 'ii', 'iii', 'iv', ''], margin_frac=0.06)
bx, by, bha, bva = free_corner(ax, d, [(p[0] - a, p[1]) for p in P + sub])
box(ax, bx, by, 'Gold 0-5 = larger degree\nBlue i-v = smaller degree inside wave 3\n(sub-wave v ends at wave 3)', fs=10, ha=bha, va=bva)
save(fig, OUT + 'chart_degrees.png')
MF.append(dict(file='chart_degrees.png', sym='NIFTY', tf='D', pivots=[dstr('NIFTY', 'D', p[0]) for p in P], prices=[round(p[1], 2) for p in P],
               sub=[dstr('NIFTY', 'D', p[0]) for p in sub], caption_en='Impulse with wave 3 subdivided i-v'))

# R3: three rules checked on a real count, BANKNIFTY daily
P = pv_from('BANKNIFTY', 'D', 'imp', 6); r = impulse_check(P)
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
save(fig, OUT + 'chart_rules_real.png')
MF.append(dict(file='chart_rules_real.png', sym='BANKNIFTY', tf='D', pivots=[dstr('BANKNIFTY', 'D', p[0]) for p in P], prices=[round(p[1], 2) for p in P],
               w=[round(r[k]) for k in ('w1', 'w2', 'w3', 'w4', 'w5')]))

# R4: invalid count, NIFTY daily: 0-1-2-3 up then price falls into wave 1 territory
P = pv_from('NIFTY', 'D', 'fail', 5, test=lambda P, df: P[0][2] == 'L'); df = load('NIFTY', 'D')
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
MF.append(dict(file='chart_invalid.png', sym='NIFTY', tf='D', pivots=[dstr('NIFTY', 'D', p[0]) for p in P], prices=[round(p[1], 2) for p in P], break_bar=dstr('NIFTY', 'D', brk)))

# R5: extended wave 3, NIFTY 1 hour (down impulse)
P = pv_from('NIFTY', '1H', 'imp', 6, test=lambda P, df: impulse_check(P)['x3'] >= 1.618 and P[0][2] == 'H'); r = impulse_check(P); df = load('NIFTY', '1H')
sub = find_sub(df, P[2][0], P[3][0], P[0][2] == 'L')
a, b = P[0][0] - 8, min(len(df), P[5][0] + 14)
fig, ax, d, yr = wave_chart('NIFTY', '1H', a, b, P, ['0', '1', '2', '3', '4', '5'],
                            'NIFTY · 1 Hour · Extended wave 3 in a falling impulse (one possible count)', '', sub=sub[0] if sub else None,
                            sub_labels=['', 'i', 'ii', 'iii', 'iv', ''], margin_frac=0.12)
box(ax, 1, ax.get_ylim()[0] + 0.05 * yr, f"W1 {fmt(r['w1'])} pts · W3 {fmt(r['w3'])} pts\nW3 = {r['x3']:.2f} x W1 (extended)\nW5 {fmt(r['w5'])} pts", fs=10, va='bottom')
save(fig, OUT + 'chart_ext_real.png')
MF.append(dict(file='chart_ext_real.png', sym='NIFTY', tf='1H', pivots=[dstr('NIFTY', '1H', p[0]) for p in P], prices=[round(p[1], 2) for p in P], x3=round(r['x3'], 2)))

# R6: alternation, BANKNIFTY daily k3
P = pv_from('BANKNIFTY', 'D', 'imp', 6, test=lambda P, df: (lambda r: r['r2'] > r['r4'] and (P[4][0] - P[3][0]) > (P[2][0] - P[1][0]))(impulse_check(P))); r = impulse_check(P)
a, b = P[0][0] - 8, P[5][0] + 8
fig, ax, d, yr = wave_chart('BANKNIFTY', 'D', a, b, P, ['0', '1', '2', '3', '4', '5'],
                            'BANKNIFTY · Daily · Alternation: wave 2 sharp, wave 4 sideways', '', margin_frac=0.05)
df = load('BANKNIFTY', 'D')
for (i0, i1, col, t, up) in [(P[1][0], P[2][0], DN, f"Wave 2: sharp\n{P[2][0]-P[1][0]} bars, {r['r2']*100:.0f}% of wave 1", True),
                             (P[3][0], P[4][0], BLUE, f"Wave 4: sideways\n{P[4][0]-P[3][0]} bars, {r['r4']*100:.0f}% of wave 3", False)]:
    lo = df.low.values[i0:i1 + 1].min(); hi = df.high.values[i0:i1 + 1].max()
    ax.add_patch(Rectangle((i0 - a - 0.5, lo), i1 - i0 + 1, hi - lo, color=col, alpha=0.13, zorder=1))
    ax.add_patch(Rectangle((i0 - a - 0.5, lo), i1 - i0 + 1, hi - lo, fill=False, ec=col, lw=1.0, zorder=1))
    box(ax, (i0 + i1) / 2 - a, (lo - 0.07 * yr) if not up else (lo - 0.07 * yr), t, col=col, fs=9.5, ha='center', va='top')
save(fig, OUT + 'chart_alternation.png')
MF.append(dict(file='chart_alternation.png', sym='BANKNIFTY', tf='D', pivots=[dstr('BANKNIFTY', 'D', p[0]) for p in P], prices=[round(p[1], 2) for p in P],
               bars2=P[2][0] - P[1][0], bars4=P[4][0] - P[3][0], r2=round(r['r2'], 2), r4=round(r['r4'], 2)))

# R7: channel, BANKNIFTY daily
P = pv_from('BANKNIFTY', 'D', 'imp', 6, test=lambda P, df: abs(P[3][1] + (P[4][1] - P[2][1]) / (P[4][0] - P[2][0]) * (P[5][0] - P[3][0]) - P[5][1]) <= 0.25 * abs(P[5][1] - P[4][1]) and P[0][2] == 'L')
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
MF.append(dict(file='chart_channel.png', sym='BANKNIFTY', tf='D', pivots=[dstr('BANKNIFTY', 'D', p[0]) for p in P], prices=[round(p[1], 2) for p in P], upper_at5=round(up5)))

# R8: impulse then zigzag, NIFTY daily
P = pv_from('NIFTY', 'D', 'cycle', 9, test=lambda P, df: P[0][2] == 'L')
A = P[5][1] - P[6][1]; B = P[7][1] - P[6][1]; C = P[7][1] - P[8][1]
a, b = P[0][0] - 6, P[8][0] + 10
fig, ax, d, yr = wave_chart('NIFTY', 'D', a, b, P, ['0', '1', '2', '3', '4', '5', 'A', 'B', 'C'],
                            'NIFTY · Daily · Five up, then a zigzag A-B-C (one possible count)', '', margin_frac=0.05)
box(ax, 2, ax.get_ylim()[1] - 0.04 * yr, f'A = {fmt(A)} pts\nB retraced {B/A*100:.0f}% of A\nC = {fmt(C)} pts = {C/A:.2f} x A', fs=10)
save(fig, OUT + 'chart_abc_real.png')
MF.append(dict(file='chart_abc_real.png', sym='NIFTY', tf='D', pivots=[dstr('NIFTY', 'D', p[0]) for p in P], prices=[round(p[1], 2) for p in P],
               rb=round(B / A, 2), rc=round(C / A, 2)))

# R9: Fibonacci on a real count, BANKNIFTY daily 2025
P = pv_from('BANKNIFTY', 'D', 'imp', 6); r = impulse_check(P)
p0, p1, p2, p3, p4, p5 = [p[1] for p in P]
fibs = [(fib_ret(p0, p1, 0.5), 'W2 50% ' + fmt(fib_ret(p0, p1, 0.5)), DN, P[1][0]),
        (fib_ret(p0, p1, 0.618), 'W2 61.8% ' + fmt(fib_ret(p0, p1, 0.618)), DN, P[1][0]),
        (fib_ret(p0, p1, 0.786), 'W2 78.6% ' + fmt(fib_ret(p0, p1, 0.786)), DN, P[1][0]),
        (fib_proj(p0, p1, p2, 1.0), 'W3 = 1.0 x W1 ' + fmt(fib_proj(p0, p1, p2, 1.0)), UP, P[2][0]),
        (fib_proj(p0, p1, p2, 1.618), 'W3 = 1.618 x W1 ' + fmt(fib_proj(p0, p1, p2, 1.618)), UP, P[2][0]),
        (fib_ret(p2, p3, 0.382), 'W4 38.2% ' + fmt(fib_ret(p2, p3, 0.382)), BLUE, P[3][0])]
a, b = P[0][0] - 6, P[5][0] + 3
fig, ax, d, yr = wave_chart('BANKNIFTY', 'D', a, b, P, ['0', '1', '2', '3', '4', '5'],
                            'BANKNIFTY · Daily · Fibonacci measures on one possible count', '', fibs=fibs, margin_frac=0.3, pad=0.08)
yl_ = ax.get_ylim(); up_ = P[0][2] == 'L'; bva = 'top' if up_ else 'bottom'; by = yl_[1] - 0.03 * yr if up_ else yl_[0] + 0.03 * yr
box(ax, 1, by, f"Wave 2 = {r['r2']*100:.0f}% of W1\nWave 3 = {r['x3']:.2f} x W1\nWave 4 = {r['r4']*100:.0f}% of W3", fs=10, ha='left', va=bva)
save(fig, OUT + 'chart_fib_real.png')
MF.append(dict(file='chart_fib_real.png', sym='BANKNIFTY', tf='D', pivots=[dstr('BANKNIFTY', 'D', p[0]) for p in P], prices=[round(p[1], 2) for p in P],
               r2=round(r['r2'], 3), x3=round(r['x3'], 3), r4=round(r['r4'], 3)))

# R11: personality, NIFTY weekly 2016-2018
P = pv_from('NIFTY', 'W', 'imp7', 7, test=lambda P, df: P[0][2] == 'L')
a, b = P[0][0] - 6, P[6][0] + 4
fig, ax, d, yr = wave_chart('NIFTY', 'W', a, b, P, ['0', '1', '2', '3', '4', '5', 'A'],
                            'NIFTY · Weekly · Wave personality on one possible count', '', margin_frac=0.04)
tx = [(1, 'Wave 1: first leg of the new trend', 0.16, -18), (2, 'Wave 2: gives back much of wave 1', -0.16, 6),
      (3, 'Wave 3: longest, broad, strong', 0.07, -30), (4, 'Wave 4: slow, sideways', -0.2, -14),
      (5, 'Wave 5: new high, less force', 0.10, -16), (6, 'A: feels like just a pullback', -0.14, -14)]
for k, s, dy, dx in tx:
    tag(ax, s, (P[k][0] - a, P[k][1] + (0.07 * yr if P[k][2] == 'H' else -0.07 * yr)), (P[k][0] - a + dx, P[k][1] + dy * yr), color=TXT)
save(fig, OUT + 'chart_personality.png')
MF.append(dict(file='chart_personality.png', sym='NIFTY', tf='W', pivots=[dstr('NIFTY', 'W', p[0]) for p in P], prices=[round(p[1], 2) for p in P]))

json.dump(MF, open(OUT + 'manifest.json', 'w'), indent=1)
print('ok')
