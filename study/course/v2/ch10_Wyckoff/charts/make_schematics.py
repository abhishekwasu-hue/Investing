"""Own schematic drawings for chapter 10 (accumulation, distribution, re-acc / re-dist, spring types, cycle, trade zones)."""
from wylib import *
import numpy as np

OUT = HERE


def path(pts, n=6, seed=1):
    """Interpolate waypoints with small zig-zag so it reads like price."""
    rng = np.random.default_rng(seed)
    xs, ys = [], []
    for (x0, y0), (x1, y1) in zip(pts[:-1], pts[1:]):
        for k in range(n):
            t = k / n
            xs.append(x0 + (x1 - x0) * t); ys.append(y0 + (y1 - y0) * t + (rng.normal(0, 0.8) if 0 < k < n - 1 else 0))
    xs.append(pts[-1][0]); ys.append(pts[-1][1])
    return np.array(xs), np.array(ys)


def lab(ax, x, y, txt, dy, col=GOLD, fs=9.5, dx=0):
    ax.annotate(txt, (x, y), (x + dx, y + dy), color=col, fontsize=fs, fontweight='bold', ha='center', va='center',
                arrowprops=dict(arrowstyle='-', color=col, lw=0.8, shrinkA=0, shrinkB=3), zorder=9,
                bbox=dict(boxstyle='round,pad=0.22', fc=BG, ec=col, lw=0.8))
    ax.plot([x], [y], 'o', color=col, ms=3.5, zorder=8)


def base(title, vol=True, h=6.2):
    if vol:
        fig, (ax, av) = plt.subplots(2, 1, figsize=(11, h), dpi=170, sharex=True, gridspec_kw=dict(height_ratios=[3.6, 1], hspace=0.03))
        av.set_facecolor(BG); av.set_yticks([]); [s.set_color(GRID) for s in av.spines.values()]
    else:
        fig, ax = plt.subplots(figsize=(11, h), dpi=170); av = None
    fig.patch.set_facecolor(BG); ax.set_facecolor(BG)
    ax.set_title(title, color=TXT, fontsize=12, loc='left', fontweight='bold')
    ax.set_xticks([]); ax.set_yticks([]); [s.set_color(GRID) for s in ax.spines.values()]
    return fig, ax, av


def phases(ax, segs, y0, h):
    for (ph, a, b) in segs:
        ax.add_patch(Rectangle((a, y0), b - a, h, color=BLUE, alpha=0.25, zorder=2))
        ax.plot([a, a], [y0, 200], color=SLATE, lw=0.7, ls=':', zorder=1)
        ax.text((a + b) / 2, y0 + h / 2, 'Phase ' + ph, color=TXT, fontsize=9, fontweight='bold', ha='center', va='center', zorder=9)


def vols(av, xs, spec):
    """spec: list of (x_from, x_to, level) - bars every 1.5 units."""
    rng = np.random.default_rng(3)
    for (a, b, lv) in spec:
        for x in np.arange(a, b, 1.5):
            av.bar(x, lv * (0.75 + 0.5 * rng.random()), width=1.1, color=SLATE, alpha=0.9)
    av.set_ylim(0, 1.25 * max(s[2] for s in spec) * 1.25)
    av.text(0.5, 0.93, 'Volume', transform=av.transAxes, color=SLATE, fontsize=8, va='top')


