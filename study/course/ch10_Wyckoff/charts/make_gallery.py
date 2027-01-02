"""Chapter 10 gallery: real NIFTY futures (with volume) and BANKNIFTY (price only) trading ranges, events labelled.
Event bars are snapped by code to the true swing extreme (+-3 bars) of the date given; the volume label printed on
the chart (vol N.Nx = volume / previous 20-bar average) is computed, not typed, so the reader can check every claim."""
from wylib import *
import json

N = load_csv('NIFTY_FUT_D.csv'); NW = weekly(N)
B = load_csv('BANKNIFTY_D.csv')
GOUT = HERE + 'gallery/'
MF = []
GRN, RED = UP, DN


def v(d, t, k, win=3):
    i = snap(d, t, k, win); return float(d.high.iloc[i] if k == 'H' else d.low.iloc[i])


CONCEPT = {'ACC_D_2023.png': 'chart_acc_real.png', 'DIST_D_2019.png': 'chart_dist_real.png',
           'REACC_D_2023a.png': 'chart_reacc_real.png', 'FAIL_D_2022.png': 'chart_redist_real.png'}


def item(fname, d, a, b, title, ev, lv, ph, label, tf, date, outcome, cap, badge=None, **kw):
    if fname in CONCEPT:   # used on a concept slide instead of the gallery
        out = wchart(CONCEPT[fname], d, a, b, title, ev, lv, ph, out=HERE, badge=badge, **kw)
        print(CONCEPT[fname], out); return
    out = wchart(fname, d, a, b, title, ev, lv, ph, out=GOUT, badge=badge, **kw)
    print(fname, out)
    MF.append(dict(file=fname, label=label, tf=tf, date=date, outcome=outcome, caption_mr=cap,
                   badge_mr=None if outcome == 'held' else 'वाचन चुकले (Failed)', events=[[e[0], str(e[1].date()), e[2], e[3]] for e in out]))


G = dict(gold=True)
# 1 Accumulation 2020 (V-type)
sc, ar = v(N, '2020-03-24', 'L'), v(N, '2020-03-27', 'H')
item('ACC_D_2020.png', N, '2020-02-20', '2020-05-08', 'NIFTY FUT · Daily · Accumulation after the 2020 crash (V-type)',
     [('PS', '2020-03-13', 'L'), ('SC', '2020-03-24', 'L'), ('AR', '2020-03-27', 'H'), ('ST', '2020-04-03', 'L', G),
      ('SOS', '2020-04-09', 'H', dict(exact=True)), ('LPS', '2020-04-16', 'L')],
     [(ar, '2020-03-24', None, RED, f'Creek (AR high) {fmt(ar)}'), (sc, '2020-03-24', None, GRN, f'Support (SC low) {fmt(sc)}')],
     [('A', '2020-03-12', '2020-04-03'), ('D', '2020-04-06', '2020-04-30')],
     'Accumulation', 'Daily', '2020-03-24', 'held',
     'सर्वात जास्त व्हॉल्यूम PS ला (3.2x); SC कमी व्हॉल्यूमवर (थकवा), ST अजून कमी व्हॉल्यूमवर आणि उंच तळ. Phase B/C अगदी लहान (V आकार).')
# 2 Accumulation 2019
sc, ar = v(N, '2019-08-05', 'L'), v(N, '2019-08-09', 'H')
item('ACC_D_2019.png', N, '2019-07-15', '2019-10-25', 'NIFTY FUT · Daily · Accumulation 2019 (Phase C test above the low)',
     [('SC', '2019-08-05', 'L'), ('AR', '2019-08-09', 'H'), ('ST as SOW', '2019-08-23', 'L'), ('ST', '2019-09-04', 'L'),
      ('Test (Phase C)', '2019-09-19', 'L', G), ('SOS (news gap)', '2019-09-20', 'H', dict(exact=True)), ('BU / LPS', '2019-10-09', 'L')],
     [(ar, '2019-08-05', None, RED, f'Creek {fmt(ar)}'), (v(N, '2019-08-23', 'L'), '2019-08-05', None, GRN, f'Range low {fmt(v(N, "2019-08-23", "L"))}')],
     [('A', '2019-08-05', '2019-08-22'), ('B', '2019-08-23', '2019-09-13'), ('C', '2019-09-16', '2019-09-19'), ('D', '2019-09-20', '2019-10-09'), ('E', '2019-10-10', '2019-10-25')],
     'Accumulation', 'Daily', '2019-09-19', 'held',
     'Phase C ची चाचणी तळ न मोडता कमी व्हॉल्यूमवर (0.9x); SOS बातमीच्या गॅपवर (2.8x); BU क्रीकवर टिकला.')
