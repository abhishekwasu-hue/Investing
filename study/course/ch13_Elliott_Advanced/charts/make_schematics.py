# Ch13 schematics: pattern family, diagonals, zigzags, flats, triangles + thrust, combinations, setup map, stop phases.
import sys; sys.path.insert(0, '/home/claude/trade-data/research/course/ch12_Elliott_Basics/charts')
from schem import *
OUT = '/home/claude/trade-data/research/course/ch13_Elliott_Advanced/charts/'
def clean(ax): [sp.set_visible(False) for sp in ax.spines.values()]

# 1. pattern family
fig, ax = sfig('Map · The Elliott pattern family'); clean(ax)
def node(x, y, s, col, w=2.3, h=0.9, fs=11):
    ax.add_patch(matplotlib.patches.FancyBboxPatch((x - w / 2, y - h / 2), w, h, boxstyle='round,pad=0.05', fc=BG, ec=col, lw=1.6, zorder=3))
    txt(ax, x, y, s, col if col != MUTED else TXT, fs=fs)
def link(x0, y0, x1, y1): ax.plot([x0, x0, x1, x1], [y0, (y0 + y1) / 2, (y0 + y1) / 2, y1], color=MUTED, lw=1.1, zorder=1)
node(6.5, 9, 'Elliott patterns', GOLD, w=3)
node(3, 7, 'MOTIVE (with trend)', UP, w=3.4); node(9.95, 7, 'CORRECTIVE (against trend)', DN, w=4)
link(6.5, 8.55, 3, 7.45); link(6.5, 8.55, 9.95, 7.45)
for x, s in [(1.6, 'Impulse\n5-3-5-3-5'), (4.4, 'Diagonal\nleading / ending')]:
    node(x, 5, s, UP, w=2.5, h=1.1); link(3, 6.55, x, 5.55)
for x, s in [(6.9, 'Zigzag\n5-3-5'), (8.95, 'Flat\n3-3-5'), (11.0, 'Triangle\n3-3-3-3-3'), (13.05, 'Combination\nW-X-Y')]:
    node(x, 5, s, DN, w=1.85, h=1.1, fs=10.5); link(9.95, 6.55, x, 5.55)
for x, s in [(6.9, 'single\ndouble\ntriple'), (8.95, 'regular\nexpanded\nrunning'), (11.0, 'contracting\nbarrier\nexpanding'), (13.05, 'double three\ntriple three')]:
    node(x, 2.9, s, MUTED, w=1.85, h=1.6, fs=9.5); link(x, 4.45, x, 3.7)
node(1.6, 2.9, 'wave 3 is always\nan impulse', MUTED, w=2.5, h=1.6, fs=9.5); link(1.6, 4.45, 1.6, 3.7)
node(4.4, 2.9, 'wave 4 overlaps\nwave 1 (allowed)', MUTED, w=2.5, h=1.6, fs=9.5); link(4.4, 4.45, 4.4, 3.7)
ax.set_xlim(0.2, 14.2); ax.set_ylim(1.5, 9.8)
save(fig, OUT + 'chart_family.png')