def accumulation():
    P = [(0, 97), (4, 84), (7, 76), (8.5, 68), (10, 74), (13, 60), (14.5, 52), (20, 76), (24, 64), (26.5, 56), (30, 68), (33, 62),
         (37, 79), (40, 66), (43, 72), (46, 62), (49, 70), (52.5, 51.5), (56, 66), (59, 61), (62, 70), (65, 60), (67.5, 46),
         (70, 58), (72.5, 54), (77, 74), (80, 67), (84, 84), (87.5, 77), (91, 90), (94, 85), (99, 100)]
    xs, ys = path(P, 5, 2)
    fig, ax, av = base('Schematic · Accumulation (with Spring)')
    ax.plot(xs, ys, color=UP, lw=1.8, zorder=4)
    ax.plot([14.5, 99], [76, 76], color=DN, lw=1.3, ls='--'); ax.text(100, 76, 'Creek\n(resistance)', color=DN, fontsize=8.5, va='center', fontweight='bold')
    ax.plot([14.5, 99], [52, 52], color=UP, lw=1.3, ls='--'); ax.text(100, 52, 'Support', color=UP, fontsize=8.5, va='center', fontweight='bold')
    L = [(8.5, 68, 'PS', -9), (14.5, 52, 'SC', -9), (20, 76, 'AR', 9), (26.5, 56, 'ST', -9), (37, 79, 'UA', 8), (52.5, 51.5, 'ST as SOW', -9),
         (67.5, 46, 'Spring', -8), (72.5, 54, 'Test', -9), (77, 74, 'SOS', 9), (80, 67, 'LPS', -9), (84, 84, 'JAC', 8), (87.5, 77, 'BU', -9), (94, 85, 'LPS', -5)]
    for x, y, t, dy in L: lab(ax, x, y, t, dy, GOLD if t not in ('Spring', 'SOS') else '#FFD36E')
    ax.add_patch(matplotlib.patches.Ellipse((67.5, 46), 3, 5, fill=False, ec=GOLD, lw=1.6, zorder=8))
    phases(ax, [('A', 7, 28), ('B', 28, 64), ('C', 64, 74), ('D', 74, 89), ('E', 89, 99.5)], 30, 5)
    ax.set_xlim(-1, 109); ax.set_ylim(29, 106)
    vols(av, xs, [(0, 7, 2.2), (7, 22, 3.6), (22, 30, 2.4), (30, 64, 1.6), (64, 67, 2.0), (67, 75, 1.1), (75, 86, 2.8), (86, 100, 2.0)])
    fig.subplots_adjust(left=0.01, right=0.99, top=0.94, bottom=0.02)
    fig.savefig(OUT + 'chart_acc_schematic.png', facecolor=BG); plt.close(fig)


def distribution():
    P = [(0, 40), (4, 52), (7, 58), (8.5, 66), (10, 60), (13, 74), (14.5, 82), (20, 60), (24, 72), (26.5, 79), (30, 66), (33, 72),
         (37, 56), (40, 68), (43, 62), (47, 83), (50, 68), (53, 74), (56, 64), (59, 70), (62, 63), (66.5, 87), (69.5, 76), (72, 80),
         (76, 58), (79.5, 66), (83.5, 50), (87, 57), (91, 44), (94, 50), (99, 34)]
    xs, ys = path(P, 5, 4)
    fig, ax, av = base('Schematic · Distribution (with UTAD)')
    ax.plot(xs, ys, color=DN, lw=1.8, zorder=4)
    ax.plot([14.5, 99], [82, 82], color=DN, lw=1.3, ls='--'); ax.text(100, 82, 'Resistance', color=DN, fontsize=8.5, va='center', fontweight='bold')
    ax.plot([14.5, 99], [60, 60], color=UP, lw=1.3, ls='--'); ax.text(100, 60, 'Ice\n(support)', color=UP, fontsize=8.5, va='center', fontweight='bold')
    L = [(8.5, 66, 'PSY', 9), (14.5, 82, 'BC', 9), (20, 60, 'AR', -9), (26.5, 79, 'ST', 9), (37, 56, 'mSOW', -9), (47, 83, 'UT', 8),
         (66.5, 87, 'UTAD', 7), (69.5, 76, 'Test', -9), (76, 58, 'SOW', -9), (79.5, 66, 'LPSY', 9), (83.5, 50, 'SOW', -9), (87, 57, 'LPSY', 9)]
    for x, y, t, dy in L: lab(ax, x, y, t, dy)
    ax.add_patch(matplotlib.patches.Ellipse((66.5, 87), 3, 5, fill=False, ec=GOLD, lw=1.6, zorder=8))
    phases(ax, [('A', 7, 28), ('B', 28, 63), ('C', 63, 73), ('D', 73, 89), ('E', 89, 99.5)], 22, 5)
    ax.set_xlim(-1, 109); ax.set_ylim(21, 97)
    vols(av, xs, [(0, 7, 2.0), (7, 22, 3.5), (22, 63, 2.6), (63, 70, 3.0), (70, 74, 1.8), (74, 86, 3.0), (86, 100, 2.4)])
    fig.subplots_adjust(left=0.01, right=0.99, top=0.94, bottom=0.02)
    fig.savefig(OUT + 'chart_dist_schematic.png', facecolor=BG); plt.close(fig)