# 3 Accumulation 2022 Feb-Mar (spring with volume)
sc, ar = v(N, '2022-02-24', 'L'), v(N, '2022-02-28', 'H', 2)
item('ACC_D_2022a.png', N, '2022-02-07', '2022-04-12', 'NIFTY FUT · Daily · Accumulation with a high-volume Spring (2022)',
     [('SC', '2022-02-24', 'L'), ('AR', '2022-02-28', 'H', dict(exact=True)), ('Spring', '2022-03-08', 'L', G),
      ('SOS', '2022-03-10', 'H', dict(exact=True)), ('LPS', '2022-03-15', 'L', dict(exact=True)), ('BU', '2022-03-28', 'L')],
     [(ar, '2022-02-24', None, RED, f'Creek {fmt(ar)}'), (sc, '2022-02-24', None, GRN, f'SC low {fmt(sc)}')],
     [('A', '2022-02-24', '2022-03-03'), ('C', '2022-03-04', '2022-03-09'), ('D', '2022-03-10', '2022-03-28'), ('E', '2022-03-29', '2022-04-12')],
     'Accumulation', 'Daily', '2022-03-08', 'held',
     'स्प्रिंग SC च्या खाली जास्त व्हॉल्यूमवर (1.4x) आणि लगेच परत; दोन दिवसांत भाव क्रीकपर्यंत (SOS).')
# 4 Accumulation 2022 Jun-Jul
sc, ar = v(N, '2022-06-20', 'L'), v(N, '2022-06-27', 'H')
item('ACC_D_2022b.png', N, '2022-06-01', '2022-08-05', 'NIFTY FUT · Daily · Accumulation June-July 2022',
     [('SC', '2022-06-16', 'L', dict(exact=True)), ('AR', '2022-06-27', 'H'), ('ST', '2022-07-01', 'L', G),
      ('SOS', '2022-07-07', 'H', dict(exact=True)), ('LPS / BU', '2022-07-14', 'L')],
     [(ar, '2022-06-16', None, RED, f'Creek {fmt(ar)}'), (sc, '2022-06-16', None, GRN, f'Support {fmt(sc)}')],
     [('A', '2022-06-16', '2022-06-27'), ('C', '2022-06-28', '2022-07-01'), ('D', '2022-07-04', '2022-07-14'), ('E', '2022-07-15', '2022-08-05')],
     'Accumulation', 'Daily', '2022-07-01', 'held',
     'SC ला व्हॉल्यूम 1.7x; ST उंच तळावर; SOS ने क्रीक ओलांडले आणि परतीत (BU) भाव क्रीकजवळ टिकला.')
# 5 Accumulation 2023 Mar
sc, ar = v(N, '2023-03-16', 'L', 1), v(N, '2023-03-23', 'H', 1)
item('ACC_D_2023.png', N, '2023-02-27', '2023-04-21', 'NIFTY FUT · Daily · Accumulation March 2023 (Spring + test)',
     [('PS', '2023-03-13', 'L', dict(exact=True)), ('SC', '2023-03-16', 'L', dict(exact=True)), ('AR', '2023-03-17', 'H', dict(exact=True)), ('Spring', '2023-03-20', 'L', dict(exact=True)),
      ('Test', '2023-03-28', 'L', G), ('SOS', '2023-03-31', 'H', dict(exact=True)), ('LPS', '2023-04-20', 'L')],
     [(ar, '2023-03-13', None, RED, f'Creek {fmt(ar)}'), (v(N, '2023-03-16', 'L', 0), '2023-03-13', None, GRN, f'SC area low {fmt(v(N, "2023-03-16", "L", 0))}')],
     [('A', '2023-03-13', '2023-03-17'), ('C', '2023-03-20', '2023-03-29'), ('D', '2023-03-31', '2023-04-13'), ('E', '2023-04-17', '2023-04-21')],
     'Accumulation', 'Daily', '2023-03-28', 'held',
     'PS ला व्हॉल्यूम 1.8x, SC 1.4x; स्प्रिंग SC तळाखाली; चाचणी (Test) उंच तळावर कमी व्हॉल्यूमवर (0.9x) - मग गॅप-अप SOS.')