# 2. diagonals
fig, axs = sfig('Schematic · Diagonals: wedge-shaped five waves, wave 4 overlaps wave 1', ncols=2)
fig.subplots_adjust(left=0.01, right=0.99, top=0.86, bottom=0.03, wspace=0.04)
ax = axs[0]; E = [(0, 10), (1.6, 58), (2.4, 34), (3.6, 72), (4.3, 56), (5.2, 80), (6.6, 6)]   # reversal ends beyond the origin (10)
_w = [E[1][1] - E[0][1], E[1][1] - E[2][1], E[3][1] - E[2][1], E[3][1] - E[4][1], E[5][1] - E[4][1]]
assert _w[2] < _w[0] and _w[4] < _w[2] and _w[3] < _w[1] and E[4][1] < E[1][1] and E[6][1] <= E[0][1]
legs(ax, E[:6], lw=2.4); legs(ax, [E[5], E[6]], lw=2.4, cols=[GOLD])
ax.plot([1.6, 5.6], [58, 58 + (72 - 58) / 2 * 4], color=MUTED, ls='--', lw=1); ax.plot([0.4, 5.6], [34 - (56 - 34) / 1.9 * 2, 34 + (56 - 34) / 1.9 * 3.2], color=MUTED, ls='--', lw=1)
ax.plot([0, 6.8], [10, 10], color=GOLD, ls=':', lw=1.2); txt(ax, 2.2, 6.5, 'origin', GOLD, fs=9.5)
ax.add_patch(Rectangle((1.6, 34), 2.7, 24, color=GOLD, alpha=0.08)); txt(ax, 3.85, 44, 'overlap\n4 into 1', MUTED, fs=9)
labs(ax, E[:6], ['0', '1', '2', '3', '4', '5'], fs=11, off=5)
txt(ax, 3.2, 100, 'Ending diagonal', TXT, fs=12.5); txt(ax, 3.2, 92, 'in wave 5 or C · sub-waves 3-3-3-3-3', MUTED, fs=10)
txt(ax, 3.9, 20, 'then a sharp reversal, usually back to the origin', GOLD, fs=9.5)
ax.set_xlim(-0.4, 7); ax.set_ylim(0, 106)
ax = axs[1]; L = [(0, 10), (1.4, 50), (2.1, 30), (3.1, 64), (3.7, 46), (4.5, 76), (5.6, 42), (7, 98)]
_w = [L[1][1] - L[0][1], L[1][1] - L[2][1], L[3][1] - L[2][1], L[3][1] - L[4][1], L[5][1] - L[4][1]]
assert L[4][1] < L[1][1] and _w[2] < _w[0] and _w[4] < _w[2] and _w[3] < _w[1]   # wave 4 overlaps wave 1; contracting
legs(ax, L[:6], lw=2.4); legs(ax, [L[5], L[6]], lw=2.4, cols=[DN]); legs(ax, [L[6], L[7]], lw=2.4, cols=[UP])
labs(ax, L[:6], ['0', '1', '2', '3', '4', '5'], fs=11, off=5)
labs(ax, L[6:], ['(2)', '(3)'], fs=11, off=6, circle=False, color=TXT)
txt(ax, 2.85, 37, 'overlap\n4 into 1', MUTED, fs=9); ax.add_patch(Rectangle((1.4, 46), 2.3, 4, color=GOLD, alpha=0.12))
txt(ax, 3.5, 100, 'Leading diagonal', TXT, fs=12.5); txt(ax, 3.5, 92, 'in wave 1 or A · rare', MUTED, fs=10)
txt(ax, 6.0, 22, 'deep wave (2) follows,\nthen wave (3)', GOLD, fs=9.5)
txt(ax, 2.3, 80, 'whole wedge = wave (1)', MUTED, fs=9.5)
ax.set_xlim(-0.4, 7.6); ax.set_ylim(0, 112)
save(fig, OUT + 'chart_diagonals.png')

# 3. zigzag + double zigzag
fig, axs = sfig('Schematic · Zigzag (5-3-5) and double zigzag (W-X-Y)', ncols=2)
fig.subplots_adjust(left=0.01, right=0.99, top=0.86, bottom=0.03, wspace=0.04)
ax = axs[0]; Z = [(0, 92), (1.6, 50), (2.5, 72), (4.2, 28)]
legs(ax, subdivide(Z[0], Z[1], '5'), lw=2); legs(ax, subdivide(Z[1], Z[2], '3'), lw=2); legs(ax, subdivide(Z[2], Z[3], '5'), lw=2)
labs(ax, Z, ['0', 'A', 'B', 'C'], fs=12, off=6)
ax.plot([1.6, 4.6], [50, 50], color=MUTED, ls=':', lw=1); txt(ax, 4.0, 53.5, 'end of A', MUTED, fs=9)
txt(ax, 2.2, 104, 'Zigzag', TXT, fs=12.5)
txt(ax, 0.2, 14, 'B (if B is a zigzag): 50-79% of A · B never beyond 0\nC beyond A end · most often C = A', MUTED, fs=9.5, ha='left')
ax.set_xlim(-0.4, 5); ax.set_ylim(4, 112)
ax = axs[1]; W = [(0, 95), (0.9, 70), (1.4, 82), (2.4, 58), (3.0, 72), (3.9, 48), (4.4, 58), (5.5, 30)]
legs(ax, W, lw=2.2)
labs(ax, W, ['0', 'a', 'b', 'W', 'X', 'a', 'b', 'Y'], fs=11, off=6)
txt(ax, 2.7, 104, 'Double zigzag', TXT, fs=12.5)
txt(ax, 0.2, 14, 'Two zigzags joined by X (any correction)\nX never beyond 0 · most often Y = W', MUTED, fs=9.5, ha='left')
ax.set_xlim(-0.4, 6.1); ax.set_ylim(4, 112)
save(fig, OUT + 'chart_zigzags.png')

