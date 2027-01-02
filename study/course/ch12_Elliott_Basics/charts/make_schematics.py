# Ch12 schematic diagrams: 5-3 cycle, fractal degrees, three hard rules, extensions, corrections overview, channel.
from schem import *
OUT = '/home/claude/trade-data/research/course/ch12_Elliott_Basics/charts/'

# 1. 5-3 cycle
fig, ax = sfig('Schematic · One full Elliott cycle: 5 waves with the trend, 3 waves against it')
P = [(0, 10), (1, 30), (1.6, 20), (3.2, 62), (3.9, 48), (5, 72), (5.9, 55), (6.5, 64), (7.6, 40)]
legs(ax, P[:6], lw=3, cols=[UP, DN, UP, DN, UP]); legs(ax, P[5:], lw=3, cols=[DN, UP, DN])
labs(ax, P, ['0', '1', '2', '3', '4', '5', 'A', 'B', 'C'], fs=13, off=4.5)
ax.add_patch(Rectangle((-0.2, 3), 5.35, 79, fill=False, ec=UP, lw=1.2, ls='--'))
ax.add_patch(Rectangle((5.25, 30), 2.55, 52, fill=False, ec=DN, lw=1.2, ls='--'))
txt(ax, 2.5, 86, 'Motive phase (impulse): 5 waves  ·  1, 3, 5 with trend  ·  2, 4 against', UP, fs=11)
txt(ax, 6.55, 86, 'Corrective phase: 3 waves (A-B-C)', DN, fs=11)
txt(ax, 6.55, 27, 'Correction ends above wave 0:\nthe larger trend is still up', MUTED, fs=9.5)
ax.set_xlim(-0.5, 8.2); ax.set_ylim(0, 92); [sp.set_visible(False) for sp in ax.spines.values()]
save(fig, OUT + 'chart_cycle.png')

# 2. fractal: (1)(2) made of 1-5 and a-b-c, wave 3 made of i-v
fig, ax = sfig('Schematic · Fractal: every wave is built from smaller waves (degrees)')
big = [(0, 10), (8, 80), (11.5, 45)]
p1 = [(0, 10), (1.3, 30), (2.1, 21), (5.0, 62), (5.9, 51), (8, 80)]
legs(ax, big, lw=10, cols=['#1F4D46', '#5A2A33'], alpha=0.9)
c = subdivide((8, 80), (11.5, 45), '3'); legs(ax, c, lw=2.2)
# wave 3 subdivided
s3 = subdivide((2.1, 21), (5.0, 62), '5')
legs(ax, [p1[0], p1[1], p1[2]], lw=2.2); legs(ax, s3, lw=1.6, cols=[BLUE] * 5); legs(ax, p1[3:], lw=2.2)
labs(ax, p1, ['', '1', '2', '3', '4', '5'], fs=12, off=4)
labs(ax, s3[1:5], ['i', 'ii', 'iii', 'iv'], color=BLUE, fs=9.5, off=3.2, circle=False)
labs(ax, c, ['', 'a', 'b', 'c'], fs=12, off=4)
txt(ax, 8, 92, '(1)', TXT, fs=15); txt(ax, 12.15, 45, '(2)', TXT, fs=15)
txt(ax, 6.2, 24, 'Large degree: (1) up, (2) down', TXT, fs=11, ha='left')
txt(ax, 6.2, 18, 'Middle degree: 1-2-3-4-5 inside (1); a-b-c inside (2)', GOLD, fs=11, ha='left')
txt(ax, 6.2, 12, 'Small degree: i-ii-iii-iv-v inside wave 3', BLUE, fs=11, ha='left')
ax.set_xlim(-0.6, 12.8); ax.set_ylim(2, 98); [sp.set_visible(False) for sp in ax.spines.values()]
save(fig, OUT + 'chart_fractal.png')