# 6 Reaccumulation 2023 Jul-Sep
ar, bc = v(N, '2023-08-03', 'L'), v(N, '2023-07-20', 'H')
item('REACC_D_2023a.png', N, '2023-07-03', '2023-09-20', 'NIFTY FUT · Daily · Reaccumulation July-Sept 2023',
     [('BC', '2023-07-20', 'H'), ('AR', '2023-08-03', 'L'), ('ST', '2023-08-09', 'H'), ('Spring', '2023-08-25', 'L', dict(exact=True)),
      ('Test', '2023-08-31', 'L', G), ('SOS', '2023-09-01', 'H', dict(exact=True)), ('Markup', '2023-09-15', 'H', dict(vr=False))],
     [(bc, '2023-07-20', None, RED, f'Range high {fmt(bc)}'), (ar, '2023-07-20', None, GRN, f'AR low {fmt(ar)}')],
     [('A', '2023-07-20', '2023-08-09'), ('B', '2023-08-10', '2023-08-24'), ('C', '2023-08-25', '2023-08-31'), ('D', '2023-09-01', '2023-09-08'), ('E', '2023-09-11', '2023-09-20')],
     'Reaccumulation', 'Daily', '2023-08-31', 'held',
     'तेजीतला विराम: AR ला व्हॉल्यूम 1.6x, स्प्रिंग आणि चाचणी AR तळाखाली थोडेच आणि सामान्य व्हॉल्यूमवर; मग नवा उच्चांक.')
# 7 Reaccumulation 2023 Sep-Dec (shakeout)
ar, bc = v(N, '2023-10-04', 'L'), v(N, '2023-09-15', 'H')
item('REACC_D_2023b.png', N, '2023-09-01', '2023-12-08', 'NIFTY FUT · Daily · Reaccumulation with a deep shakeout (2023)',
     [('BC', '2023-09-15', 'H'), ('AR', '2023-10-04', 'L'), ('ST', '2023-10-12', 'H'), ('Shakeout', '2023-10-26', 'L', G),
      ('Test', '2023-11-10', 'L'), ('SOS', '2023-11-16', 'H', dict(exact=True)), ('JAC', '2023-12-04', 'H', dict(exact=True))],
     [(bc, '2023-09-15', None, RED, f'Range high {fmt(bc)}'), (ar, '2023-09-15', None, GRN, f'AR low {fmt(ar)}')],
     [('A', '2023-09-15', '2023-10-12'), ('B', '2023-10-13', '2023-10-20'), ('C', '2023-10-23', '2023-11-10'), ('D', '2023-11-13', '2023-12-01'), ('E', '2023-12-04', '2023-12-08')],
     'Reaccumulation', 'Daily', '2023-10-26', 'held',
     'शेकआउट AR तळाच्या खूप खाली (1.2x व्हॉल्यूम, रुंद कँडल) - पण भाव परत रेंजमध्ये आला; चाचणी उंच तळावर, मग नवा उच्चांक.')
# 8 Distribution 2019
ar, bc = v(N, '2019-06-19', 'L'), v(N, '2019-06-03', 'H')
item('DIST_D_2019.png', N, '2019-05-06', '2019-07-31', 'NIFTY FUT · Daily · Distribution May-July 2019',
     [('PSY', '2019-05-23', 'H'), ('BC', '2019-06-03', 'H'), ('AR', '2019-06-19', 'L'), ('ST / LPSY', '2019-07-04', 'H', G),
      ('SOW', '2019-07-08', 'L', dict(exact=True)), ('LPSY', '2019-07-17', 'H'), ('Markdown', '2019-07-24', 'L', dict(vr=False))],
     [(bc, '2019-05-23', None, RED, f'BC high {fmt(bc)}'), (ar, '2019-05-23', None, GRN, f'Ice (AR low) {fmt(ar)}')],
     [('A', '2019-05-23', '2019-06-19'), ('B', '2019-06-20', '2019-07-01'), ('C', '2019-07-02', '2019-07-04'), ('D', '2019-07-05', '2019-07-17'), ('E', '2019-07-18', '2019-07-31')],
     'Distribution', 'Daily', '2019-07-04', 'held',
     'PSY ला 2.6x व्हॉल्यूम आणि लांब वरची वात; ST/LPSY खालच्या उच्चांकावर अगदी कमी व्हॉल्यूमवर (0.6x) = मागणी नाही; मग Ice तुटला.')
