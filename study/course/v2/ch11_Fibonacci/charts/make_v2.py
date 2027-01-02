"""Ch11 v2 charts. Swings: confirmed pivots (zigzag swing scale = chart setting) of an impulse that BROKE STRUCTURE (B beyond the
previous same-side swing) and is at least 4 MR long (KB K7, T2C F.3). Depth labels = K7 regime words [Abhi]. 'Near a Fib level'
= within +-0.25 MR of the level (owner default 9). Area mark (T2C F.3): a Fib level counts only where it lands inside a resting
swing candle's own wick-to-body band (a liquidity extreme not traded through before B). Trade chart = the books' plan: structure
break confirmation (FD-B), stop beyond A (IEW §2), extension targets (FD-A) and B. Writes swings.json + facts_v2.json.
Run: python3 make_v2.py"""
import sys, json
sys.path.insert(0, '/home/claude/trade-data/research/course/v2/ch11_Fibonacci/charts')
sys.path.insert(0, '/home/claude/trade-data/research/course/v2/lib')
from fiblib import *
from b_rules import MR
import scan_swings as SS

K = SS.K
RATIOS = (0.382, 0.5, 0.618, 0.786)
FACTS = {}


def regime(dp):
    """KB K7 depth regime [Abhi]."""
    if dp <= 0.382: return 'strong'
    if dp < 0.5: return 'between'          # 38.2-50 %: K7 names no regime here
    if dp <= 0.618: return 'normal'
    if dp <= 0.80: return 'deep'
    if dp <= 1.0: return 'weak'
    return 'not_pullback'


def resting_bands(d, z, j, up):
    """Wick-to-body bands of earlier confirmed swing candles on the pullback side, not traded through before B (z[j+1])."""
    ib = z[j + 1][0]; o, h, l, c = d.open.values, d.high.values, d.low.values, d.close.values; out = []
    for (i, p, t) in z[:j + 1]:
        if t != ('L' if up else 'H'): continue
        if up:
            if l[i + 1:ib + 1].min() < p if i + 1 <= ib else False: continue
            out.append((p, min(o[i], c[i])))
        else:
            if h[i + 1:ib + 1].max() > p if i + 1 <= ib else False: continue
            out.append((max(o[i], c[i]), p))
    return out


def scan_v2(sym, tf, f):
    d = load_csv(f); z = zigzag(d, K)[:-1]          # the last pivot is not confirmed yet
    base = SS.scan(sym, tf, f, K)
    out = []
    for j, x in enumerate(base):
        if j + 2 >= len(z): break
        (ia, a, ta), (ib, b, tb) = z[j], z[j + 1]
        prev = [p for p in z[:j + 1] if p[2] == tb]
        bos = bool(prev) and ((b > prev[-1][1]) if tb == 'H' else (b < prev[-1][1]))
        mr = MR(d, ib); big = abs(b - a) >= 4 * mr
        up = b > a
        lv = {r: b - (b - a) * r for r in RATIOS}
        bands = resting_bands(d, z, j, up)
        area = {r: any(lo <= y <= hi for lo, hi in bands) for r, y in lv.items()}
        mrc = MR(d, x['ic'])
        near = [r for r, y in lv.items() if abs(x['c'] - y) <= 0.25 * mrc]
        x.update(valid=bool(bos and big), bos=bos, big=bool(big), mr=round(mr, 1), regime=regime(x['depth']), area={str(k): v for k, v in area.items()},
                 near=[str(r) for r in near], tol=round(0.25 * mrc, 1))
        out.append(x)
    return out


ALL = []
for s in SS.SETS: ALL += scan_v2(*s)
json.dump(ALL, open(HERE + 'swings.json', 'w'), indent=0)
import fibchart as FC                     # loads the new swings.json
FC.SW = ALL
V = [x for x in ALL if x['valid']]
OUT = HERE


