"""pa_v2.py - course v2 shared price-action helpers (owner: agent b2_A, chapters 01-06). Other agents: import, do not edit.

What changed against v1 pa.py (SOURCE_AUDIT/v2 ch04 / ch05 / ch_supply_demand lists):
- zigzag(k x ATR) is replaced by the swing calibration rule (CRM 3 Calibration, KB K1 [Abhi, layer 1]): a swing's
  significance is judged against the market's OWN normal movement. Course port of the approved swings2 engine
  (Trade repo swings2/engine.py, read only): sigma = median candle range of the previous sessions (intraday: the
  previous 20 complete sessions, the session's first candle left out; Daily / Weekly: the previous 20 candles of that
  timeframe), theta_D = k_D x sigma with k = swings2 DEFAULTS (D0 2, D1 4, D2 6 = Abhi's visual calibration, a SETTING).
  D0 = directional change on raw highs / lows; D(n+1) = extremes taken only from confirmed D(n) pivots, crossing on raw
  bars. A candle never confirms its own extreme. These numbers are the engine setting, never a reading rule on a slide.
- Equal high / low (CRM 3 Equal, T1S): a later swing that reaches the earlier swing candle's band (wick to body) and
  does not go beyond it.
- Lifecycle (CRM 3 Area lifecycle): sweep / broken / flipped / dead, by closes and swings formed, no bar counts,
  no tolerances.
- No look-ahead: every pivot carries c = the bar where it became known; readers use only pivots with c <= bar.
Pivot dict format is the same as v1 zigzag(): {i, p, t ('H'/'L'), c, deg}.
"""
import sys, os, json
_HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, _HERE)
from place import *          # newfig, style, candles, Placer, margin_labels, zonebox, colours (v1 style, unchanged)
import numpy as np, pandas as pd
import matplotlib
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle

DP = os.path.abspath(os.path.join(_HERE, '..', '..', 'data_pack'))
TFN = {'W': 'Weekly', 'D': 'Daily', '1H': '1 Hour', '15M': '15 Min', '5M': '5 Min'}
BLUE = '#3D7BFD'; WHITE = '#FFFFFF'; VIOLET = '#9B87FF'; GREY = '#8A94A6'
FS = 11
K = {0: 2.0, 1: 4.0, 2: 6.0}          # swings2 DEFAULTS["k"] (Abhi calibration setting)
SIGMA_N = 20                           # swings2 DEFAULTS["sigma_sessions"]
_cache = {}


def load(sym, tf, vol=False):
    """OHLC (and volume if vol and present). 1H for NIFTY is built from 15M (bars start 09:15)."""
    k = (sym, tf, vol)
    if k in _cache: return _cache[k]
    if tf == '1H' and not os.path.exists(f'{DP}/{sym}_1H.csv'):
        m = load(sym, '15M')
        out = []
        for _, g in m.groupby(m.index.date):
            out.append(g.resample('60min', origin=g.index[0]).agg(
                {'open': 'first', 'high': 'max', 'low': 'min', 'close': 'last'}).dropna())
        df = pd.concat(out)
    else:
        df = pd.read_csv(f'{DP}/{sym}_{tf}.csv', parse_dates=['timestamp']).set_index('timestamp')
        cols = ['open', 'high', 'low', 'close'] + (['volume'] if vol and 'volume' in df.columns else [])
        df = df[cols].astype(float)
        df = df[(df.high >= df.low)]
    _cache[k] = df
    return df


def load_file(name):
    """Any data_pack CSV by file stem (e.g. 'NIFTY_FUT_D'), all columns."""
    if name not in _cache:
        _cache[name] = pd.read_csv(f'{DP}/{name}.csv', parse_dates=['timestamp']).set_index('timestamp')
    return _cache[name]


def is_intraday(df):
    return len(df) > 1 and (df.index[1] - df.index[0]) < pd.Timedelta('1D')