# 9 Distribution 2020 Jan-Feb
ar, bc = v(N, '2020-02-03', 'L'), v(N, '2020-01-20', 'H')
item('DIST_D_2020.png', N, '2019-12-26', '2020-03-06', 'NIFTY FUT · Daily · Distribution before the 2020 fall',
     [('BC', '2020-01-20', 'H'), ('AR', '2020-02-03', 'L'), ('ST', '2020-02-14', 'H', G), ('LPSY', '2020-02-20', 'H'),
      ('SOW', '2020-02-28', 'L', dict(exact=True))],
     [(bc, '2020-01-14', None, RED, f'BC high {fmt(bc)}'), (ar, '2020-01-20', None, GRN, f'Ice (AR low) {fmt(ar)}')],
     [('A', '2020-01-14', '2020-02-03'), ('B', '2020-02-04', '2020-02-14'), ('C/D', '2020-02-17', '2020-02-21'), ('E', '2020-02-24', '2020-03-06')],
     'Distribution', 'Daily', '2020-02-14', 'held',
     'AR ला व्हॉल्यूम 1.4x; परतीची रॅली BC पर्यंत पोहोचली नाही (खालचा उच्चांक), नंतर SOW ने Ice तोडला.')
# 10 Distribution 2021
ar, bc = v(N, '2021-10-29', 'L'), v(N, '2021-10-19', 'H')
item('DIST_D_2021.png', N, '2021-09-27', '2021-12-24', 'NIFTY FUT · Daily · Distribution Oct-Dec 2021',
     [('BC', '2021-10-19', 'H'), ('AR', '2021-10-29', 'L'), ('ST', '2021-11-15', 'H', G), ('SOW', '2021-11-29', 'L'),
      ('LPSY', '2021-12-13', 'H'), ('SOW', '2021-12-20', 'L')],
     [(bc, '2021-10-19', None, RED, f'BC high {fmt(bc)}'), (ar, '2021-10-19', None, GRN, f'Ice (AR low) {fmt(ar)}')],
     [('A', '2021-10-19', '2021-11-01'), ('B/C', '2021-11-02', '2021-11-16'), ('D', '2021-11-17', '2021-12-13'), ('E', '2021-12-14', '2021-12-24')],
     'Distribution', 'Daily', '2021-11-15', 'held',
     'ST खालचा उच्चांक कमी व्हॉल्यूमवर (0.7x); SOW जास्त व्हॉल्यूमवर (1.5x); LPSY तुटलेल्या Ice खाली परत अडला.')
# 11 Redistribution 2022-23
ar, bc = v(N, '2022-12-23', 'L'), v(N, '2022-12-01', 'H')
item('REDIST_D_2023.png', N, '2022-11-21', '2023-03-24', 'NIFTY FUT · Daily · Distribution Dec 2022 - Mar 2023',
     [('BC', '2022-12-01', 'H'), ('AR', '2022-12-23', 'L'), ('ST', '2022-12-30', 'H'), ('SOW', '2023-02-01', 'L', dict(exact=True)),
      ('LPSY', '2023-02-16', 'H', G), ('SOW', '2023-02-28', 'L'), ('Markdown', '2023-03-20', 'L', dict(vr=False, exact=True))],
     [(bc, '2022-12-01', None, RED, f'BC high {fmt(bc)}'), (ar, '2022-12-01', None, GRN, f'Ice (AR low) {fmt(ar)}')],
     [('A', '2022-12-01', '2022-12-30'), ('B', '2023-01-02', '2023-01-31'), ('D', '2023-02-01', '2023-02-17'), ('E', '2023-02-20', '2023-03-24')],
     'Distribution', 'Daily', '2023-02-16', 'held',
     'SOW दिवशी व्हॉल्यूम 2.3x; LPSY रॅली कमी व्हॉल्यूमवर (0.7x) Ice खाली अडली; मग नवीन नीचांक.')