def depth_stats():
    dep = np.array([x['depth'] for x in V]); inside = [x for x in V if x['depth'] < 1]
    near = np.mean([len(x['near']) > 0 for x in inside])
    rng = np.random.default_rng(0); sims = []
    for _ in range(2000):
        L = np.sort(rng.uniform(0.3, 0.95, 4))
        if np.min(np.diff(L)) < 0.06: continue
        hit = []
        for x in inside:
            sw = abs(x['b'] - x['a']); hit.append(any(abs(x['depth'] - l_) * sw <= x['tol'] for l_ in L))
        sims.append(np.mean(hit))
    edges = [0, 0.382, 0.5, 0.618, 0.80, 1.0, 99]
    sh = np.histogram(dep, edges)[0] / len(dep) * 100
    fig, ax = figax(f'NIFTY + BANKNIFTY (W, D, 1H, 15M, 5M) · {len(dep)} pullbacks after impulses that broke structure')
    ax.hist(np.clip(dep, 0, 1.5), bins=np.arange(0, 1.55, 0.05), color='#3D7BFD', alpha=0.85, ec=BG)
    for r in list(RATIOS) + [1.0]:
        ax.axvline(r, color=LCOL[r] if r != 1.0 else DN, lw=1.6, ls='--')
        ax.text(r, ax.get_ylim()[1] * 0.97, f'{r*100:.1f}%' if r < 1 else '100% = not a pullback', color=LCOL[r] if r != 1.0 else DN, fontsize=9.5, fontweight='bold', ha='center', va='top',
                bbox=dict(boxstyle='round,pad=0.2', fc=BG, ec='none'))
    style(ax); ax.yaxis.tick_left(); ax.set_xlim(0, 1.52)
    ax.set_xticks(np.arange(0, 1.6, 0.1)); ax.set_xticklabels([f'{v*100:.0f}%' for v in np.arange(0, 1.6, 0.1)])
    ax.set_xlabel('pullback depth as % of the impulse (last bar = 150% or more)', color=TXT, fontsize=9.5); ax.set_ylabel('number of pullbacks', color=TXT, fontsize=9.5)
    txt = (f'up to 38.2% (strong trend): {sh[0]:.0f}%\n38.2-50%: {sh[1]:.0f}%\n50-61.8% (normal): {sh[2]:.0f}%\n61.8-80% (deep): {sh[3]:.0f}%\n'
           f'80-100% (weak): {sh[4]:.0f}%\nbeyond 100% (not a pullback): {sh[5]:.0f}%\n\n'
           f'Ended within 0.25 MR of a Fib level: {near*100:.0f}%\nSame test with random levels: {np.mean(sims)*100:.0f}% on average')
    ax.text(0.985, 0.62, txt, transform=ax.transAxes, color=TXT, fontsize=10, ha='right', va='top', bbox=dict(boxstyle='round,pad=0.5', fc='#16243A', ec=GOLD))
    fig.subplots_adjust(left=0.07, right=0.98, top=0.93, bottom=0.1)
    save(fig, OUT + 'chart_depth_stats.png')
    st = dict(n=len(dep), n_all=len(ALL), bins=[round(v) for v in sh], near=round(near * 100), rand=round(float(np.mean(sims)) * 100), n_inside=len(inside))
    json.dump(st, open(OUT + 'depth_stats.json', 'w')); return st