def reacc_redist():
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(11, 6.2), dpi=170)
    fig.patch.set_facecolor(BG)
    fig.suptitle('Schematic · Reaccumulation (pause in an uptrend) and Redistribution (pause in a downtrend)', color=TXT, fontsize=12, x=0.01, ha='left', fontweight='bold')
    P1 = [(0, 20), (10, 45), (15, 60), (18, 52), (22, 66), (26, 54), (30, 64), (34, 56), (38, 63), (41, 50), (44, 58), (48, 70), (51, 64), (56, 80), (60, 76), (66, 92)]
    P2 = [(0, 92), (10, 66), (15, 52), (18, 60), (22, 46), (26, 58), (30, 48), (34, 56), (38, 49), (41, 61), (44, 53), (48, 41), (51, 47), (56, 31), (60, 36), (66, 20)]
    for ax, P, col, t, lv, L in [(a1, P1, UP, 'Reaccumulation', (66, 50), [(15, 60, 'BC/PSY', 7), (18, 52, 'AR', -7), (22, 66, 'ST', 7), (41, 50, 'Spring', -7), (44, 58, 'Test', -7), (48, 70, 'SOS', 7), (51, 64, 'LPS / BU', -7)]),
                                 (a2, P2, DN, 'Redistribution', (60, 46), [(15, 52, 'SC/PS', -7), (18, 60, 'AR', 7), (22, 46, 'ST', -7), (41, 61, 'UTAD', 7), (44, 53, 'Test', 7), (48, 41, 'SOW', -7), (51, 47, 'LPSY', 7)])]:
        ax.set_facecolor(BG); ax.set_xticks([]); ax.set_yticks([]); [s.set_color(GRID) for s in ax.spines.values()]
        xs, ys = path(P, 5, 7); ax.plot(xs, ys, color=col, lw=1.8)
        ax.add_patch(Rectangle((14, min(lv)), 32, max(lv) - min(lv), color=BLUE, alpha=0.13))
        ax.plot([14, 46], [lv[0], lv[0]], color=DN, ls='--', lw=1.1); ax.plot([14, 46], [lv[1], lv[1]], color=UP, ls='--', lw=1.1)
        for x, y, tt, dy in L: lab(ax, x, y, tt, dy, fs=9)
        ax.text(30, 8 if col == UP else 102, t, color=col, fontsize=13, fontweight='bold', ha='center')
        ax.text(30, 2 if col == UP else 96, 'trend → range → same trend continues', color=TXT, fontsize=9, ha='center')
        ax.set_xlim(-2, 68); ax.set_ylim(-2, 106)
    fig.subplots_adjust(left=0.01, right=0.99, top=0.91, bottom=0.02, wspace=0.04)
    fig.savefig(OUT + 'chart_reacc_redist.png', facecolor=BG); plt.close(fig)


def mini_candles(ax, bars, x0=0):
    for i, (o, h, l, c) in enumerate(bars):
        col = UP if c >= o else DN; x = x0 + i
        ax.plot([x, x], [l, h], color=col, lw=1.3)
        ax.add_patch(Rectangle((x - 0.32, min(o, c)), 0.64, max(abs(c - o), 0.15), color=col))