def sigma(df, n=SIGMA_N):
    """The market's own normal movement per candle, known BEFORE the candle (no look-ahead).
    Intraday: median range of the previous n complete sessions' candles, each session's first candle left out
    (swings2 sigma_by_session). Daily / Weekly: median range of the previous n candles."""
    rng = (df.high - df.low).values.astype(float)
    if not is_intraday(df):
        return pd.Series(rng).rolling(n, min_periods=n).median().shift(1).values
    day = np.array(df.index.date)
    days = list(dict.fromkeys(day))
    first = np.r_[True, day[1:] != day[:-1]]
    per = {d: rng[(day == d) & ~first] for d in days}
    out = np.full(len(df), np.nan)
    for k, d in enumerate(days):
        if k < n: continue
        v = np.concatenate([per[x] for x in days[k - n:k]])
        out[day == d] = np.median(v) if len(v) else np.nan
    return out


def _dc0(h, l, th):
    """D0 directional change on raw bars. Extreme ties go to the later candle; a candle cannot confirm itself."""
    piv = []; d = 0; hi_i = lo_i = None
    for i in range(len(h)):
        if not np.isfinite(th[i]):
            continue
        if hi_i is None:
            hi_i = lo_i = i; continue
        if d >= 0 and h[i] >= h[hi_i]: hi_i = i
        if d <= 0 and l[i] <= l[lo_i]: lo_i = i
        if d == 0:
            if hi_i < i and h[hi_i] - l[i] >= th[i]:
                piv.append(dict(i=hi_i, p=h[hi_i], t='H', c=i)); d = -1; lo_i = i
            elif lo_i < i and h[i] - l[lo_i] >= th[i]:
                piv.append(dict(i=lo_i, p=l[lo_i], t='L', c=i)); d = 1; hi_i = i
        elif d == 1:
            if hi_i < i and h[hi_i] - l[i] >= th[i]:
                piv.append(dict(i=hi_i, p=h[hi_i], t='H', c=i)); d = -1; lo_i = i
        else:
            if lo_i < i and h[i] - l[lo_i] >= th[i]:
                piv.append(dict(i=lo_i, p=l[lo_i], t='L', c=i)); d = 1; hi_i = i
    return piv


def _upper(lower, h, l, th):
    """D(n+1): candidates = confirmed D(n) pivots (known by bar b); crossing = raw bars after the candidate."""
    out = []; mode = 0; cand = {}; base = -1; last_cross = -1
    by_c = {}
    for p in lower: by_c.setdefault(p['c'], []).append(p)
    seen = []
    for b in range(len(h)):
        for p in by_c.get(b, []):
            seen.append(p)
            if mode in (0, 1) and p['t'] == 'H' and (cand.get('H') is None or p['p'] >= cand['H'][0]['p']):
                cand['H'] = [p, True, None]
            if mode in (0, -1) and p['t'] == 'L' and (cand.get('L') is None or p['p'] <= cand['L'][0]['p']):
                cand['L'] = [p, True, None]
        if not np.isfinite(th[b]):
            continue
        hits = []
        for kd in ('H', 'L'):
            if (mode == 1 and kd == 'L') or (mode == -1 and kd == 'H'): continue
            c = cand.get(kd)
            if c is None or not c[1] or b <= c[0]['i'] or b <= last_cross: continue
            p = c[0]
            if kd == 'H':
                if h[b] > p['p']: c[1] = False; continue
                fresh = c[2] is None or l[b] < c[2]
                if fresh and p['p'] - l[b] >= th[b]: hits.append((b, p['i'], kd))
                c[2] = l[b] if c[2] is None else min(c[2], l[b])
            else:
                if l[b] < p['p']: c[1] = False; continue
                fresh = c[2] is None or h[b] > c[2]
                if fresh and h[b] - p['p'] >= th[b]: hits.append((b, p['i'], kd))
                c[2] = h[b] if c[2] is None else max(c[2], h[b])
        if not hits:
            continue
        _, _, kd = min(hits)
        p = cand[kd][0]
        out.append(dict(i=p['i'], p=p['p'], t=kd, c=max(b, p['c'])))
        last_cross = b; base = p['i']; mode = -1 if kd == 'H' else 1
        opp = 'L' if kd == 'H' else 'H'
        ps = [q for q in seen if q['t'] == opp and q['i'] > base]
        cand = {}
        if ps:
            best = (max(ps, key=lambda q: (q['p'], q['i'])) if opp == 'H' else min(ps, key=lambda q: (q['p'], -q['i'])))
            cand[opp] = [best, True, None]
    return out


