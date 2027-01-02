"""Chapter 11 gallery: real swings found by scan_swings.py (ATP zig-zag, 3 x ATR14), wick-to-wick levels, outcome measured by code."""
from fibchart import *

GOUT = HERE + 'gallery/'
MF = []
LEVEL_MR = {0.382: '38.2%', 0.5: '50%', 0.618: '61.8%', 0.786: '78.6%'}


def after_c(sw, cap=None):
    d = data(sw['sym'], sw['tf']); a, b, c, ic = sw['a'], sw['b'], sw['c'], sw['ic']; up = b > a
    best, bi, hit = None, None, {}
    last = len(d) if cap is None else min(len(d), cap + 1)
    for m in range(ic + 1, last):
        if (up and d.low.iloc[m] < c) or (not up and d.high.iloc[m] > c): break
        v = d.high.iloc[m] if up else d.low.iloc[m]
        if best is None or (up and v > best) or (not up and v < best): best, bi = v, m
        for r in (1.272, 1.618, 2.618):
            t = a + r * (b - a)
            if r not in hit and ((up and v >= t) or (not up and v <= t)): hit[r] = m
    return best, bi, hit


def held(key, label, cap, tfn=None, exts=(1.272, 1.618)):
    sym, tf, A = key; sw = find(sym, tf, A)
    capw = sw['ic'] + max(int(1.6 * (sw['ib'] - sw['ia'])), 15)
    best, bi, hit = after_c(sw, capw)
    top = max([r for r in hit if r in exts], default=None)
    k = hit[top] if top else bi
    txt = (f'Ext {top*100:.1f}% reached' if top else 'Move resumed beyond B')
    fn = f"{label.replace('%','').replace('.','')}_{tf}_{sym}_{A[:10].replace('-','')}.png"
    title = f"{sym} · {TFN[tf]} · Pullback held near {label} retracement"
    fibchart(GOUT + fn, sw, title, exts=exts, outcome_text=(k, txt, 'H' if sw['up'] else 'L'),
             end_pos=min(len(data(sym, tf)) - 1, k + max(4, (sw['ib'] - sw['ia']) // 3)))
    cap = cap + ('; पुढे भाव %s%% विस्तारापर्यंत (Extension) गेला.' % (f'{top*100:.1f}') if top else '; नंतर भाव B च्या पलीकडे गेला.')
    MF.append(dict(file=fn, label=label, tf=TFN[tf], date=A[:10], outcome='held', caption_mr=cap,
                   depth=sw['depth'], ext_reached=top, a=sw['a'], b=sw['b'], c=sw['c']))
    print(fn, sw['depth'], top, sw['A'], sw['C'])


def failed(key, label, cap):
    sym, tf, A = key; sw = find(sym, tf, A)
    d = data(sym, tf); up = sw['b'] > sw['a']
    ie = next(m for m in range(sw['ib'] + 1, len(d)) if (up and d.low.iloc[m] < sw['a']) or (not up and d.high.iloc[m] > sw['a']))
    fn = f"FAIL_{tf}_{sym}_{A[:10].replace('-','')}.png"
    title = f"{sym} · {TFN[tf]} · Levels did not hold: the swing origin broke"
    fibchart(GOUT + fn, sw, title, ext=False, show_c=False,
             outcome_text=(ie, 'Beyond A: swing invalid', 'L' if sw['up'] else 'H', DN), end_pos=min(len(d) - 1, ie + 6))
    MF.append(dict(file=fn, label=label, tf=TFN[tf], date=A[:10], outcome='failed', caption_mr=cap, depth=sw['depth'], a=sw['a'], b=sw['b'], c=sw['c']))
    print(fn, sw['depth'], sw['A'], sw['end'])


held(('NIFTY', 'W', '2016-12-30'), '38.2%', 'साप्ताहिक मोठ्या तेजीनंतरचा पुलबॅक फक्त 37% वर थांबला: उथळ पुलबॅक = मजबूत ट्रेंड')
held(('BANKNIFTY', 'D', '2025-04-07'), '38.2%', 'जोरदार तेजीनंतर पुलबॅक 38% वर थांबला')
held(('NIFTY', 'W', '2016-03-04'), '50%', 'साप्ताहिक: पुलबॅक नेमका 50% वर थांबला')
held(('NIFTY', 'D', '2020-05-18'), '50%', '2020 च्या तेजीतला पहिला पुलबॅक 51% वर थांबला')
held(('BANKNIFTY', '1H', '2026-07-24'), '50%', '1 तास, तेजीतला पुलबॅक 50% वर थांबला')
held(('NIFTY', 'D', '2022-01-18'), '61.8%', 'घसरणीतला पुलबॅक 63% वर अडला')
held(('BANKNIFTY', 'D', '2024-01-25'), '61.8%', 'दैनिक तेजीतला पुलबॅक 62.5% वर थांबला')
held(('BANKNIFTY', '15M', '2026-07-27'), '61.8%', '15 मिनिट, घसरणीत पुलबॅक 62% वर अडला')
held(('NIFTY', '15M', '2026-07-08'), '61.8%', '15 मिनिट, तेजीतला पुलबॅक 63% वर थांबला')
held(('NIFTY', '5M', '2026-09-17 13:35'), '61.8%', '5 मिनिट, लहान स्विंगवरही तेच तत्त्व: पुलबॅक 63.5% वर थांबला')
held(('NIFTY', 'D', '2020-01-20'), '78.6%', 'खोल पुलबॅक (77%) म्हणजे ट्रेंड कमकुवत असल्याची सूचना; तरीही B तुटल्यावर घसरण पुढे गेली')
failed(('NIFTY', 'D', '2018-06-28'), 'Failed', '61.8% आणि 78.6% दोन्ही तुटले आणि भाव A च्या खाली गेला: स्विंग संपला. कोणतीही पातळी हमी नसते.')
failed(('BANKNIFTY', 'D', '2023-08-16'), 'Failed', 'तेजीचा स्विंग: पुलबॅक सर्व पातळ्या ओलांडून A च्या खाली गेला; स्टॉप A खाली असता तर तोटा मर्यादित.')
failed(('NIFTY', '15M', '2026-09-11'), 'Failed', '15 मिनिट: 61.8-78.6% दरम्यान भाव थोडा थांबला, पण पुन्हा घसरून A च्या खाली गेला.')
failed(('BANKNIFTY', 'W', '2025-09-05'), 'Failed', 'साप्ताहिक: मोठ्या तेजीचा पुलबॅक 78.6% च्याही पुढे जाऊन A खाली गेला - मोठा ट्रेंड बदल.')

json.dump(MF, open(GOUT + 'manifest.json', 'w'), ensure_ascii=False, indent=1)
print(len(MF))
