"""f_entry.py - shared reader for the v2 entry chapter (Ch26, agent F).

Reads the method's entry conditions on closed bars only (no look-ahead):
  trend side (Daily Dow structure) -> 1H area (one base, wick to far body edge; no break-of-structure condition)
  -> 15M refined base -> visit (5M) -> handover (fast / slow / opposite side gone) or absorption
  -> commitment candle (dominant in the visit, close beyond previous close, recognised form, trades into the
     refined base, FUT volume above the approach leg + opposite-side candles) -> 5M change of character by close
  -> invalidation (farther of base far side and visit extreme).
Every reading rule is a comparison. The only numbers are the swing scale of the zigzag per timeframe
(a chart setting, SWING_SCALE) and the outcome measurement (ours, not a rule).
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, pandas as pd

DP = '/home/claude/trade-data/research/course/data_pack'
VPS_BN_5M = '/home/claude/trade-data/banknifty/vps_spot_history/2026-10-21_2337/BANKNIFTY_5m.csv.gz'
SWING_SCALE = {'D': 2.0, '1H': 2.0, '15M': 2.0, '5M': 2.0}   # chart setting (ATR multiple of the zigzag)
BAR = {'5M': pd.Timedelta('5min'), '15M': pd.Timedelta('15min'), '1H': pd.Timedelta('60min')}
_c = {}


def _csv(name):
    return pd.read_csv(f'{DP}/{name}.csv', parse_dates=['timestamp']).set_index('timestamp')


def load(sym, tf):
    k = (sym, tf)
    if k in _c: return _c[k]
    if tf in ('D', 'W', '15M'):
        df = _csv(f'{sym}_{tf}')[['open', 'high', 'low', 'close']].astype(float)
    elif tf == '1H':
        if os.path.exists(f'{DP}/{sym}_1H.csv'):
            df = _csv(f'{sym}_1H')[['open', 'high', 'low', 'close']].astype(float)
        else:
            m = load(sym, '15M'); out = []
            for day, g in m.groupby(m.index.normalize()):
                r = g.resample('60min', origin=day + pd.Timedelta('9h15min')).agg(
                    {'open': 'first', 'high': 'max', 'low': 'min', 'close': 'last'}).dropna()
                out.append(r)
            df = pd.concat(out)
    elif tf == '5M':
        df = _csv('NIFTY_5M' if sym == 'NIFTY' else 'BANKNIFTY_IDX_5M_v')[['open', 'high', 'low', 'close']].astype(float)
        if sym == 'BANKNIFTY':
            # owner-approved: stored BANKNIFTY spot 5M (identical to data_pack where they overlap) fills the days that have
            # near-month FUT volume and data_pack 15M / 1H bars; data_pack bars win on a duplicate
            import f_futclean
            v = pd.read_csv(VPS_BN_5M)
            v['timestamp'] = pd.to_datetime(v['timestamp']).dt.tz_localize(None)
            v = v.set_index('timestamp')[['open', 'high', 'low', 'close']].astype(float)
            fut_days = set(f_futclean.near_month(sym)[0].index.normalize())
            last = min(load(sym, '15M').index[-1], load(sym, '1H').index[-1]).normalize()
            v = v[v.index.normalize().isin(fut_days) & (v.index.normalize() <= last)]
            df = pd.concat([v[~v.index.isin(df.index)], df]).sort_index()
    elif tf == 'FUTV':
        # near-month FUT 5M volume from the contract-labelled stored files (v2/lib/f_futclean.py); the unlabelled
        # v2/data/*_merged.csv mixes contracts and is not used
        import f_futclean
        df = f_futclean.near_month(sym)[0]['volume'].astype(float)
    else:
        raise ValueError(tf)
    if tf != 'FUTV':
        df = df[df.high >= df.low]
    _c[k] = df
    return df


def atr(df, n=14):
    h, l, c = df.high.values, df.low.values, df.close.values
    pc = np.r_[c[0], c[:-1]]
    tr = np.maximum(h - l, np.maximum(abs(h - pc), abs(l - pc)))
    return pd.Series(tr).rolling(n, min_periods=1).mean().values


def zigzag(df, k):
    """Pivots {i, p, t ('H'/'L'), c}: c = the closed bar at which the swing became known (reversal of k x ATR)."""
    h, l = df.high.values, df.low.values; a = atr(df)
    piv = []; d = 0; hi_i = lo_i = 0
    for i in range(1, len(df)):
        thr = k * a[i]
        if d >= 0 and h[i] >= h[hi_i]: hi_i = i
        if d <= 0 and l[i] <= l[lo_i]: lo_i = i
        if d == 0:
            if h[hi_i] - l[i] >= thr and hi_i < i: piv.append(dict(i=hi_i, p=h[hi_i], t='H', c=i)); d = -1; lo_i = i
            elif h[i] - l[lo_i] >= thr and lo_i < i: piv.append(dict(i=lo_i, p=l[lo_i], t='L', c=i)); d = 1; hi_i = i
        elif d == 1:
            if h[hi_i] - l[i] >= thr and i > hi_i: piv.append(dict(i=hi_i, p=h[hi_i], t='H', c=i)); d = -1; lo_i = i
        else:
            if h[i] - l[lo_i] >= thr and i > lo_i: piv.append(dict(i=lo_i, p=l[lo_i], t='L', c=i)); d = 1; hi_i = i
    return piv


_z = {}
def piv(sym, tf):
    k = (sym, tf)
    if k not in _z:
        df = load(sym, tf); P = zigzag(df, SWING_SCALE[tf])
        for p in P: p['ts'] = df.index[p['i']]; p['cts'] = df.index[p['c']]
        _z[k] = P
    return _z[k]


def closed_at(tf, start_ts, now_close):
    """True when a bar of timeframe tf that starts at start_ts has closed by the time now_close."""
    return start_ts + BAR[tf] <= now_close


# ---------------- trend side (Daily Dow structure) ----------------
def daily_trend(sym, day):
    """Trend from Daily pivots confirmed by daily bars closed BEFORE `day`. Returns (state, last two H, last two L)."""
    D = load(sym, 'D'); n = int((D.index < pd.Timestamp(day).normalize()).sum())   # bars closed before the day
    P = [p for p in piv(sym, 'D') if p['c'] < n]
    H = [p for p in P if p['t'] == 'H'][-2:]; L = [p for p in P if p['t'] == 'L'][-2:]
    if len(H) < 2 or len(L) < 2: return 'RANGE', H, L
    if H[1]['p'] > H[0]['p'] and L[1]['p'] > L[0]['p']: return 'UP', H, L
    if H[1]['p'] < H[0]['p'] and L[1]['p'] < L[0]['p']: return 'DOWN', H, L
    return 'RANGE', H, L


# ---------------- 1H areas ----------------
def areas_1h(sym):
    """One-base areas at confirmed 1H swings (no break-of-structure condition on the departure: owner correction).
    The area exists from the bar that confirmed its swing. demand band = [swing low, far body edge]; supply mirror. Lifecycle: broken = close beyond distal + a 1H swing beyond."""
    H1 = load(sym, '1H'); P = piv(sym, '1H')
    o, h, l, c = [H1[x].values for x in ('open', 'high', 'low', 'close')]
    out = []
    for n, p in enumerate(P):
        i = p['i']
        side = 'demand' if p['t'] == 'L' else 'supply'
        if side == 'demand':
            dist, prox = l[i], max(o[i], c[i])
        else:
            dist, prox = h[i], min(o[i], c[i])
        born = p['c']
        # broken: a close beyond distal and a 1H swing formed beyond it (confirmed)
        broken_c = None
        for j in range(born + 1, len(H1)):
            beyond = c[j] < dist if side == 'demand' else c[j] > dist
            if not beyond: continue
            sw = next((r for r in P if r['i'] >= j and r['t'] == p['t'] and
                       (r['p'] < dist if side == 'demand' else r['p'] > dist)), None)
            if sw is not None:
                broken_c = sw['c']; break
        out.append(dict(sym=sym, side=side, i=i, ts=H1.index[i], born=born, born_ts=H1.index[born],
                        dist=float(dist), prox=float(prox),
                        broken_c=broken_c, broken_ts=H1.index[broken_c] if broken_c is not None else None))
    return out


def area_alive(a, now_close):
    H1 = load(a['sym'], '1H')
    if not closed_at('1H', a['born_ts'], now_close): return False
    if a['broken_ts'] is not None and closed_at('1H', a['broken_ts'], now_close): return False
    return True


# ---------------- 15M refined base ----------------
def wick_to_body(o, h, l, c, side):
    if side == 'demand':
        lo, hi = l, min(o, c)
        if hi <= lo: lo, hi = min(o, c), max(o, c)
    else:
        lo, hi = max(o, c), h
        if hi <= lo: lo, hi = min(o, c), max(o, c)
    return float(lo), float(hi)


def refined_base(a, now_close):
    """Newest confirmed 15M turn of the area's side inside the 1H band, from the area's own birth turn on."""
    M = load(a['sym'], '15M'); t = 'L' if a['side'] == 'demand' else 'H'
    lo, hi = sorted([a['dist'], a['prox']])
    best = None
    for p in piv(a['sym'], '15M'):
        if p['t'] != t or p['ts'] < a['ts']: continue
        if not closed_at('15M', p['cts'], now_close): continue
        if lo <= p['p'] <= hi:
            r = M.iloc[p['i']]
            best = dict(ts=p['ts'], band=wick_to_body(r.open, r.high, r.low, r.close, a['side']), p=p['p'])
    return best


# ---------------- the visit on 5M ----------------
def body(r): return abs(r.close - r.open)


def is_trend_candle(r, side): return r.close > r.open if side == 'demand' else r.close < r.open


def is_opp_candle(r, side): return r.close < r.open if side == 'demand' else r.close > r.open


def push_wick(r, side):   # wick on the push side (lower for demand)
    return (min(r.open, r.close) - r.low) if side == 'demand' else (r.high - max(r.open, r.close))


def other_wick(r, side):
    return (r.high - max(r.open, r.close)) if side == 'demand' else (min(r.open, r.close) - r.low)


def form_of(V, k, side):
    """Recognised reversal form of candle k (by comparing body and wicks, never ratios)."""
    r = V.iloc[k]; pr = V.iloc[k - 1] if k > 0 else None
    b = body(r); pw, ow = push_wick(r, side), other_wick(r, side)
    if pr is not None and is_opp_candle(pr, side) and b > body(pr) and \
            min(r.open, r.close) <= min(pr.open, pr.close) and max(r.open, r.close) >= max(pr.open, pr.close):
        return 'engulfing'
    if pw > b + ow: return 'pin'
    if b > pw + ow: return 'strong close'
    return None


def handover(V, side, upto):
    """Handover at candle index `upto` of the visit frame V. Returns (form or None, push index or None, absorption flag)."""
    W = V.iloc[:upto + 1]
    if side == 'demand': e = int(np.argmin(W.low.values))
    else: e = int(np.argmax(W.high.values))
    bodies = (W.close - W.open).abs().values
    # fast form: a rejected push then a dominant opposite candle closing beyond the push body
    for p in range(len(W) - 1):
        rp = W.iloc[p]
        if not (push_wick(rp, side) > body(rp)): continue
        q = p + 1; rq = W.iloc[q]
        if not is_trend_candle(rq, side): continue
        if not all(bodies[q] > bodies[j] for j in range(len(W)) if j != q and j <= q): continue
        beyond = rq.close > max(rp.open, rp.close) if side == 'demand' else rq.close < min(rp.open, rp.close)
        if beyond: return 'fast', p, False
    after = W.iloc[e + 1:]; before = W.iloc[:e + 1]
    opp_after = [body(r) for _, r in after.iterrows() if is_opp_candle(r, side)]
    tr_after = [body(r) for _, r in after.iterrows() if is_trend_candle(r, side)]
    opp_before = [body(r) for _, r in before.iterrows() if is_opp_candle(r, side)]
    tr_before = [body(r) for _, r in before.iterrows() if is_trend_candle(r, side)]
    if tr_after and not opp_after:
        return 'opposite gone', None, False
    if opp_after and tr_after and opp_before and tr_before and \
            np.mean(opp_after) < np.mean(opp_before) and np.mean(tr_after) > np.mean(tr_before):
        return 'slow', None, False
    # absorption: after the extreme the opposite side keeps coming (more opposite than trend candles), its candles
    # stay smaller than the visit's earlier opposite candles, and every close stays inside the area (no move away)
    absorb = False
    if opp_after and opp_before and len(opp_after) > len(tr_after):
        absorb = max(opp_after) < np.mean(opp_before)
    return None, None, absorb


def choch_5m(sym, side, V, study_start_ts, upto):
    """5M change of character by close after the visit extreme: a close beyond the last CONFIRMED 5M swing
    (against the trade) that preceded the extreme, inside the study window; a candle that opened beyond it is not it."""
    F = load(sym, '5M'); P = piv(sym, '5M')
    W = V.iloc[:upto + 1]
    e = int(np.argmin(W.low.values)) if side == 'demand' else int(np.argmax(W.high.values))
    ets = W.index[e]
    t = 'H' if side == 'demand' else 'L'
    for j in range(e + 1, upto + 1):
        cj = W.index[j] + BAR['5M']
        sw = [p for p in P if p['t'] == t and study_start_ts <= p['ts'] < ets and p['cts'] + BAR['5M'] <= cj]
        if not sw: continue
        lvl = sw[-1]['p']; r = W.iloc[j]
        if side == 'demand' and r.close > lvl and r.open <= lvl: return j, lvl, sw[-1]['ts']
        if side == 'supply' and r.close < lvl and r.open >= lvl: return j, lvl, sw[-1]['ts']
    return None, None, None


def approach_start(sym, a, visit_ts):
    """The last 15M swing built away from the area before the visit (the start of the approach leg)."""
    t = 'H' if a['side'] == 'demand' else 'L'
    P = [p for p in piv(sym, '15M') if p['t'] == t and p['ts'] < visit_ts and closed_at('15M', p['cts'], visit_ts)]
    return P[-1] if P else None


def read_visit(a, vstart_ts, end_ts=None):
    """Read one visit on 5M from vstart_ts. Returns a dict with every condition, the verdict and, for an entry,
    the invalidation and the impulse end (outcome measurement target)."""
    sym, side = a['sym'], a['side']
    F = load(sym, '5M'); FV = load(sym, 'FUTV')
    lo, hi = sorted([a['dist'], a['prox']])
    s = F.index.get_loc(vstart_ts)
    ap = approach_start(sym, a, vstart_ts)
    res = dict(area=a, vstart=vstart_ts, approach=ap, log=[])
    if ap is None: res['verdict'] = 'no approach swing'; return res
    A = F[(F.index >= ap['ts']) & (F.index < vstart_ts)]
    last = len(F) - 1
    best_reason = None
    for k in range(s, last + 1):
        now = F.index[k] + BAR['5M']
        if end_ts is not None and F.index[k] > end_ts: break
        if not area_alive(a, now):
            res['verdict'] = 'area broken'; res['end'] = F.index[k]; break
        V = F.iloc[s:k + 1]; r = V.iloc[-1]; kk = len(V) - 1
        # visit ends by structure: a 15M swing built away from the area after the visit start (no entry)
        t_away = 'H' if side == 'demand' else 'L'
        away = [p for p in piv(sym, '15M') if p['t'] == t_away and p['ts'] >= vstart_ts and
                closed_at('15M', p['cts'], now) and
                (load(sym, '15M').iloc[p['i']].low > hi if side == 'demand' else load(sym, '15M').iloc[p['i']].high < lo)]
        if away:
            res['verdict'] = best_reason or 'visit ended (moved away without the full set)'; res['end'] = F.index[k]; break
        # never beyond the invalidation side: close beyond the area's far edge ends the reading here (lifecycle reads it)
        rb = refined_base(a, now)
        hov, push, absorb = handover(V, side, kk)
        ext = int(np.argmin(V.low.values)) if side == 'demand' else int(np.argmax(V.high.values))
        absorb = absorb and all(lo <= x <= hi for x in V.close.values[ext:])
        if absorb: best_reason = 'no trade: absorption'
        if not is_trend_candle(r, side) or kk == 0:
            continue
        bodies = (V.close - V.open).abs().values
        dominant = all(bodies[kk] > bodies[j] for j in range(kk))
        prevc = V.close.iloc[kk - 1]
        beyond_prev = r.close > prevc if side == 'demand' else r.close < prevc
        form = form_of(V, kk, side)
        if not (dominant and beyond_prev and form): continue
        # the candidate commitment candle
        cand = dict(ts=V.index[kk], form=form, handover=hov, push=None if push is None else V.index[push])
        if rb is None: res['log'].append(('no refined base', cand)); best_reason = 'wait: no refined base'; continue
        blo, bhi = rb['band']
        into = r.low <= bhi and r.high >= blo
        inv = min(blo, V.low.min()) if side == 'demand' else max(bhi, V.high.max())
        bad = (r.close < a['dist']) if side == 'demand' else (r.close > a['dist'])
        cand.update(base=rb, into_base=bool(into), inv=float(inv))
        if bad: continue
        if not into: res['log'].append(('not into refined base', cand)); continue
        if hov is None:
            res['log'].append(('no handover', cand)); best_reason = 'no trade: absorption' if absorb else 'wait: no handover'; continue
        # volume comparison (FUT near-month): approach-leg candles + visit's opposite-side candles
        excl = {V.index[kk]} | ({V.index[push]} if push is not None else set())
        comp = list(A.index) + [V.index[j] for j in range(kk) if is_opp_candle(V.iloc[j], side)]
        comp = [t for t in comp if t not in excl]
        if V.index[kk] not in FV.index or any(t not in FV.index for t in comp):
            cand['vol'] = None
            j, lvl, swts = choch_5m(sym, side, V, ap['ts'], kk)
            cand.update(choch=None if j is None else V.index[j], choch_lvl=lvl, choch_sw=swts)
            res['log'].append(('FUT volume missing', cand))
            if j is not None:   # every other condition present: the method still says no entry (data problem)
                res.update(verdict='SET_NO_VOL', entry=cand, entry_px=float(r.close), inv=float(inv), target=float(ap['p']), end=V.index[kk])
                return res
            best_reason = 'no entry: FUT volume missing (data problem)'; continue
        cv = float(FV.loc[V.index[kk]]); avg = float(FV.loc[comp].mean())
        cand.update(vol=cv, vol_avg=avg, n_comp=len(comp))
        if not cv > avg:
            res['log'].append(('commitment on low volume', cand)); best_reason = 'wait: commitment on low volume'; continue
        j, lvl, swts = choch_5m(sym, side, V, ap['ts'], kk)
        cand.update(choch=None if j is None else V.index[j], choch_lvl=lvl, choch_sw=swts)
        if j is None:
            res['log'].append(('5M still against the trade', cand)); best_reason = 'no trade: 5M still against the trade'; continue
        res.update(verdict='ENTER', entry=cand, entry_px=float(r.close), inv=float(inv), target=float(ap['p']), end=V.index[kk])
        return res
    else:
        res['verdict'] = best_reason or 'data ended'
        res['end'] = F.index[last]
    if 'verdict' not in res: res['verdict'] = best_reason or 'visit ended'
    return res


def outcome(res):
    """Our measurement (not a rule): after the entry, which comes first - the impulse end (target) traded, or a close
    beyond the invalidation. 5M bars first, then 15M bars after the 5M data ends."""
    sym, side = res['area']['sym'], res['area']['side']
    F = load(sym, '5M'); M = load(sym, '15M'); t0 = res['entry']['ts']
    tgt, inv = res['target'], res['inv']
    fwd = F[F.index > t0]
    tail = M[M.index >= (fwd.index[-1] + BAR['5M'] if len(fwd) else t0 + BAR['5M'])]
    for df in (fwd, tail):
        for ts, r in df.iterrows():
            if side == 'demand':
                if r.close < inv: return 'failed', ts
                if r.high >= tgt: return 'held', ts
            else:
                if r.close > inv: return 'failed', ts
                if r.low <= tgt: return 'held', ts
    return 'open', None


def read_visit_15m(a, vstart_ts):
    """Context-only reading of a visit on 15M (used where the 5M trigger data and FUT volume are absent):
    handover form seen, absorption, and how the visit ended (moved away by structure / area broken)."""
    sym, side = a['sym'], a['side']; M = load(sym, '15M'); lo, hi = sorted([a['dist'], a['prox']])
    s = M.index.get_loc(vstart_ts); forms = []; absorb = False
    for k in range(s, len(M)):
        now = M.index[k] + BAR['15M']
        if not area_alive(a, now):
            return dict(end=M.index[k], how='area broken', forms=forms, absorb=absorb)
        V = M.iloc[s:k + 1]
        if len(V) > 1:
            h, p, ab = handover(V, side, len(V) - 1)
            if h and h not in forms: forms.append(h)
            ext = int(np.argmin(V.low.values)) if side == 'demand' else int(np.argmax(V.high.values))
            absorb = ab and all(lo <= x <= hi for x in V.close.values[ext:])
        t_away = 'H' if side == 'demand' else 'L'
        away = [p for p in piv(sym, '15M') if p['t'] == t_away and p['ts'] >= vstart_ts and closed_at('15M', p['cts'], now) and
                (M.iloc[p['i']].low > hi if side == 'demand' else M.iloc[p['i']].high < lo)]
        if away:
            return dict(end=M.index[k], how='moved away', forms=forms, absorb=absorb, away=away[0])
    return dict(end=M.index[-1], how='data ended', forms=forms, absorb=absorb)