def trade_v2():
    sw = FC.find('BANKNIFTY', 'D', '2023-10-26'); d = FC.data('BANKNIFTY', 'D')
    a, b, c, ia, ib, ic = sw['a'], sw['b'], sw['c'], sw['ia'], sw['ib'], sw['ic']; up = b > a
    inner = []
    for kf in (1.0, 0.5):                  # the next smaller swing scales (chart settings)
        fine = zigzag(d.iloc[:ic + 1], kf)[:-1]
        inner = [p for p in fine if ib < p[0] < ic and p[2] == ('H' if up else 'L')]
        if inner: break
    lvl = inner[-1][1] if inner else None
    k = next(m for m in range(ic + 1, ic + 40) if (d.close.iloc[m] > lvl if up else d.close.iloc[m] < lvl)) if lvl else None
    entry = float(d.close.iloc[k]); stop = a
    t1, t2 = a + 1.272 * (b - a), a + 1.618 * (b - a)
    hit = lambda t: next((m for m in range(k + 1, len(d)) if (d.high.iloc[m] >= t if up else d.low.iloc[m] <= t)), None)
    hb, h1, h2 = hit(b), hit(t1), hit(t2)
    stopped = next((m for m in range(k + 1, len(d)) if (d.close.iloc[m] < stop if up else d.close.iloc[m] > stop)), None)

    def extra(fig, ax, x, s0, pl):
        for y, t_, col in ((entry, f'Entry {entry:,.0f}', GOLD), (stop, f'Stop beyond A {stop:,.0f}', DN), (lvl, f'Pullback swing {lvl:,.0f}', TXT)):
            ax.plot([k - s0 - (6 if col == TXT else 0), len(x) - 0.5], [y, y], color=col, lw=1.4 if col != TXT else 1.0, ls='-' if col != TXT else ':')
            ax.text(k - s0 + 0.5, y + (ax.get_ylim()[1] - ax.get_ylim()[0]) * (0.015 if col != DN else -0.015), t_, color=col, fontsize=9, fontweight='bold', va='bottom' if col != DN else 'top')
        ax.add_patch(matplotlib.patches.Ellipse((k - s0, d.close.iloc[k]), 1.8, (ax.get_ylim()[1] - ax.get_ylim()[0]) * 0.035, fill=False, ec=UP, lw=1.6, zorder=8))
        pl.tag('Close beyond the pullback swing', (k - s0, d.close.iloc[k]), prefer='down' if up else 'up', color=UP, fs=9)
    end = (h2 or h1 or hb or k + 20) + 4
    FC.fibchart(OUT + 'chart_trade_fib.png', sw, "BANKNIFTY · Daily · The books' plan: structure break, stop beyond A, B and extensions as targets", extra=extra,
                outcome_text=((h2 or h1 or hb), 'Ext 161.8% reached' if h2 else ('Ext 127.2% reached' if h1 else 'B reached'), 'H'), end_pos=end)
    return dict(A=round(a), B=round(b), C=round(c), depth=sw['depth'], inner=round(lvl), entry=round(entry), entry_date=str(d.index[k].date()), stop=round(stop),
                t1=round(t1), t2=round(t2), hit_B=str(d.index[hb].date()) if hb else None, hit_t1=str(d.index[h1].date()) if h1 else None,
                hit_t2=str(d.index[h2].date()) if h2 else None, stopped_before=(stopped is not None and (h2 is None or stopped < h2)),
                regime=regime(sw['depth']), risk=round(abs(entry - stop)))


# ---------------------------------------------------------------- gallery (K7 regime labels + area mark)
LAB = {'strong': '≤38.2% strong', 'normal': '50-61.8% normal', 'deep': '61.8-80% deep', 'weak': '80-100% weak', 'not_pullback': 'Failed'}
RMR = {'strong': 'उथळ: मजबूत कल', 'normal': 'सामान्य पुलबॅक', 'deep': 'खोल पण वैध (तिथे क्षेत्र / स्वीप हवा)', 'weak': 'कमकुवत कल', 'not_pullback': 'A पलीकडे: पुलबॅक नाही'}