def spring_types():
    fig = plt.figure(figsize=(11, 6.2), dpi=170); fig.patch.set_facecolor(BG)
    fig.suptitle('Schematic · Three kinds of Spring (by how much supply shows up on the break)', color=TXT, fontsize=12, x=0.01, ha='left', fontweight='bold')
    pre = [(56, 57, 53.5, 54.5), (54.5, 56, 53.8, 55.5), (55.5, 56.5, 54, 54.6), (54.6, 55.5, 53.6, 55)]
    specs = [('#1 Terminal shakeout', [(55, 55.4, 47, 47.6), (47.6, 50.5, 46.5, 50), (50, 53, 49.5, 52.6), (52.6, 54.2, 51.6, 52.4), (52.4, 56.5, 52.2, 56.2)],
              [1, 1, 1.1, 0.9, 3.2, 2.4, 1.5, 0.9, 1.8], 'Deep break, very high volume.\nNeeds strong demand and a test.'),
             ('#2 Moderate spring', [(55, 55.2, 50.5, 51), (51, 53.6, 50.6, 53.4), (53.4, 54.2, 52.2, 52.6), (52.6, 53.4, 51.8, 53), (53, 56.4, 52.8, 56.1)],
              [1, 1, 1.1, 0.9, 2.0, 1.6, 1.0, 0.8, 1.6], 'Moderate break, higher volume.\nExpect one or more tests.'),
             ('#3 Shallow spring', [(54.8, 55, 52.7, 53.1), (53.1, 54.6, 53, 54.4), (54.4, 55.4, 54, 55.2), (55.2, 56.4, 55, 56.2), (56.2, 57.2, 56, 57)],
              [1, 1, 1.1, 0.9, 0.6, 0.8, 1.0, 1.1, 1.3], 'Slight break, LOW volume:\nno supply left. Strongest.')]
    for k, (t, br, vv, note) in enumerate(specs):
        ax = fig.add_axes([0.01 + k * 0.33, 0.30, 0.31, 0.58]); av = fig.add_axes([0.01 + k * 0.33, 0.08, 0.31, 0.2])
        for A in (ax, av): A.set_facecolor(BG); A.set_xticks([]); A.set_yticks([]); [s.set_color(GRID) for s in A.spines.values()]
        bars = pre + br; mini_candles(ax, bars)
        ax.plot([-0.5, 9.5], [53.5, 53.5], color=UP, ls='--', lw=1.2); ax.text(-0.3, 53.0, 'range low', color=UP, fontsize=8.5, va='top')
        lowi = 4; ax.add_patch(matplotlib.patches.Ellipse((lowi, br[0][2]), 1.3, 1.6, fill=False, ec=GOLD, lw=1.6))
        ax.set_xlim(-1, 10); ax.set_ylim(45.5, 59)
        ax.text(4.5, 58.3, t, color=GOLD, fontsize=11, fontweight='bold', ha='center', va='center')
        av.bar(range(9), vv, color=[UP if c >= o else DN for (o, h, l, c) in bars], width=0.64); av.set_ylim(0, 3.6); av.set_xlim(-1, 10)
        av.text(0.02, 0.9, 'Volume', transform=av.transAxes, color=SLATE, fontsize=8, va='top')
        fig.text(0.01 + k * 0.33 + 0.155, 0.035, note, color=TXT, fontsize=9.5, ha='center', va='center')
    fig.savefig(OUT + 'chart_spring_types.png', facecolor=BG); plt.close(fig)