def swings(df, deg=1, scale=1.0):
    """Calibrated swings of degree deg (0, 1, 2). scale multiplies sigma only for the chart's own timeframe choice
    (default 1.0 = the engine setting). Returns [{i, p, t, c, deg}] in bar order."""
    h, l = df.high.values.astype(float), df.low.values.astype(float)
    s = sigma(df) * scale
    piv = _dc0(h, l, K[0] * s)
    for d in range(1, deg + 1):
        piv = _upper(piv, h, l, K[d] * s)
    for p in piv: p['deg'] = deg
    return piv


def known(piv, b):
    """Pivots known (confirmed) at bar b."""
    return [p for p in piv if p['c'] <= b]


def label_struct(piv, df):
    """HH / LH / EH and HL / LL / EL vs the previous same-side pivot. Equal = reaches the earlier swing candle's band
    (wick to body) and not beyond it (CRM 3 Equal; T1S)."""
    o, c = df.open.values, df.close.values
    last = {'H': None, 'L': None}
    for p in piv:
        q = last[p['t']]
        if q is None:
            p['lab'] = p['t']
        elif p['t'] == 'H':
            body_top = max(o[q['i']], c[q['i']])
            p['lab'] = 'EH' if body_top <= p['p'] <= q['p'] else ('HH' if p['p'] > q['p'] else 'LH')
        else:
            body_bot = min(o[q['i']], c[q['i']])
            p['lab'] = 'EL' if q['p'] <= p['p'] <= body_bot else ('LL' if p['p'] < q['p'] else 'HL')
        last[p['t']] = p
    return piv


def band_of(df, i, kind):
    """Swing candle band, wick to body: a swing high's band = [body top, high]; a low's = [low, body bottom].
    No wick on that side => the body (never the whole candle)."""
    o, h, l, c = df.open.values[i], df.high.values[i], df.low.values[i], df.close.values[i]
    if kind == 'H':
        top, bt = h, max(o, c)
        if top - bt <= 0: bt = min(o, c)
        return bt, top
    bot, bb = l, min(o, c)
    if bb - bot <= 0: bb = max(o, c)
    return bot, bb


def trend_events(df, piv, start=0):
    """BOS / CHoCH by CLOSE on the given swings, no look-ahead (KB K1, MP 1, T1S).
    BOS = a close beyond the last trend-direction swing (continuation, an event); CHoCH = a close beyond the swing
    that protects the trend (in an uptrend the last swing low, in a downtrend the last swing high) = a WARNING.
    The first break with no trend yet only sets the side. Returns [{i, kind, dir, lvl, ref}]."""
    c = df.close.values
    ev = []; trend = 0; used = set()
    for b in range(max(start, 1), len(df)):
        kp = known(piv, b)
        hs = [p for p in kp if p['t'] == 'H']; lw = [p for p in kp if p['t'] == 'L']
        if not hs or not lw: continue
        H, L = hs[-1], lw[-1]
        if c[b] > H['p'] and ('H', H['i']) not in used and H['i'] < b:
            kind = 'CHoCH' if trend == -1 else 'BOS'
            ev.append(dict(i=b, kind=kind, dir=1, lvl=H['p'], ref=H)); used.add(('H', H['i'])); trend = 1
        elif c[b] < L['p'] and ('L', L['i']) not in used and L['i'] < b:
            kind = 'CHoCH' if trend == 1 else 'BOS'
            ev.append(dict(i=b, kind=kind, dir=-1, lvl=L['p'], ref=L)); used.add(('L', L['i'])); trend = -1
    return ev