# 4. flats
fig, axs = sfig('Schematic · Flats (3-3-5): where B and C end decides the type', ncols=3)
fig.subplots_adjust(left=0.01, right=0.99, top=0.86, bottom=0.03, wspace=0.04)
for ax, (t, B, C, note) in zip(axs, [('Regular', 88, 42, 'B ends near 0 · C just past A'),
                                    ('Expanded (most common)', 102, 30, 'B beyond 0 · C well past A'),
                                    ('Running (rare)', 100, 58, 'B beyond 0 · C fails to reach A')]):
    F = [(0, 90), (1.4, 50), (2.8, B), (4.2, C)]
    legs(ax, subdivide(F[0], F[1], '3'), lw=2); legs(ax, subdivide(F[1], F[2], '3'), lw=2); legs(ax, subdivide(F[2], F[3], '5'), lw=2)
    ax.plot([0, 4.6], [90, 90], color=MUTED, ls=':', lw=1); ax.plot([1.4, 4.6], [50, 50], color=MUTED, ls=':', lw=1)
    labs(ax, F, ['0', 'A', 'B', 'C'], fs=12, off=6)
    txt(ax, 2.1, 118, t, TXT, fs=12.5); txt(ax, 2.1, 12, note, MUTED, fs=9.5)
    ax.set_xlim(-0.4, 4.8); ax.set_ylim(4, 126)
save(fig, OUT + 'chart_flats.png')

# 5. triangles + thrust
fig, axs = sfig('Schematic · Triangles (3-3-3-3-3) and the post-triangle thrust', ncols=3)
fig.subplots_adjust(left=0.01, right=0.99, top=0.86, bottom=0.03, wspace=0.04)
ax = axs[0]; T = [(0, 95), (1, 40), (2, 80), (2.9, 50), (3.7, 72), (4.4, 58)]
legs(ax, T, lw=2); ax.plot([1, 4.8], [40, 60], color=MUTED, ls='--', lw=1); ax.plot([0, 4.8], [88, 70], color=MUTED, ls='--', lw=1)
labs(ax, T, ['', 'A', 'B', 'C', 'D', 'E'], fs=11, off=6); txt(ax, 2.4, 112, 'Contracting', TXT, fs=12.5)
txt(ax, 2.4, 12, 'C inside A · D inside B · E inside C', MUTED, fs=9.5); ax.set_xlim(-0.4, 5.2); ax.set_ylim(4, 120)
ax = axs[1]; T = [(0, 90), (1, 40), (2, 80), (2.9, 52), (3.7, 80), (4.4, 64)]
legs(ax, T, lw=2); ax.plot([0.8, 4.8], [80, 80], color=MUTED, ls='--', lw=1); ax.plot([1, 4.8], [40, 70], color=MUTED, ls='--', lw=1)
labs(ax, T, ['', 'A', 'B', 'C', 'D', 'E'], fs=11, off=6); txt(ax, 2.4, 112, 'Barrier', TXT, fs=12.5)
txt(ax, 2.4, 12, 'B-D line flat · A-C line rising', MUTED, fs=9.5); ax.set_xlim(-0.4, 5.2); ax.set_ylim(4, 120)
ax = axs[2]; T = [(0.6, 90), (1.4, 46), (2.2, 80), (3.0, 52), (3.7, 72), (4.3, 60), (5.4, 98)]
legs(ax, T[:6], lw=2); legs(ax, [T[5], T[6]], lw=2.6, cols=[GOLD])
a_c = lambda x: 46 + (52 - 46) / 1.6 * (x - 1.4); b_d = lambda x: 80 + (72 - 80) / 1.5 * (x - 2.2)
ax.plot([0.6, 4.8], [a_c(0.6), a_c(4.8)], color=MUTED, ls='--', lw=1); ax.plot([0.6, 4.8], [b_d(0.6), b_d(4.8)], color=MUTED, ls='--', lw=1)
wdt = b_d(0.6) - a_c(0.6)
ax.annotate('', (0.6, b_d(0.6)), (0.6, a_c(0.6)), arrowprops=dict(arrowstyle='<->', color=BLUE, lw=1.4))
txt(ax, 0.75, (b_d(0.6) + a_c(0.6)) / 2, 'width', BLUE, fs=9.5, ha='left')
ax.annotate('', (4.9, 60 + wdt), (4.9, 60), arrowprops=dict(arrowstyle='<->', color=BLUE, lw=1.4))
ax.plot([4.3, 5.5], [60 + wdt] * 2, color=GOLD, ls=':', lw=1.2); txt(ax, 5.0, 60 + wdt + 5, 'minimum target', GOLD, fs=9.5)
labs(ax, T[:6], ['', 'A', 'B', 'C', 'D', 'E'], fs=11, off=6); txt(ax, 3, 112, 'Thrust measure', TXT, fs=12.5)
txt(ax, 3, 12, 'width at start, added from E', MUTED, fs=9.5); ax.set_xlim(0.2, 5.9); ax.set_ylim(4, 120)
save(fig, OUT + 'chart_triangles.png')