def cycle():
    P = [(0, 30), (4, 24), (8, 30), (12, 22), (16, 31), (20, 25), (24, 33), (34, 60), (38, 55), (46, 78), (50, 76), (54, 84),
         (58, 76), (62, 85), (66, 77), (70, 82), (80, 52), (84, 57), (94, 26), (100, 30)]
    xs, ys = path(P, 6, 9)
    fig, ax, _ = base('Schematic · The market cycle: four stages', vol=False)
    for (a, b, c, t, y) in [(0, 24, BLUE, 'Accumulation\n(range)', 8), (24, 50, UP, 'Markup\n(uptrend)', 8), (50, 72, GOLD, 'Distribution\n(range)', 8), (72, 100, DN, 'Markdown\n(downtrend)', 8)]:
        ax.add_patch(Rectangle((a, 0), b - a, 100, color=c, alpha=0.10))
        ax.text((a + b) / 2, y, t, color=c if c != BLUE else '#8FB0FF', fontsize=13, fontweight='bold', ha='center', va='center')
    ax.plot(xs, ys, color=TXT, lw=2)
    ax.text(41, 45, 'Reaccumulation\n(pause)', color=UP, fontsize=9.5, ha='center', fontweight='bold')
    ax.annotate('', (37, 55), (41, 50), arrowprops=dict(arrowstyle='->', color=UP))
    ax.text(85, 70, 'Redistribution\n(pause)', color=DN, fontsize=9.5, ha='center', fontweight='bold')
    ax.annotate('', (83, 57), (85, 66), arrowprops=dict(arrowstyle='->', color=DN))
    ax.text(12, 92, 'Strong hands buy\nfrom weak hands', color=TXT, fontsize=10, ha='center')
    ax.text(61, 96, 'Strong hands sell\nto weak hands', color=TXT, fontsize=10, ha='center', va='top')
    ax.set_xlim(0, 100); ax.set_ylim(0, 100)
    fig.subplots_adjust(left=0.01, right=0.99, top=0.94, bottom=0.02)
    fig.savefig(OUT + 'chart_cycle.png', facecolor=BG); plt.close(fig)


def trade_zones():
    P = [(0, 97), (4, 84), (8.5, 68), (10, 74), (14.5, 52), (20, 76), (26.5, 56), (30, 68), (37, 79), (43, 64), (49, 70),
         (52.5, 54), (58, 68), (62, 61), (67.5, 46), (70, 58), (72.5, 54), (77, 74), (80, 67), (84, 84), (87.5, 77), (91, 90), (94, 85), (99, 100)]
    xs, ys = path(P, 5, 2)
    fig, ax, _ = base('Schematic · Where a Wyckoff trader looks for entries (long side)', vol=False)
    ax.plot(xs, ys, color=UP, lw=1.8, zorder=4)
    ax.plot([14.5, 99], [76, 76], color=DN, lw=1.2, ls='--'); ax.plot([14.5, 99], [52, 52], color=UP, lw=1.2, ls='--')
    ax.text(100, 76, 'Creek', color=DN, fontsize=9, va='center', fontweight='bold'); ax.text(100, 52, 'Support', color=UP, fontsize=9, va='center', fontweight='bold')
    zones = [(64, 75, '1', GOLD), (75, 89, '2', '#8FB0FF'), (89, 99.5, '3', UP)]
    for a, b, t, c in zones:
        ax.add_patch(Rectangle((a, 38), b - a, 70, color=c, alpha=0.12))
        ax.text((a + b) / 2, 102, t, color=c, fontsize=16, fontweight='bold', ha='center', va='center')
    ax.add_patch(Rectangle((7, 38), 57, 70, color=SLATE, alpha=0.08))
    ax.text(35.5, 102, 'Phase A-B: no new trades (old trend stopping, cause being built)', color=SLATE, fontsize=9.5, fontweight='bold', ha='center', va='center')
    for xx, t, c in [(17, '1  Phase C: Spring or its test\nbest reward, least proof', GOLD), (50, '2  Phase D: SOS bar, LPS, BU\nmore proof, less room', '#8FB0FF'),
                     (83, '3  Phase E: pullbacks in the trend\nmost proof, least room', UP)]:
        ax.text(xx, 30, t, color=c, fontsize=10, fontweight='bold', ha='center', va='center')
    for x, y, t, dy in [(67.5, 46, 'Spring', -6), (72.5, 54, 'Test', -7), (77, 74, 'SOS', 7), (80, 67, 'LPS', -7), (87.5, 77, 'BU', -7), (94, 85, 'LPS', -7)]:
        lab(ax, x, y, t, dy)
    ax.plot([66, 74.5], [44.5, 44.5], color=DN, lw=1.6); ax.text(65.5, 44.5, 'stop below Spring low', color=DN, fontsize=8.5, ha='right', va='center')
    ax.plot([85.5, 89.5], [73.5, 73.5], color=DN, lw=1.6); ax.text(90, 71.5, 'stop below Creek', color=DN, fontsize=8.5, ha='left', va='center')
    ax.set_xlim(-1, 107); ax.set_ylim(22, 107)
    fig.subplots_adjust(left=0.01, right=0.99, top=0.94, bottom=0.02)
    fig.savefig(OUT + 'chart_trade_zones.png', facecolor=BG); plt.close(fig)


