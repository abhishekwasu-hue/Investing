# Ch13 gallery: corrective patterns and diagonals on NIFTY / BANKNIFTY with a detector-defined outcome.
#  zigzag / double zigzag / flat: "held" = price broke B (in the new direction) before breaking C, then reached the start (0)
#                                  before C; "failed" = C broke first.
#  triangle: "held" = close beyond D in the trend direction before a close beyond E.
#  diagonal: "held" = price returned to the diagonal origin before trading beyond wave 5.
import sys; sys.path.insert(0, '/home/claude/trade-data/research/course/v2/ch13_Elliott_Advanced/charts')
from detect13 import *
from ewlib import free_corner
import json
OUT = '/home/claude/trade-data/research/course/v2/ch13_Elliott_Advanced/charts/gallery/'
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

# v2: candidates are FOUND on the swings2 D0 / D1 / D2 pivots by the stored rules; outcome = the book's target vs the book's stop.
NEED = {'Zigzag': 6, 'Double zigzag': 2, 'Flat': 3, 'Triangle': 4, 'Diagonal': 4}
def _scan():
    cand = {k: [] for k in NEED}; seen = set()
    for sym in ('NIFTY', 'BANKNIFTY'):
        for tf in ('W', 'D', '1H', '15M'):
            df = load(sym, tf)
            for deg in (1, 2, 0):
                pv = zigzag(df, degree=deg)[:-1]
                for j in range(1, len(pv)):
                    for kind, n in (('Zigzag', 4), ('Flat', 4), ('Double zigzag', 8), ('Triangle', 7), ('Diagonal', 6)):
                        P = pv[j:j + n]
                        if len(P) < n: continue
                        key = (sym, tf, kind) + tuple(p[0] for p in P)
                        if key in seen: continue
                        prev = pv[j - 1]
                        if kind in ('Zigzag', 'Flat', 'Double zigzag'):
                            if kind != 'Double zigzag' and abs(P[0][1] - prev[1]) <= abs(P[-1][1] - P[0][1]): continue   # corrects a larger prior leg
                            r = {'Zigzag': zz_rules, 'Flat': flat_abc, 'Double zigzag': dzz_rules}[kind](P)
                            if not r: continue
                            t = corr_trade(df, prev, P[-4:] if n == 8 else P, deg) if n == 4 else corr_trade(df, prev, [P[0], P[5], P[6], P[7]], deg)
                            if n == 8: t['tgt'] = P[7][1] + t['s'] * abs(P[0][1] - prev[1])
                            out = t['result']
                        elif kind == 'Triangle':
                            r = tri_rules(P)
                            if not r: continue
                            t = tri_trade(df, P, r['s']); out = t['result']
                        else:
                            r = diagonal(P)
                            if not r: continue
                            o, io = diag_outcome(df, P); t = dict(result=o, io=io); out = o
                        if out in ('held', 'failed', 'noentry'):
                            seen.add(key); cand[kind].append((sym, tf, deg, j, out, r, t))
    pick = {}
    for kind, m in NEED.items():
        cs = cand[kind]; outs = ['held', 'failed', 'noentry']; got = []; used = set(); days = set()
        day = lambda x: (x[0], str(load(x[0], x[1]).index[zigzag(load(x[0], x[1]), degree=x[2])[:-1][x[3]][0]])[:10])
        k = 0
        while len(got) < m and k < 50:
            want = outs[k % (3 if kind in ('Zigzag', 'Flat') else 2)]
            for x in cs:
                if x[4] == want and (x[0], x[1]) not in used and x not in got and day(x) not in days: got.append(x); used.add((x[0], x[1])); days.add(day(x)); break
            else:
                for x in cs:
                    if x[4] == want and x not in got and day(x) not in days: got.append(x); days.add(day(x)); break
            k += 1
        for x in cs:   # top up with any other distinct case when one outcome has too few
            if len(got) >= m: break
            if x not in got and day(x) not in days: got.append(x); days.add(day(x))
        pick[kind] = got[:m]
    return pick