def lifecycle(df, piv, lo, hi, role, start, stop=None):
    """Area lifecycle from bar `start` on (CRM 3). role 'support' (demand) / 'resistance' (supply).
    visit  = price enters the band; the next visit needs a swing formed away from the band first (reactions, not contacts)
    sweep  = a close beyond, then a close back inside BEFORE any swing forms beyond -> the role is kept
    broken = a close beyond + a swing formed beyond (a newly known pivot lying wholly beyond the band)
    flipped= beyond the band AND beyond the far-side swing (the last swing beyond the band known at the break; none ->
             the first swing formed beyond after the break, flipped when it is known) -> role reverses
    dead   = a flipped area broken again (close beyond + swing beyond) -> no second flip.
    Returns dict(state, visits, sweeps, broken, flipped, far, dead, visits_flip, out)."""
    h, l, c = df.high.values, df.low.values, df.close.values
    n = len(df) if stop is None else min(len(df), stop)
    R = dict(state='fresh', visits=[], sweeps=[], broken=None, flipped=None, far=None, dead=None, visits_flip=[],
             out=None, role=role)
    by_c = {}
    for p in piv: by_c.setdefault(p['c'], []).append(p)
    s = -1 if role == 'support' else 1          # break side
    phase = 'orig'; pending = None; far = None; away = True; vstart = start

    def beyond(px, s_): return px < lo if s_ == -1 else px > hi
    for b in range(start, n):
        newp = by_c.get(b, [])
        if pending is not None:
            formed = [p for p in newp if p['i'] >= pending and beyond(p['p'], s)]
            if formed:
                if phase == 'orig':
                    R['broken'] = b; R['out'] = pending; R['state'] = 'broken'; pending = None
                else:
                    R['dead'] = b; R['state'] = 'dead'; break
            elif not beyond(c[b], s):
                (R['sweeps'] if phase == 'orig' else R.setdefault('sweeps_flip', [])).append(pending); pending = None
            continue
        if phase == 'orig' and R['broken'] is not None:
            hit = False
            if far is not None:
                hit = (l[b] < far['p']) if s == -1 else (h[b] > far['p'])
            else:
                f2 = [p for p in newp if p['i'] >= R['out'] and p['t'] == ('L' if s == -1 else 'H')]
                if f2: far = f2[0]; hit = True
            if hit:
                R['flipped'] = b; R['far'] = far; R['state'] = 'flipped'; phase = 'flip'; s = -s; away = True
            continue
        # role side: a swing formed away from the band ends the visit
        if not away:
            for p in newp:
                if p['i'] >= vstart and ((s == -1 and p['t'] == 'H' and p['p'] > hi) or (s == 1 and p['t'] == 'L' and p['p'] < lo)):
                    away = True
        touch = l[b] <= hi and h[b] >= lo
        if touch and away:
            (R['visits'] if phase == 'orig' else R['visits_flip']).append(b); away = False; vstart = b
        if beyond(c[b], s):
            pending = b
            if phase == 'orig':
                fs = [p for p in by_c_known(piv, b) if beyond(p['p'], s) and p['t'] == ('L' if s == -1 else 'H')]
                far = fs[-1] if fs else None
    if R['state'] == 'fresh' and R['visits']:
        R['state'] = 'tested'
    if pending is not None and R['state'] in ('fresh', 'tested', 'flipped'):
        R['pending'] = pending
    return R


def by_c_known(piv, b):
    return [p for p in piv if p['c'] <= b and p['i'] < b]


def reaction_after(df, piv, b, kind):
    """Reaction of a visit at bar b: the move to the first swing formed away (kind 'up' / 'down'), known later.
    Returns (pivot or None). Used only for captions (evidence), never as a rule."""
    for p in piv:
        if p['i'] >= b and p['t'] == ('H' if kind == 'up' else 'L'):
            return p
    return None