def gallery():
    MF = []; used = set()
    want = [('strong', 3), ('normal', 4), ('deep', 4), ('weak', 1), ('not_pullback', 4)]
    order = [('NIFTY', 'D'), ('BANKNIFTY', 'D'), ('NIFTY', 'W'), ('BANKNIFTY', 'W'), ('BANKNIFTY', '1H'), ('NIFTY', '15M'), ('BANKNIFTY', '15M'), ('NIFTY', '5M')]
    for wi, (rg, n) in enumerate(want):
        got = 0; rot = order[wi % len(order):] + order[:wi % len(order)]
        for _ in range(3):
            for sym, tf in rot:
                if got >= n: break
                cand = [x for x in V if x['sym'] == sym and x['tf'] == tf and x['regime'] == rg and (sym, tf, x['A']) not in used
                        and (x['res'] == ('broke_origin' if rg == 'not_pullback' else 'resumed'))]
                if not cand: continue
                sw = cand[-1]; used.add((sym, tf, sw['A'])); got += 1
                d = FC.data(sym, tf); fn = f"{rg}_{tf}_{sym}_{sw['A'][:10].replace('-', '')}.png"
                area = [f'{float(r)*100:.1f}%' for r, v in sw['area'].items() if v]
                if rg == 'not_pullback':
                    ie = next(m for m in range(sw['ib'] + 1, len(d)) if (sw['up'] and d.low.iloc[m] < sw['a']) or (not sw['up'] and d.high.iloc[m] > sw['a']))
                    FC.fibchart(GAL + fn, sw, f"{sym} · {FC.TFN[tf]} · Beyond A: not a pullback, the swing map is void", ext=False, show_c=False,
                                outcome_text=(ie, 'Beyond A: swing invalid', 'L' if sw['up'] else 'H', DN), end_pos=min(len(d) - 1, ie + 6))
                    cap = f"{sym} · {FC.TFN[tf]} · पुलबॅक A च्या पलीकडे गेला: पुलबॅक नाही, फिबोनाची नकाशा रद्द · क्षेत्रावर पातळी: {', '.join(area) if area else 'नाही'}"
                    oc = 'failed'
                else:
                    FC.fibchart(GAL + fn, sw, f"{sym} · {FC.TFN[tf]} · Pullback ended at {sw['depth']*100:.0f}% ({LAB[rg]})", ext=True)
                    cap = f"{sym} · {FC.TFN[tf]} · पुलबॅक {sw['depth']*100:.0f}%: {RMR[rg]}; नंतर B पलीकडे · क्षेत्रावर पातळी: {', '.join(area) if area else 'नाही'}"
                    oc = 'held'
                MF.append(dict(file=fn, label=LAB[rg], tf=FC.TFN[tf], date=sw['A'][:10], outcome=oc, caption_mr=cap, depth=sw['depth'], regime=rg, area=sw['area'],
                               near=sw['near'], a=sw['a'], b=sw['b'], c=sw['c']))
    json.dump(MF, open(GAL + 'manifest.json', 'w'), ensure_ascii=False, indent=1)
    return MF


GAL = HERE + 'gallery/'
if __name__ == '__main__':
    import make_concepts as MC
    MC.find = FC.find; MC.data = FC.data
    FACTS['depth'] = depth_stats()
    MC.retr_real(); MC.wick_close(); MC.wrong_swing(); MC.ext_real(); MC.proj_real(); MC.cluster_real(); MC.fib_sr(); MC.invalid(); MC.mtf()
    FACTS['trade'] = trade_v2()
    M = gallery()
    from collections import Counter
    FACTS['gallery'] = dict(n=len(M), failed=sum(m['outcome'] == 'failed' for m in M), by=dict(Counter(m['label'] for m in M)),
                            with_area=sum(any(m['area'].values()) for m in M))
    FACTS['swings'] = dict(all=len(ALL), valid=len(V))
    FACTS['concept_swings'] = {k: next(dict(depth=x['depth'], valid=x['valid'], regime=x['regime'], area=x['area'], near=x['near']) for x in ALL if x['sym'] == s and x['tf'] == t and x['A'].startswith(A))
                               for k, (s, t, A) in dict(retr=('BANKNIFTY', 'D', '2018-12-11'), wick=('NIFTY', 'D', '2020-05-18'), ext=('NIFTY', 'W', '2016-03-04'),
                                                        invalid=('BANKNIFTY', 'D', '2024-09-09'), trade=('BANKNIFTY', 'D', '2023-10-26')).items()}
    json.dump(FACTS, open(HERE + 'facts_v2.json', 'w'), ensure_ascii=False, indent=1, default=str)
    print(json.dumps(FACTS, ensure_ascii=False, indent=0, default=str))
    for m in M: print(m['file'], m['caption_mr'])
