# Ch12 gallery: rule-valid impulse counts (one possible count each) + counts that failed (price broke a rule).
from ewlib import *
import json
OUT = '/home/claude/trade-data/research/course/v2/ch12_Elliott_Basics/charts/gallery/'
TFM = {'W': 'Weekly', 'D': 'Daily', '1H': '1 Hour', '15M': '15 Min'}
TFMR = {'W': 'साप्ताहिक', 'D': 'दैनिक', '1H': '1 तास', '15M': '15 मिनिट'}

def pv_at(sym, tf, deg, j, n):
    return zigzag(load(sym, tf), degree=deg)[j:j + n]

def box(ax, x, y, s, col=GOLD, fs=10, ha='left', va='top'):
    ax.text(x, y, s, color=TXT, fontsize=fs, fontweight='bold', ha=ha, va=va, zorder=12, linespacing=1.45,
            bbox=dict(boxstyle='round,pad=0.45', fc=BG, ec=col, lw=1.0))

# v2: examples are FOUND by scanning the swings2 D1 / D2 pivots (no hand-picked dates, no ATR multiples).
def _scan():
    val, bad = {}, {}
    for sym in ('NIFTY', 'BANKNIFTY'):
        for tf in ('W', 'D', '1H', '15M'):
            for deg in DEG:
                pv = zigzag(load(sym, tf), degree=deg)[:-1]
                for j in range(len(pv) - 4):
                    P = pv[j:j + 6]
                    if len(P) == 6:
                        r = impulse_check(P)
                        if r['valid'] and r['new5']:
                            val.setdefault((sym, tf), []).append((sym, tf, deg, j))
                    Q = pv[j:j + 5]; sg = 1 if Q[0][2] == 'L' else -1; q = [x[1] * sg for x in Q]
                    if q[2] > q[0] and q[3] > q[1] and (q[3] - q[2]) >= (q[1] - q[0]) and q[4] <= q[1]:
                        bad.setdefault((sym, tf), []).append((sym, tf, deg, j))
    pick = lambda d, m: [x for k in sorted(d) for x in d[k][::max(1, len(d[k]) // m)][:m]]
    seenv = set(); V = []
    for x in pick(val, 2):
        key = tuple(p[0] for p in pv_at(*x, 6))
        if key not in seenv: seenv.add(key); V.append(x)
    F = []
    for x in pick(bad, 1):
        key = tuple(p[0] for p in pv_at(*x, 5))
        if key not in seenv: seenv.add(key); F.append(x)
    return V, F
VALID, FAILED = _scan()
MF = []
for n, (sym, tf, deg, j0) in enumerate(VALID):
    P = pv_at(sym, tf, deg, j0, 6); r = impulse_check(P); assert r['valid'] and r['new5'], (sym, tf, d0)
    df = load(sym, tf); span = P[5][0] - P[0][0]
    a = max(0, P[0][0] - max(6, span // 6)); b = min(len(df), P[5][0] + max(8, span // 4))
    dirn = 'up' if r['up'] else 'down'
    title = f'{sym} · {TFM[tf]} · Impulse {dirn}: one possible count'
    fig, ax, d, yr = wave_chart(sym, tf, a, b, P, ['0', '1', '2', '3', '4', '5'], title, '', margin_frac=0.05)
    yl = ax.get_ylim()
    txtb = f"W2 = {r['r2']*100:.0f}% of W1\nW3 = {r['x3']:.2f} x W1\nW4 = {r['r4']*100:.0f}% of W3\nRules 1-2-3: OK"
    # place the box in the emptier top corner
    bx, by, bha, bva = free_corner(ax, d, [(p[0] - a, p[1]) for p in P])
    box(ax, bx, by, txtb, ha=bha, va=bva)
    fn = f"IMP_{tf}_{'up' if r['up'] else 'dn'}_{str(df.index[P[0][0]])[:10].replace('-', '')}_{n}.png"
    fig.savefig(OUT + fn, facecolor=BG); plt.close(fig)
    cap = (f"{sym} · {TFMR[tf]} · {'तेजीचा' if r['up'] else 'मंदीचा'} 5-वेव्ह काउंट: वेव्ह 2 = वेव्ह 1 च्या {r['r2']*100:.0f}%, "
           f"वेव्ह 3 = {r['x3']:.2f} x वेव्ह 1, वेव्ह 4 = {r['r4']*100:.0f}% (एक संभाव्य काउंट; स्विंग डिग्री D{deg})")
    MF.append(dict(file=fn, label='Impulse ↑' if r['up'] else 'Impulse ↓', tf=TFM[tf], date=str(df.index[P[0][0]])[:16], outcome='held',
                   badge_mr='नियम पाळले (Valid)', caption_mr=cap, pivots=[str(df.index[p[0]])[:16] for p in P], prices=[round(p[1], 1) for p in P],
                   r2=round(r['r2'], 3), x3=round(r['x3'], 3), r4=round(r['r4'], 3), degree=deg, sym=sym))
for n, (sym, tf, deg, j0) in enumerate(FAILED):
    P = pv_at(sym, tf, deg, j0, 5); df = load(sym, tf); up = P[0][2] == 'L'
    brk = next(i for i in range(P[3][0] + 1, len(df)) if (df.low.values[i] < P[1][1] if up else df.high.values[i] > P[1][1]))
    span = P[4][0] - P[0][0]
    a = max(0, P[0][0] - max(6, span // 6)); b = min(len(df), max(P[4][0], brk) + max(6, span // 5))
    title = f"{sym} · {TFM[tf]} · Failed count: 'wave 4' entered wave-1 territory"
    fig, ax, d, yr = wave_chart(sym, tf, a, b, P[:4], ['0', '1', '2', '3'], title, '', margin_frac=0.05)
    nb = len(d)
    ax.plot([P[3][0] - a, P[4][0] - a], [P[3][1], P[4][1]], color=DN, lw=1.4, ls=(0, (4, 3)), zorder=6)
    ax.plot([P[1][0] - a, nb - 1], [P[1][1]] * 2, color=DN, ls='--', lw=1.3)
    yb = df.low.values[brk] if up else df.high.values[brk]
    ax.add_patch(matplotlib.patches.Ellipse((brk - a, yb), nb * 0.035, yr * 0.06, fill=False, ec=GOLD, lw=2, zorder=12))
    yl = ax.get_ylim()
    bx, by, bha, bva = free_corner(ax, d, [(p[0] - a, p[1]) for p in P] + [(brk - a, yb)])
    box(ax, bx, by,
        f"Wave-1 {'top' if up else 'low'} {fmt(P[1][1])}\nPrice crossed it -> rule 3 broken\nThe 1-2-3 count was wrong",
        col=DN, ha=bha, va=bva)
    fn = f"FAIL_{tf}_{str(df.index[P[0][0]])[:10].replace('-', '')}_{n}.png"
    fig.savefig(OUT + fn, facecolor=BG); plt.close(fig)
    cap = (f"{sym} · {TFMR[tf]} · 0-1-2-3 {'तेजीचा' if up else 'मंदीचा'} काउंट दिसत होता, पण भाव वेव्ह 1 च्या क्षेत्रात "
           f"({fmt(P[1][1])}) घुसला: नियम 3 मोडला, काउंट रद्द, पुन्हा मोजा (स्विंग डिग्री D{deg})")
    MF.append(dict(file=fn, label='Failed count', tf=TFM[tf], date=str(df.index[P[0][0]])[:16], outcome='failed', badge_mr='काउंट रद्द (Invalid)',
                   caption_mr=cap, pivots=[str(df.index[p[0]])[:16] for p in P], prices=[round(p[1], 1) for p in P], break_bar=str(df.index[brk])[:16], degree=deg, sym=sym))
json.dump(MF, open(OUT + 'manifest.json', 'w'), indent=1, ensure_ascii=False)
print(len(MF))