def break_outcome(df, piv0, lvl, d, i):
    """After a close beyond `lvl` at bar i (d = +1 above, -1 below): 'real' = a swing formed beyond (a newly known pivot
    lying beyond the level) before any close back; 'sweep' = a close back on the old side first (failed break, the level
    keeps its role). Returns (kind, bar) or (None, None) while undecided at the data end (CRM 3 lifecycle)."""
    c = df.close.values
    by_c = {}
    for p in piv0: by_c.setdefault(p['c'], []).append(p)
    for b in range(i + 1, len(df)):
        if any(p['i'] >= i and ((p['p'] > lvl) if d > 0 else (p['p'] < lvl)) for p in by_c.get(b, [])):
            return 'real', b
        if (c[b] <= lvl) if d > 0 else (c[b] >= lvl):
            return 'sweep', b
    return None, None


def wick_sweeps(df, piv, b0, b1):
    """Bars in [b0, b1) whose wick goes beyond the last known swing high (low) while the close stays back inside:
    a SWEEP - the trend state does not change (KB K1, MP 1)."""
    h, l, c = df.high.values, df.low.values, df.close.values
    out = []
    for b in range(max(1, b0), min(len(df), b1)):
        kp = known(piv, b - 1)
        hs = [p for p in kp if p['t'] == 'H']; ls_ = [p for p in kp if p['t'] == 'L']
        if hs and h[b] > hs[-1]['p'] and c[b] <= hs[-1]['p']: out.append(dict(i=b, d=1, lvl=hs[-1]))
        if ls_ and l[b] < ls_[-1]['p'] and c[b] >= ls_[-1]['p']: out.append(dict(i=b, d=-1, lvl=ls_[-1]))
    return out


def ranges_structure(df, piv):
    """T7 range from structure (no equality, no counts, no ratios): after an adjacent swing pair H / L (the edges), the
    market is in range while later confirmed swings fail to make a new extreme on BOTH sides (at least one later swing
    high with no close above H in its own leg, and one later swing low with no close below L in its leg; a wick beyond
    and close back = a sweep, still inside). It ends when a swing forms beyond an edge with a close beyond the edge in
    its leg. The range in force is the outer one (inner pairs are skipped while it lasts).
    Returns [{a (first edge bar), known (bar the range is known), end (bar it ended or None), top, bot, h, l, dir}]."""
    c = df.close.values
    out = []; k = 0
    while k < len(piv) - 1:
        p, q = piv[k], piv[k + 1]
        if p['t'] == q['t']: k += 1; continue
        H = p if p['t'] == 'H' else q; L = q if H is p else p
        fh = fl = False; known_at = None; end = None; dirn = None
        for m in range(k + 2, len(piv)):
            r = piv[m]; prev = piv[m - 1]
            leg = c[prev['i'] + 1:r['i'] + 1]
            if r['t'] == 'H':
                if (leg > H['p']).any():
                    if known_at is not None: end = r['c']; dirn = 1
                    break
                fh = True
            else:
                if (leg < L['p']).any():
                    if known_at is not None: end = r['c']; dirn = -1
                    break
                fl = True
            if fh and fl and known_at is None:
                known_at = r['c']
        if known_at is not None:
            out.append(dict(a=min(H['i'], L['i']), known=known_at, end=end, top=H['p'], bot=L['p'], h=H, l=L, dir=dirn))
            # skip pairs inside this range while it lasts
            stop = end if end is not None else len(df)
            while k < len(piv) - 1 and piv[k + 1]['c'] < stop: k += 1
        k += 1
    return out


def trend_segments(piv):
    """Runs of consecutive labelled pivots that are all HH / HL (up) or all LH / LL (down). Display / example picking only."""
    runs = []; cur = []; side = None
    for p in piv:
        s = 'up' if p.get('lab') in ('HH', 'HL') else ('dn' if p.get('lab') in ('LH', 'LL') else None)
        if s and s == side: cur.append(p)
        else:
            if side and cur: runs.append((side, cur))
            cur = [p] if s else []; side = s
    if side and cur: runs.append((side, cur))
    return runs