# 12 Failure: range after decline (looked like accumulation) broke down = redistribution
lo, hi = v(N, '2022-05-12', 'L'), v(N, '2022-06-03', 'H')
item('FAIL_D_2022.png', N, '2022-04-18', '2022-06-24', 'NIFTY FUT · Daily · Range after a fall that broke DOWN (2022)',
     [('SC?', '2022-05-12', 'L'), ('AR?', '2022-05-23', 'H'), ('ST?', '2022-05-26', 'L'), ('UT / LPSY', '2022-06-03', 'H', G),
      ('SOW', '2022-06-13', 'L', dict(exact=True)), ('SC (new)', '2022-06-17', 'L', dict(exact=True))],
     [(hi, '2022-05-12', None, RED, f'Range high {fmt(hi)}'), (lo, '2022-05-12', None, GRN, f'Range low {fmt(lo)}')],
     [],
     'Redistribution', 'Daily', '2022-06-13', 'failed',
     'घसरणीनंतरची रेंज संचय वाटली, पण आधार तुटला (SOW): ही पुनर्वितरण (Redistribution) ठरली. लेबल नंतरच पक्के होते.')
# 13 Failure: Spring/SOS read in Dec 2021 - Jan 2022 failed below the BC
item('FAIL_D_2022b.png', N, '2021-12-01', '2022-03-04', 'NIFTY FUT · Daily · "Spring" read that failed (Dec 2021 - Feb 2022)',
     [('Spring?', '2021-12-20', 'L'), ('SOS?', '2022-01-18', 'H', G), ('SOW', '2022-01-25', 'L'), ('Lower low', '2022-02-24', 'L', dict(vr=False))],
     [(18594, None, None, RED, 'Oct BC high 18,594'), (v(N, '2021-10-29', 'L'), None, None, GRN, f'Old Ice {fmt(v(N, "2021-10-29", "L"))}')],
     [],
     'Distribution', 'Daily', '2022-01-18', 'failed',
     '20 डिसें. चा तळ स्प्रिंग वाटला आणि रॅली SOS सारखी दिसली, पण भाव जुन्या Ice/BC भागात अडला आणि पुन्हा खाली गेला.')
# 14 Weekly: distribution then accumulation 2021-22
w = NW
item('CYCLE_W_2021_22.png', w, '2021-07-01', '2023-01-31', 'NIFTY FUT · Weekly · Distribution (2021) then Accumulation (2022)',
     [('BC', '2021-10-22', 'H', dict(win=1)), ('AR', '2021-11-05', 'L'), ('SOW', '2022-03-11', 'L'), ('LPSY', '2022-04-08', 'H'),
      ('SC', '2022-06-17', 'L'), ('AR', '2022-07-01', 'H', dict(exact=True)), ('SOS', '2022-08-19', 'H'), ('LPS', '2022-10-01', 'L')],
     [], [], 'Distribution', 'Weekly', '2022-06-17', 'held',
     'साप्ताहिक चार्टवर पूर्ण चक्र: वर वितरण, खाली घसरण, जून 2022 मध्ये SC आणि संचय, मग तेजी.', snapwin=2, xfmt='%b %y')
# 15 BANKNIFTY accumulation 2025 (price only)
sc, cr = v(B, '2025-01-13', 'L'), v(B, '2025-02-07', 'H')
item('ACC_BN_D_2025.png', B, '2024-12-16', '2025-04-30', 'BANKNIFTY · Daily · Accumulation Jan-Apr 2025 (no volume data)',
     [('SC', '2025-01-13', 'L', dict(exact=True)), ('AR', '2025-01-20', 'H'), ('ST', '2025-01-27', 'L', dict(exact=True)), ('UA', '2025-02-07', 'H'),
      ('ST', '2025-03-03', 'L', dict(exact=True)), ('Spring', '2025-03-11', 'L', G), ('SOS', '2025-03-25', 'H'), ('BU (deep)', '2025-04-07', 'L', dict(exact=True))],
     [(cr, '2025-01-13', None, RED, f'Creek {fmt(cr)}'), (sc, '2025-01-13', None, GRN, f'SC low {fmt(sc)}')],
     [('A', '2025-01-13', '2025-01-28'), ('B', '2025-01-29', '2025-03-07'), ('C', '2025-03-10', '2025-03-13'), ('D', '2025-03-17', '2025-04-11'), ('E', '2025-04-15', '2025-04-30')],
     'Accumulation', 'Daily', '2025-03-11', 'held',
     'फक्त भावावरून वाचन (इंडेक्सला व्हॉल्यूम नाही): स्प्रिंग जुन्या तळाखाली थोडे आणि लगेच परत; SOS ने क्रीक ओलांडले; BU खोल गेला तरी स्प्रिंगवर टिकला.')