# 6. combination
fig, ax = sfig('Schematic · Combination (double three): two corrections joined by X'); clean(ax)
Wz = [(0, 90), (1.2, 55), (1.8, 70), (3.0, 40)]
legs(ax, Wz, lw=2.2)
X = [(3.0, 40), (3.8, 62)]; legs(ax, X, lw=2.2)
# Y = contracting triangle: C stays above A, D below B, E above C; the A-C and B-D lines pass through the points
Y = [(3.8, 62), (4.6, 42), (5.4, 58), (6.2, 46), (6.9, 54), (7.5, 49.5)]
assert Y[3][1] > Y[1][1] and Y[4][1] < Y[2][1] and Y[5][1] > Y[3][1]
legs(ax, Y, lw=2.2)
for (p, q) in [(Y[1], Y[3]), (Y[2], Y[4])]:
    sl = (q[1] - p[1]) / (q[0] - p[0]); xs = [p[0] - 0.2, 7.8]; ax.plot(xs, [p[1] + sl * (x - p[0]) for x in xs], color=MUTED, ls='--', lw=1)
legs(ax, [Y[5], (8.8, 96)], lw=2.6, cols=[UP])
labs(ax, [Wz[0], Wz[1], Wz[2], Wz[3], X[1]], ['0', 'a', 'b', 'W', 'X'], fs=12, off=5)
labs(ax, Y[1:], ['A', 'B', 'C', 'D', 'E'], fs=10, off=4.5, color=BLUE)
txt(ax, 7.2, 30, 'Y = triangle (always last)', BLUE, fs=10.5)
txt(ax, 1.5, 20, 'W = zigzag  ·  X = any correction (usually a zigzag)  ·  Y = flat or triangle', TXT, fs=11, ha='left')
txt(ax, 1.5, 13, 'Mostly sideways · up to three pieces (W-X-Y-X-Z) · a triangle only as the last piece', MUTED, fs=10, ha='left')
ax.set_xlim(-0.4, 9.4); ax.set_ylim(8, 102)
save(fig, OUT + 'chart_combination.png')

# 7. setup map
fig, ax = sfig('Map · Waves 2, 4, 5, B set up the trades; waves 3, 5, A, C are the moves we trade (Kennedy)'); clean(ax)
P = [(0, 10), (1.2, 38), (1.9, 24), (3.6, 72), (4.3, 58), (5.4, 84), (6.4, 62), (7.0, 74), (8.2, 44), (9.6, 80)]
legs(ax, P, lw=2.4)
labs(ax, P, ['0', '1', '2', '3', '4', '5', 'A', 'B', 'C', ''], fs=12, off=5)
for (x, y, s, col, dy) in [(1.9, 24, 'Setup 1: end of wave 2\n-> ride wave 3', UP, -13), (4.3, 58, 'Setup 2: end of wave 4\n-> ride wave 5', UP, -14),
                          (5.4, 84, 'Setup 3: end of wave 5\n-> trade A down', DN, 10), (7.0, 74, 'Setup 4: end of B\n-> trade C', DN, 13),
                          ]:
    dx = -1.3 if x == 5.4 else (0.6 if x < 8 else 0.3)   # setup 3 box to the upper left so it does not hide the '5' label
    tag(ax, s, (x, y), (x + dx, y + dy), color=col, fs=9.5)
# not one of the four setups: after C the larger trend resumes (zigzag / flat entry guidelines)
tag(ax, 'Note (not one of the 4 setups):\nend of C -> larger trend resumes', (8.2, 44), (8.5, 31), color=MUTED, fs=9.5)
ax.set_xlim(-0.4, 10.2); ax.set_ylim(-5, 100)
save(fig, OUT + 'chart_setups_map.png')

# 8. stop phases
fig, ax = sfig('Schematic · Managing the stop: initial stop, then lessen, eliminate, protect (long in wave 3)'); clean(ax)
P = [(0, 20), (1, 40), (1.6, 30), (2.1, 46), (2.35, 37), (2.9, 56), (3.25, 48), (4.3, 72), (4.9, 62), (6.0, 88)]
legs(ax, P, lw=2.4)
for (x0, y, s_, col) in [(1.6, 28.5, 'Initial stop: below wave 2 low', DN), (2.35, 35.5, 'Lessen: below the first small pullback', GOLD),
                         (2.9, 40, 'Eliminate: entry price (break-even)', BLUE), (3.25, 46.5, 'Protect: below each new pullback', UP),
                         (4.9, 60.5, 'Protect: trail higher', UP)]:
    ax.plot([x0, 6.4], [y, y], color=col, lw=1.3, ls='--'); txt(ax, 6.45, y, s_, col, fs=10, ha='left')
ax.scatter([1.94], [40], s=90, color=GOLD, zorder=9); txt(ax, 1.3, 50, 'entry: break of\nwave-1 high', GOLD, fs=9.5)
labs(ax, [P[0], P[1], P[2]], ['0', '1', '2'], fs=11, off=4.5)
ax.set_xlim(-0.3, 9.4); ax.set_ylim(14, 94)
save(fig, OUT + 'chart_stop_phases.png')
print('ok')