def kb_pick(regex, path=None):
    """Numbers quoted from the stored KB (private, trade-data only): returns the regex groups of the first matching line,
    so slide figures come from a script output, not typed by hand."""
    import re
    path = path or os.environ.get('KB_MD', '/tmp/claude-0/-home-claude/1092679b-b4b5-50ab-b220-d7069478cd79/scratchpad/KB.md')
    for line in open(path, encoding='utf-8'):
        m = re.search(regex, line)
        if m: return m.groups()
    raise KeyError(regex)


# ---------------- drawing (same as v1 pa.py) ----------------
def base(d, title, pad=0.12, ylim=None, right=0.80, h=6.2, fmt=None, tf='D', ntick=6, w=None):
    fig, ax = newfig(title, h=h)
    fig.subplots_adjust(left=0.07, right=right, top=0.935, bottom=0.09)
    nb = len(d)
    candles(ax, d, 0, w=w or (0.66 if nb > 30 else 0.6), lw=1.0 if nb > 90 else 1.1)
    if ylim is None:
        lo, hi = d.low.min(), d.high.max(); r = hi - lo; ylim = (lo - pad * r, hi + pad * r)
    ax.set_ylim(*ylim); ax.set_xlim(-1, nb + 0.5)
    style(ax); ax.yaxis.tick_left(); ax.tick_params(labelsize=9.5)
    fmt = fmt or ('%d %b %y' if tf in ('W', 'D') else '%d %b %H:%M')
    ticks = list(range(0, nb, max(1, nb // ntick)))
    ax.set_xticks(ticks); ax.set_xticklabels([d.index[i].strftime(fmt) for i in ticks])
    return fig, ax


def circle(ax, x, y, col=GOLD, s=260):
    ax.scatter([x], [y], s=s, facecolors='none', edgecolors=col, lw=2.2, zorder=8)


def plab(ax, x, y, txt, up, col, fs=10.5, off=0.035):
    y0, y1 = ax.get_ylim(); dy = off * (y1 - y0)
    return ax.text(x, y + dy if up else y - dy, txt, color=col, fontsize=fs, fontweight='bold', ha='center',
                   va='bottom' if up else 'top', zorder=9)


def hline(ax, x0, x1, y, col, ls='-', lw=1.4, alpha=1.0):
    ax.plot([x0, x1], [y, y], color=col, lw=lw, ls=ls, zorder=2, alpha=alpha)


def band(ax, x0, x1, lo, hi, col, alpha=0.16):
    ax.add_patch(Rectangle((x0, min(lo, hi)), x1 - x0, abs(hi - lo), color=col, alpha=alpha, zorder=1))


def save_to(fig, path):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    fig.savefig(path, facecolor=BG); plt.close(fig)


def fm(v): return f"{v:,.0f}"


def sch_fig(title, h=6.2):
    fig, ax = newfig(title, h=h)
    fig.subplots_adjust(left=0.015, right=0.985, top=0.93, bottom=0.025)
    ax.grid(False); ax.set_xticks([]); ax.set_yticks([])
    for s in ax.spines.values(): s.set_color(GRID)
    return fig, ax


def txt(ax, x, y, s, col=TXT, fs=FS, ha='center', va='center', box=False, ec=None, bold=True):
    kw = dict(color=col, fontsize=fs, fontweight='bold' if bold else 'normal', ha=ha, va=va, zorder=9)
    if box: kw['bbox'] = dict(boxstyle='round,pad=0.3', fc=BG, ec=ec or col, lw=0.9)
    return ax.text(x, y, s, **kw)


class Facts:
    """Collects every number shown on slides; dump() writes charts/facts_v2.json."""
    def __init__(self, path):
        self.path = path; self.d = {}
        if os.path.exists(path):
            try: self.d = json.load(open(path))
            except Exception: self.d = {}
    def put(self, key, val):
        self.d[key] = val; return val
    def dump(self):
        os.makedirs(os.path.dirname(self.path), exist_ok=True)
        json.dump(self.d, open(self.path, 'w'), ensure_ascii=False, indent=1, default=str)