# 3. three hard rules, three panels, right vs wrong
fig, axs = sfig('Schematic · The three hard rules of an impulse (green = allowed, red = count is wrong)', ncols=3)
fig.subplots_adjust(left=0.01, right=0.99, top=0.84, bottom=0.03, wspace=0.05)
ok = [(0, 10), (1, 40), (1.7, 22), (3.2, 75), (3.9, 58), (5, 85)]
# rule 1
ax = axs[0]; legs(ax, ok[:3], lw=2.6)
ax.plot([1, 2.4], [40, 2], color=DN, lw=2, ls=(0, (4, 3))); ax.plot([2.4], [2], 'x', color=DN, ms=10, mew=2.5)
txt(ax, 2.55, 22, 'Below start:\nnot wave 2', DN, fs=9.5)
ax.plot([-0.3, 3], [10, 10], color=GOLD, ls='--', lw=1.2); txt(ax, 0.75, 6.2, 'Start of wave 1', GOLD, fs=9.5)
labs(ax, ok[:3], ['0', '1', '2'], fs=11, off=5)
txt(ax, 1.5, 96, 'Rule 1', TXT, fs=13); txt(ax, 1.5, 88, 'Wave 2 never goes\nbeyond the start of wave 1', TXT, fs=10)
ax.set_xlim(-0.4, 3.1); ax.set_ylim(-4, 102)
# rule 2
ax = axs[1]; Pw = [(0, 10), (1, 45), (1.6, 30), (2.6, 52), (3.2, 47), (4.4, 82)]
# only rule 2 is broken here: rules 1 and 3 hold (2 above 0, 4 above the top of 1)
assert Pw[2][1] > Pw[0][1] and Pw[4][1] > Pw[1][1]
_w = [Pw[1][1] - Pw[0][1], Pw[3][1] - Pw[2][1], Pw[5][1] - Pw[4][1]]; assert _w[1] < _w[0] and _w[1] < _w[2]
legs(ax, Pw, lw=2.6, cols=[UP, DN, DN, DN, UP]); legs(ax, [Pw[2], Pw[3]], lw=2.6, cols=[DN])
labs(ax, Pw, ['0', '1', '2', '3', '4', '5'], fs=11, off=5)
for (a, b, xo, t) in [(0, 1, -0.25, f'W1 = {_w[0]}'), (2, 3, 3.0, f'W3 = {_w[1]}'), (4, 5, 4.75, f'W5 = {_w[2]}')]:
    ax.annotate('', (xo, Pw[b][1]), (xo, Pw[a][1]), arrowprops=dict(arrowstyle='<->', color=MUTED, lw=1))
    ax.plot([Pw[b][0], xo], [Pw[b][1]] * 2, color=MUTED, lw=0.6, ls=':'); ax.plot([Pw[a][0], xo], [Pw[a][1]] * 2, color=MUTED, lw=0.6, ls=':')
    if t.startswith('W1'): txt(ax, xo - 0.08, (Pw[a][1] + Pw[b][1]) / 2, t, MUTED, fs=9, ha='right')
    elif t.startswith('W3'): txt(ax, xo, Pw[a][1] - 4.5, t, DN, fs=9)
    else: txt(ax, xo + 0.08, (Pw[a][1] + Pw[b][1]) / 2, t, MUTED, fs=9, ha='left')
txt(ax, 2.3, 96, 'Rule 2', TXT, fs=13); txt(ax, 2.3, 88, 'Wave 3 is never the\nshortest of 1, 3, 5', TXT, fs=10)
txt(ax, 2.6, 4, 'Wave 3 shortest: wrong count', DN, fs=9.5)
ax.set_xlim(-1.3, 5.9); ax.set_ylim(-4, 102)
# rule 3
ax = axs[2]; legs(ax, ok[:4], lw=2.6)
legs(ax, [(3.2, 75), (3.9, 33)], lw=2, cols=[DN]); ax.plot([3.9], [33], 'x', color=DN, ms=10, mew=2.5)
legs(ax, [(3.2, 75), (3.9, 58), (5, 85)], lw=2.6, cols=[UP, UP], alpha=0.9); legs(ax, [(3.2, 75), (3.9, 58)], lw=2.6, cols=[DN])
ax.plot([0.8, 5.2], [40, 40], color=GOLD, ls='--', lw=1.2); txt(ax, 4.5, 43.5, 'Top of wave 1', GOLD, fs=9.5)
ax.add_patch(Rectangle((0.8, 10), 4.4, 30, color=GOLD, alpha=0.07))
txt(ax, 3.2, 20, 'Wave 1 territory:\nwave 4 must stay out', MUTED, fs=9)
labs(ax, ok, ['0', '1', '2', '3', '4', '5'], fs=11, off=5)
txt(ax, 2.5, 96, 'Rule 3', TXT, fs=13); txt(ax, 2.5, 88, 'Wave 4 never enters\nwave 1 price territory', TXT, fs=10)
ax.set_xlim(-0.4, 5.4); ax.set_ylim(-4, 102)
save(fig, OUT + 'chart_rules.png')