def laws():
    fig = plt.figure(figsize=(11, 6.2), dpi=170); fig.patch.set_facecolor(BG)
    fig.suptitle('Schematic · The three Wyckoff laws', color=TXT, fontsize=12, x=0.01, ha='left', fontweight='bold')
    titles = ['1  Supply & Demand', '2  Cause & Effect', '3  Effort vs Result']
    for k in range(3):
        ax = fig.add_axes([0.02 + k * 0.33, 0.12, 0.30, 0.72]); ax.set_facecolor(BG); ax.set_xticks([]); ax.set_yticks([])
        [s.set_color(GRID) for s in ax.spines.values()]; ax.set_xlim(0, 10); ax.set_ylim(0, 10)
        ax.text(5, 9.3, titles[k], color=GOLD, fontsize=12, fontweight='bold', ha='center')
        if k == 0:
            ax.add_patch(Rectangle((1.5, 2), 2.5, 5.5, color=UP, alpha=0.8)); ax.add_patch(Rectangle((6, 2), 2.5, 3, color=DN, alpha=0.8))
            ax.text(2.75, 1.4, 'Demand', color=UP, ha='center', fontsize=10, fontweight='bold'); ax.text(7.25, 1.4, 'Supply', color=DN, ha='center', fontsize=10, fontweight='bold')
            ax.text(5, 8.2, 'Demand > Supply → price up', color=TXT, ha='center', fontsize=9.5)
        if k == 1:
            xs, ys = path([(0.5, 3), (1.2, 4), (1.9, 3.1), (2.6, 4.1), (3.3, 3), (4, 4), (4.6, 3.3), (5.2, 4.2), (9.3, 8)], 4, 5)
            ax.plot(xs, ys, color=UP, lw=1.8); ax.add_patch(Rectangle((0.5, 2.7), 4.8, 1.8, color=BLUE, alpha=0.2))
            ax.text(2.9, 2.1, 'Cause (range)', color='#8FB0FF', ha='center', fontsize=10, fontweight='bold')
            ax.text(8.4, 5.0, 'Effect\n(trend)', color=UP, ha='center', fontsize=10, fontweight='bold')
            ax.text(5, 8.2, 'Bigger range → bigger move', color=TXT, ha='center', fontsize=9.5)
        if k == 2:
            mini_candles(ax, [(3, 6.2, 2.8, 6), (6.2, 6.8, 5.6, 6.0)], 2.2)
            ax.bar([2.2, 3.2], [1.4, 0.6], bottom=0.6, color=SLATE, width=0.6)
            ax.text(2.7, 0.2, 'Harmony', color=UP, ha='center', fontsize=9.5, fontweight='bold')
            mini_candles(ax, [(5, 5.6, 4.6, 5.3)], 7.0); ax.bar([7.0], [2.0], bottom=0.6, color=SLATE, width=0.6)
            ax.text(7.0, 0.2, 'Divergence', color=DN, ha='center', fontsize=9.5, fontweight='bold')
            ax.text(5, 8.2, 'Volume (effort) must match\nthe price move (result)', color=TXT, ha='center', fontsize=9.5, va='center')
    fig.savefig(OUT + 'chart_laws.png', facecolor=BG); plt.close(fig)


if __name__ == '__main__':
    accumulation(); distribution(); reacc_redist(); spring_types(); cycle(); trade_zones(); laws()