PICK = _scan()
MF = []
n = 0
for kind in NEED:
  for (sym, tf, deg, j, out, r, t) in PICK[kind]:
    df = load(sym, tf); nP = {'Zigzag': 4, 'Flat': 4, 'Double zigzag': 8, 'Triangle': 7, 'Diagonal': 6}[kind]
    P = zigzag(df, degree=deg)[:-1][j:j + nP]
    labels = {'Zigzag': ['0', 'A', 'B', 'C'], 'Flat': ['0', 'A', 'B', 'C'], 'Double zigzag': ['0', 'a', 'b', 'W', 'X', 'a', 'b', 'Y'],
              'Triangle': ['', '0', 'A', 'B', 'C', 'D', 'E'], 'Diagonal': ['0', '1', '2', '3', '4', '5']}[kind]
    io = t.get('io'); ent = t.get('ent')
    span = P[-1][0] - P[0][0]
    endx = max(io or P[-1][0], P[-1][0])
    a = max(0, P[0][0] - max(5, span // 5)); b = min(len(df), endx + max(8, span // 4))
    sub = kind + (f" ({r['kind']})" if kind == 'Flat' else '')
    title = f"{sym} · {TFM[tf]} · {sub}: one possible count"
    ex = [t['tgt']] if 'tgt' in t else []
    fig, ax, d, yr = wave_chart(sym, tf, a, b, P, labels, title, '', margin_frac=0.22 if ex else 0.06, extra_y=ex)
    nb = len(d)
    if kind in ('Triangle', 'Diagonal'):
        prs = [(P[2], P[4]), (P[3], P[5])] if kind == 'Triangle' else [(P[1], P[3]), (P[2], P[4])]
        for (p, q) in prs:
            xs = [p[0] - 1, P[-1][0] + 4]; ax.plot([x - a for x in xs], [line_at(p, q, x) for x in xs], color=MUTED, ls='--', lw=1.1)
    if 'tgt' in t:
        x0 = P[-1][0] - a
        for y, col, lab_ in ((t['trig'], GOLD, 'Entry trigger'), (t['stop'], DN, 'Stop'), (t['tgt'], UP, 'Book target')):
            ax.plot([x0, nb + 0.5], [y, y], color=col, ls='--', lw=1.1, zorder=2)
            ax.text(nb + 0.8, y, f'{lab_} {fmt(y)}', color=TXT, fontsize=9, fontweight='bold', ha='left', va='center', zorder=11,
                    bbox=dict(boxstyle='round,pad=0.22', fc=BG, ec=col, lw=0.9))
    if io is not None and a <= io < b:
        yo = df.close.values[io]
        ax.add_patch(matplotlib.patches.Ellipse((io - a, yo), nb * 0.03, yr * 0.055, fill=False, ec=UP if out == 'held' else DN, lw=2, zorder=12))
    if kind == 'Zigzag': info = f"B = {r['rb']*100:.0f}% of A\nC = {r['rc']:.2f} x A"
    elif kind == 'Flat': info = f"{r['kind'].capitalize()} flat\nB = {r['rb']*100:.0f}% of A\nC = {r['rc']:.2f} x A"
    elif kind == 'Double zigzag': info = f"X = {r['x']*100:.0f}% of W\nY = {r['y']:.2f} x W"
    elif kind == 'Triangle': info = f"Each leg inside the last\nthrust width {fmt(t['width'])}"
    else: info = 'Wedge: 4 overlaps 1\n' + ('back to origin' if out == 'held' else 'new extreme: idea wrong')
    ok = '' if kind == 'Diagonal' else {'held': 'Book target reached', 'failed': 'Book stop hit first', 'noentry': 'Stop level traded before entry'}[out]
    lpts = [(nb + 2, y) for y in ((t['trig'], t['stop'], t['tgt']) if 'tgt' in t else ())] + [(nb + 6, y) for y in ((t['trig'], t['stop'], t['tgt']) if 'tgt' in t else ())]
    bx, by, bha, bva = free_corner(ax, d, [(p[0] - a, p[1]) for p in P] + lpts)
    box(ax, bx, by, info + ('\n' + ok if ok else ''), col=UP if out == 'held' else DN, ha=bha, va=bva)
    fn = f"{kind.replace(' ', '')}_{tf}_{str(df.index[P[0][0]])[:10].replace('-', '')}_{n}.png"
    fig.savefig(OUT + fn, facecolor=BG); plt.close(fig)
    mr = {'Zigzag': 'झिगझॅग', 'Flat': 'फ्लॅट', 'Double zigzag': 'डबल झिगझॅग', 'Triangle': 'त्रिकोण', 'Diagonal': 'डायगोनल'}[kind]
    if kind in ('Zigzag', 'Flat', 'Double zigzag'):
        trg = 'C मधील [iv]' if t.get('trig_kind') == 'iv' else 'B'
        res_mr = {'held': f'पुस्तकाची एंट्री ({trg} तुटला) नंतर पुढचे प्रोजेक्टेड क्षेत्र गाठले', 'failed': f'पुस्तकाची एंट्री ({trg} तुटला) नंतर C चे टोक तुटले: स्टॉप',
                  'noentry': 'एंट्रीआधीच C चे टोक तुटले: करेक्शन संपले नव्हते, ट्रेड नाही'}[out]
    elif kind == 'Triangle':
        res_mr = {'held': 'D तुटल्यावर E पासून रुंदीएवढा धक्का आला', 'failed': 'D तुटल्यावर E चे टोक तुटले: स्टॉप', 'noentry': 'D तुटण्याआधी E चे टोक तुटले: ट्रेड नाही'}[out]
    else:
        res_mr = 'भाव डायगोनलच्या सुरुवातीपर्यंत परत गेला' if out == 'held' else 'वेव्ह 5 पलीकडे नवीन टोक: कल्पना चुकीची'
    cap = f"{sym} · {TFMR[tf]} · {mr}: {res_mr} (एक संभाव्य काउंट; स्विंग D{deg})"
    MF.append(dict(file=fn, label=kind, tf=TFM[tf], date=str(df.index[P[0][0]])[:16], outcome='held' if out == 'held' else 'failed', result=out,
                   badge_mr={'held': 'टार्गेट गाठले (Target)', 'failed': 'स्टॉप लागला (Stop)', 'noentry': 'ट्रेड नाही (No entry)'}[out] if kind != 'Diagonal'
                   else ('रचना चालली (Played out)' if out == 'held' else 'अपयशी (Failed)'), caption_mr=cap, degree=deg, sym=sym,
                   pivots=[str(df.index[p[0]])[:16] for p in P], prices=[round(p[1], 1) for p in P], outcome_bar=str(df.index[io])[:16] if io is not None else None))
    n += 1
json.dump(MF, open(OUT + 'manifest.json', 'w'), indent=1, ensure_ascii=False)
from collections import Counter
print(len(MF), Counter((m['label'], m['outcome']) for m in MF))