# 4. extensions: 1st, 3rd, 5th
fig, axs = sfig('Schematic · Extension: usually one of waves 1, 3 or 5 is stretched and subdivides clearly', ncols=3)
fig.subplots_adjust(left=0.01, right=0.99, top=0.86, bottom=0.03, wspace=0.05)
cases = [('Wave 1 extended', [(0, 0), (3, 60), (3.6, 42), (4.6, 70), (5.1, 63), (6, 76)], (0, 1)),
         ('Wave 3 extended', [(0, 0), (1, 16), (1.5, 8), (4.2, 64), (4.8, 52), (6, 70)], (2, 3)),
         ('Wave 5 extended', [(0, 0), (1, 14), (1.5, 7), (2.6, 26), (3.1, 19), (6, 74)], (4, 5))]
for ax, (t, Pw, (a, b)) in zip(axs, cases):
    _r = impulse_check([(i, y, 'L' if i % 2 == 0 else 'H') for i, (_, y) in enumerate(Pw)]); assert _r['valid'] and _r['new5'], t   # all three rules
    sub = subdivide(Pw[a], Pw[b], '5')
    for k in range(5):
        if k == a: legs(ax, sub, lw=2.2, cols=[BLUE] * 5)
        else: legs(ax, [Pw[k], Pw[k + 1]], lw=2.6)
    labs(ax, Pw, ['0', '1', '2', '3', '4', '5'], fs=11, off=5)
    labs(ax, sub[1:5], ['i', 'ii', 'iii', 'iv'], color=BLUE, fs=8.5, off=3.6, circle=False)
    txt(ax, 3, 86, t, TXT, fs=12.5)
    ax.set_xlim(-0.6, 6.6); ax.set_ylim(-9, 93)
txt(axs[1], 3, 77, 'Most common in stock indices', GOLD, fs=10)
save(fig, OUT + 'chart_extension.png')

# 5. corrections overview: zigzag 5-3-5, flat 3-3-5, triangle 3-3-3-3-3
fig, axs = sfig('Schematic · Three families of corrections (shown inside an uptrend)', ncols=3)
fig.subplots_adjust(left=0.01, right=0.99, top=0.86, bottom=0.03, wspace=0.05)
ax = axs[0]; Z = [(0, 90), (1.6, 45), (2.4, 68), (4, 20)]
legs(ax, subdivide(Z[0], Z[1], '5'), lw=2); legs(ax, subdivide(Z[1], Z[2], '3'), lw=2); legs(ax, subdivide(Z[2], Z[3], '5'), lw=2)
labs(ax, Z, ['', 'A', 'B', 'C'], fs=12, off=6)
txt(ax, 2, 104, 'Zigzag  5-3-5', TXT, fs=12.5); txt(ax, 2, 6, 'Sharp, deep; C beyond A', MUTED, fs=10)
ax.set_xlim(-0.5, 4.5); ax.set_ylim(0, 112)
ax = axs[1]; F = [(0, 90), (1.4, 50), (2.8, 88), (4.2, 44)]
legs(ax, subdivide(F[0], F[1], '3'), lw=2); legs(ax, subdivide(F[1], F[2], '3'), lw=2); legs(ax, subdivide(F[2], F[3], '5'), lw=2)
labs(ax, F, ['', 'A', 'B', 'C'], fs=12, off=6)
txt(ax, 2.1, 104, 'Flat  3-3-5', TXT, fs=12.5); txt(ax, 2.1, 6, 'Sideways; B returns near the start', MUTED, fs=10)
ax.set_xlim(-0.5, 4.7); ax.set_ylim(0, 112)
ax = axs[2]; T = [(0, 92), (1, 40), (2, 80), (2.9, 50), (3.7, 72), (4.4, 58), (5.4, 100)]
legs(ax, T[:6], lw=2); legs(ax, [T[5], T[6]], lw=2.4, cols=[UP])
ax.plot([1, 4.8], [40, 40 + (50 - 40) / 1.9 * 3.8], color=MUTED, ls='--', lw=1); ax.plot([2, 4.8], [80, 80 - (80 - 72) / 1.7 * 2.8], color=MUTED, ls='--', lw=1)
labs(ax, T[:6], ['', 'A', 'B', 'C', 'D', 'E'], fs=11, off=6)
txt(ax, 2.6, 104, 'Triangle  3-3-3-3-3', TXT, fs=12.5); txt(ax, 2.6, 6, 'Converging; then a thrust', MUTED, fs=10)
ax.set_xlim(-0.5, 5.8); ax.set_ylim(0, 112)
save(fig, OUT + 'chart_corrections.png')
print('ok')
