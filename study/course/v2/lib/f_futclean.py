"""f_futclean.py - near-month FUT 5M (OHLCV) for the v2 chapters that need futures volume (Ch26 entry reader, Ch16 ORB / VWAP / flag).

Why: v2/data/*_FUT_5M_merged.csv carries no contract column, and a check against the spot index shows bars of more than one
contract inside the same session (two basis levels that alternate bar by bar, plus bars with close = spot and volume 0), and,
before the September expiry, a basis and a volume level that match the next-month contract, not the near-month one
(see check_merged()). The method needs near-month volume only, never mixed or summed.
So this loader takes only stored files that carry a contract label, and keeps a bar only when its label is the near-month
contract on that bar's date. Bars of the merged file are not used.
Data-quality check only; no reading rule lives here.
"""
import os, re, glob
import pandas as pd

TD = '/home/claude/trade-data'
# contract-labelled front-contract files (never the *_all files, which mix two contracts); later entries win on a duplicate bar
SOURCES = {
    'NIFTY': ['futures_volume/oe_futures_5min_NIFTY.parquet', 'futures/oe_futures_5min_NIFTY.parquet',
              'live_export/2026-10-13/oe_futures_5min_NIFTY.parquet', 'live_export/2026-10-13-eod/oe_futures_5min_NIFTY.parquet',
              'live_export/2026-10-13-fut45/oe_futures_5min_NIFTY.parquet'],
    'BANKNIFTY': ['futures_volume/oe_futures_5min_BANKNIFTY.parquet', 'live_export/2026-10-13/oe_futures_5min_BANKNIFTY.parquet',
                  'live_export/2026-10-13-eod/oe_futures_5min_BANKNIFTY.parquet', 'live_export/2026-10-13-fut45/oe_futures_5min_BANKNIFTY.parquet',
                  'banknifty/vps_history/2026-10-21_2337/BANKNIFTY_FUT_5M.csv.gz'],
}
MON = {m: i for i, m in enumerate(['JAN', 'FEB', 'MAR', 'APR', 'MAY', 'JUN', 'JUL', 'AUG', 'SEP', 'OCT', 'NOV', 'DEC'], 1)}
_c = {}


def _expiry(label):
    m = re.search(r'(\d{1,2}) ([A-Z]{3}) (\d{2})$', label.strip())
    return pd.Timestamp(2000 + int(m.group(3)), MON[m.group(2)], int(m.group(1)))


def _last_tuesday(year, month):
    d = pd.Timestamp(year, month, 1) + pd.offsets.MonthEnd(0)
    return d - pd.Timedelta(days=(d.weekday() - 1) % 7)


def _read(path):
    p = os.path.join(TD, path)
    d = pd.read_parquet(p) if p.endswith('.parquet') else pd.read_csv(p)
    d['timestamp'] = pd.to_datetime(d['timestamp']); return d


def near_month(sym):
    """Near-month FUT 5M bars from the labelled files: OHLCV indexed by timestamp, plus the QA counts."""
    if sym in _c: return _c[sym]
    parts = []; qa = dict(files=[], dup_disagree=0)
    for k, f in enumerate(SOURCES[sym]):
        d = _read(f); exp = d['contract'].map(_expiry)
        # near-month on the bar's date: the contract expires on or after the date, and the previous monthly expiry
        # (last Tuesday of the month before the contract month) is before the date
        prev = exp.map(lambda e: _last_tuesday(e.year if e.month > 1 else e.year - 1, e.month - 1 if e.month > 1 else 12))
        day = d['timestamp'].dt.normalize()
        ok = (day <= exp) & (day > prev)
        qa['files'].append(dict(file=f, rows=int(len(d)), near_month_rows=int(ok.sum()), contracts=sorted(d['contract'].unique().tolist())))
        d = d[ok].assign(_k=k); parts.append(d)
    a = pd.concat(parts).sort_values(['timestamp', '_k'])
    g = a.groupby('timestamp')
    qa['dup_disagree'] = int((g['volume'].nunique() > 1).sum())          # usually a snapshot that ended inside a bar
    a = a.drop_duplicates('timestamp', keep='last').set_index('timestamp')[['open', 'high', 'low', 'close', 'volume']].astype(float)
    days = sorted(set(a.index.normalize()))
    qa.update(days=len(days), first=str(days[0].date()), last=str(days[-1].date()))
    _c[sym] = (a, qa)
    return _c[sym]


def check_merged(sym, spot_close):
    """QA of v2/data/<sym>_FUT_5M_merged.csv against the spot close (series indexed by timestamp) and the labelled
    near-month bars. Returns per-day counts: bars, bars equal to the labelled near-month bar, bars that differ from it,
    bars with no labelled bar, basis median, volume median."""
    m = pd.read_csv(f'{TD}/research/course/v2/data/{sym}_FUT_5M_merged.csv', parse_dates=['timestamp']).set_index('timestamp')
    nm, _ = near_month(sym)
    out = {}
    for day, g in m.groupby(m.index.normalize()):
        j = g.join(nm, rsuffix='_nm', how='left')
        has = j['close_nm'].notna()
        same = has & (j['close'] - j['close_nm']).abs().lt(0.01) & (j['volume'] == j['volume_nm'])
        b = (g['close'] - spot_close.reindex(g.index)).dropna()
        out[str(day.date())] = dict(bars=int(len(g)), same_as_near_month=int(same.sum()), differ=int((has & ~same).sum()),
                                    no_label=int((~has).sum()), basis_med=None if b.empty else round(float(b.median()), 1),
                                    vol_med=float(g['volume'].median()))
    return out
