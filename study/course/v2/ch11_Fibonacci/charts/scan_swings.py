"""Scan real NIFTY / BANKNIFTY swings: impulse A->B, pullback B->C, outcome after C. Used to pick examples and for the depth statistics."""
from fiblib import *
import json
SETS = [('NIFTY', 'D', 'NIFTY_D.csv'), ('NIFTY', 'W', 'NIFTY_W.csv'), ('NIFTY', '15M', 'NIFTY_15M.csv'), ('NIFTY', '5M', 'NIFTY_5M.csv'),
        ('BANKNIFTY', 'D', 'BANKNIFTY_D.csv'), ('BANKNIFTY', 'W', 'BANKNIFTY_W.csv'), ('BANKNIFTY', '1H', 'BANKNIFTY_1H.csv'), ('BANKNIFTY', '15M', 'BANKNIFTY_15M.csv')]
K = 3.0
def scan(sym, tf, f, k=K):
    d = load_csv(f); z = zigzag(d, k); out = []
    for j in range(len(z) - 2):
        (ia, a, ta), (ib, b, tb), (ic, c, tc) = z[j], z[j + 1], z[j + 2]
        up = b > a; depth = (b - c) / (b - a)
        # outcome after C: which comes first, beyond B (resume) or beyond A (fail)
        res = None; ie = None
        for m in range(ic + 1, len(d)):
            if (up and d.high.iloc[m] > b) or (not up and d.low.iloc[m] < b): res = 'resumed'; ie = m; break
            if (up and d.low.iloc[m] < a) or (not up and d.high.iloc[m] > a): res = 'broke_origin'; ie = m; break
        # max extension reached by the move after C, before C is broken (in units of AB from A)
        ext = None
        if res == 'resumed':
            mx = None
            for m in range(ic + 1, len(d)):
                if (up and d.low.iloc[m] < c) or (not up and d.high.iloc[m] > c): break
                v = d.high.iloc[m] if up else d.low.iloc[m]
                mx = v if mx is None else (max(mx, v) if up else min(mx, v))
            ext = (mx - a) / (b - a) if mx is not None else None
        out.append(dict(sym=sym, tf=tf, A=str(d.index[ia]), B=str(d.index[ib]), C=str(d.index[ic]), a=a, b=b, c=c, up=bool(up), depth=round(depth, 3),
                        res=res, end=str(d.index[ie]) if ie else None, ext=round(ext, 3) if ext else None, ia=ia, ib=ib, ic=ic))
    return out
if __name__ == '__main__':
    allr = []
    for s in SETS:
        r = scan(*s); allr += r
        dd = np.array([x['depth'] for x in r if x['tf'] in ('D', 'W', '15M', '5M', '1H')])
        print(s[0], s[1], len(r), 'median depth', np.median(dd).round(3) if len(dd) else None)
    json.dump(allr, open(HERE + 'swings.json', 'w'), indent=0)