# 16 BANKNIFTY distribution 2026 (price only)
ar, bc, ice = v(B, '2026-02-06', 'L'), v(B, '2026-02-03', 'H'), v(B, '2026-02-01', 'L', 1)
item('DIST_BN_D_2026.png', B, '2026-01-05', '2026-04-08', 'BANKNIFTY · Daily · Distribution Jan-Mar 2026 (no volume data)',
     [('BC', '2026-02-03', 'H', dict(exact=True)), ('AR', '2026-02-06', 'L', dict(exact=True)), ('ST', '2026-02-19', 'H', G),
      ('SOW', '2026-03-04', 'L'), ('LPSY', '2026-03-18', 'H'), ('Markdown', '2026-04-02', 'L')],
     [(bc, '2026-01-12', None, RED, f'BC high {fmt(bc)}'), (ice, '2026-01-12', None, GRN, f'Range low (Ice) {fmt(ice)}')],
     [], 'Distribution', 'Daily', '2026-02-19', 'held',
     'फक्त भावावरून वाचन: BC नंतर ST ने तोच उच्चांक पुन्हा तपासला आणि अपयशी; SOW ने रेंजचा तळ (Ice) तोडला; LPSY खालच्या उच्चांकावर.')

# 17 Failure: breakout above the range slipped back inside (2024)
hi, lo = v(N, '2024-01-15', 'H'), v(N, '2024-01-24', 'L')
item('FAIL_D_2024.png', N, '2023-12-11', '2024-03-15', 'NIFTY FUT · Daily · Breakout that slipped back into the range (2024)',
     [('Shakeout', '2023-12-21', 'L', dict(exact=True)), ('Range high', '2024-01-16', 'H', dict(vr=False)), ('Spring', '2024-01-24', 'L'),
      ('SOS? breakout', '2024-02-02', 'H', G), ('Back inside = UT', '2024-02-14', 'L'), ('Later markup', '2024-03-07', 'H', dict(vr=False))],
     [(hi, '2024-01-01', None, RED, f'Range high {fmt(hi)}'), (lo, '2024-01-01', None, GRN, f'Spring low {fmt(lo)}')],
     [], 'Reaccumulation', 'Daily', '2024-02-02', 'failed',
     'रेंजच्या वर ब्रेकआउट (1.5x व्हॉल्यूम) पण भाव पुन्हा आत आला: ब्रेकआउटवर घेतलेली एंट्री अडकली. नंतर रेंज वरच सुटली - म्हणून ब्रेकआउटच्या परतीची (BU) वाट पाहा.')
# 18 Weekly accumulation 2020
item('ACC_W_2020.png', NW, '2019-11-01', '2020-12-31', 'NIFTY FUT · Weekly · Accumulation after the 2020 crash',
     [('PS', '2020-03-13', 'L', dict(exact=True)), ('SC', '2020-03-27', 'L', dict(exact=True)), ('AR', '2020-04-30', 'H', dict(exact=True)), ('ST', '2020-05-22', 'L'),
      ('SOS', '2020-06-05', 'H', dict(exact=True)), ('LPS', '2020-06-26', 'L'), ('Markup', '2020-11-27', 'H', dict(vr=False))],
     [], [], 'Accumulation', 'Weekly', '2020-03-27', 'held',
     'साप्ताहिक चार्टवर संचय: PS (3.0x) आणि SC (2.0x) आठवड्यांत सर्वाधिक व्हॉल्यूम; ST ला SC पेक्षा कमी व्हॉल्यूम; मग वर्षभर तेजी.', snapwin=2, xfmt='%b %y')

json.dump(MF, open(GOUT + 'manifest.json', 'w'), ensure_ascii=False, indent=1)
print(len(MF))
