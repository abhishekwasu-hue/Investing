# Ch14 gallery: price clusters (4+ levels from 2+ measures, built only from earlier swings) and what price did there.
import sys; sys.path.insert(0, '/home/claude/trade-data/research/course/v2/ch14_Price_Time_Clusters/charts')
from clchart import *
import json
OUT = '/home/claude/trade-data/research/course/v2/ch14_Price_Time_Clusters/charts/gallery/'
TFM = {'W': 'Weekly', 'D': 'Daily', '1H': '1 Hour', '15M': '15 Min'}
TFMR = {'W': 'साप्ताहिक', 'D': 'दैनिक', '1H': '1 तास', '15M': '15 मिनिट'}
# v2: examples FOUND by scanning D1 / D2 swings; cluster = 2+ levels from 2+ measures, band +-0.25 MR, anchor = last BOS impulse.
CANDS = scan_v2(); MF = []; used = set(); days = set()
order = []
for want in ['held', 'failed'] * 10:
    for I in CANDS:
        k = (I['sym'], I['tf'], want); dd = (I['sym'], str(I['df'].index[I['st'][0]])[:10])
        if I['out'] == want and k not in used and dd not in days:
            order.append(I); used.add(k); days.add(dd); break
    if len(order) >= 16: break
for I in CANDS:   # top up to at least 14 distinct cases
    if len(order) >= 16: break
    dd = (I['sym'], str(I['df'].index[I['st'][0]])[:10])
    if dd not in days: order.append(I); days.add(dd)
for n, I in enumerate(order):
    sym, tf = I['sym'], I['tf']; held = I['out'] == 'held'
    title = f"{sym} · {TFM[tf]} · Cluster {'held: swing ended inside' if held else 'not held: swing ended outside'}"
    d0 = str(I['df'].index[I['st'][0]])
    fn = f"CL_{tf}_{d0[:10].replace('-', '')}_{n}.png"
    m = cluster_chart(I, sym, tf, title, OUT + fn)
    tmr = f"; वेळेच्या {len(m['time_hits'])} खुणाही जवळ" if m['time_hits'] else ''
    zl, zh = m['zone']; through = (m['end_px'] < zl) if I['down'] else (m['end_px'] > zh)
    cap = (f"{sym} · {TFMR[tf]} · {m['n_levels']} पातळ्या, {m['n_sources']} मोजमापे: क्षेत्र {fmt(zl)}-{fmt(zh)}; " +
           (f"स्विंग {fmt(m['end_px'])} वर क्षेत्रातच संपला{tmr}" if held else (f"भाव क्षेत्र ओलांडून {fmt(m['end_px'])} पर्यंत गेला" if through else f"भाव क्षेत्रापर्यंत न पोहोचता {fmt(m['end_px'])} वर वळला")) + f" (स्विंग D{I['deg']})")
    m.update(file=fn, label='Cluster', tf=TFM[tf], date=m['start'], outcome='held' if held else 'failed', degree=I['deg'], sym=sym,
             badge_mr='क्षेत्र टिकले (Held)' if held else ('क्षेत्र तुटले (Failed)' if through else 'क्षेत्र गाठले नाही (Missed)'), caption_mr=cap)
    MF.append(m)
json.dump(MF, open(OUT + 'manifest.json', 'w'), indent=1, ensure_ascii=False)
print(len(MF), sum(m['outcome'] == 'held' for m in MF))
