"""Ch25 practical test: 10 real charts, each as a question version (clean) and an answer version (annotated).
Examples were found by scan_exam.py and ch24 scanners; all levels are read from data_pack."""
import sys; sys.path.insert(0, '../../ch24_Top_Down_Analysis/charts')
from tdlib import *
O = '/home/claude/trade-data/research/course/ch25_Glossary_Final_Exam/charts/'
def L(y, name, col, ls='-', t0=None): return dict(y=y, col=col, ls=ls, label=f'{name} {fmtp(y)}', t0=t0)
def piv_tags(d, k):
    Hs, Ls = pivots(d, k); tags = []; ph = pl_ = None
    for i in sorted(Hs + Ls):
        if i in Hs:
            lab = 'H' if ph is None else ('HH' if d.high.iloc[i] > ph else 'LH'); ph = d.high.iloc[i]
            tags.append(dict(t=int(i), y=d.high.iloc[i], text=lab, col=UP if lab == 'HH' else DN if lab == 'LH' else GOLD))
        if i in Ls:
            lab = 'L' if pl_ is None else ('HL' if d.low.iloc[i] > pl_ else 'LL'); pl_ = d.low.iloc[i]
            tags.append(dict(t=int(i), y=d.low.iloc[i], text=lab, prefer='down', col=UP if lab == 'HL' else DN if lab == 'LL' else GOLD))
    pts = sorted([(i, d.high.iloc[i]) for i in Hs] + [(i, d.low.iloc[i]) for i in Ls])
    return tags, [((pts[k][0], pts[k][1]), (pts[k+1][0], pts[k+1][1]), GREY, ':') for k in range(len(pts)-1)]
Q, A = {}, {}
# Q1 trend
d1 = load('BANKNIFTY', 'D').loc['2024-10-15':'2025-01-31']; tg, ln = piv_tags(d1, 4)
Q[1] = dict(data=d1, sym='BANKNIFTY', tf='D', title='Q1 · BANKNIFTY · Daily · What is the trend at the right edge?', fmt='%d %b %y', tags=[dict(t=len(d1)-1, y=d1.close.iloc[-1], text='?', fs=14)], pad=4)
A[1] = dict(data=d1, sym='BANKNIFTY', tf='D', title='A1 · Downtrend: lower highs and lower lows', fmt='%d %b %y', tags=tg, lines=ln, pad=4)
# Q2 zone
Q[2] = dict(sym='BANKNIFTY', tf='D', start='2021-10-25', end='2021-12-21', title='Q2 · BANKNIFTY · Daily · Where is the supply zone? Which formation?', fmt='%d %b %y',
            tags=[dict(t='2021-12-08', y=37385, text='Price returns here')], pad=4)
A[2] = dict(sym='BANKNIFTY', tf='D', start='2021-10-25', end='2021-12-21', title='A2 · RBD supply: Rally - Base - Drop', fmt='%d %b %y',
            zones=[dict(t0='2021-11-24', lo=37362, hi=37892, col=DN, label='Supply 37,362–37,892')],
            tags=[dict(t='2021-11-23', y=36648, text='Leg-in (rally)', prefer='down'), dict(t='2021-11-24', y=37892, text='Base'),
                  dict(t='2021-11-26', y=35904, text='Leg-out (drop)', prefer='down'), dict(t='2021-12-08', y=37385, text='First return'),
                  dict(t='2021-12-20', y=34018, text='Reaction -3,344', col=DN, prefer='down')])
# Q3 commitment candle
cand = [('2026-07-24 09:15', 23764, '1'), ('2026-07-24 10:00', 23648, '2'), ('2026-07-24 10:30', 23646, '3'), ('2026-07-24 12:15', 23792, '4')]
Q[3] = dict(sym='NIFTY', tf='15M', start='2026-07-23 12:00', end='2026-07-24 15:15', title='Q3 · NIFTY · 15 Min · Price at a daily Fib 61.8% area. Which candle commits?', fmt='%d %b %H:%M', nt=6,
            tags=[dict(t=t, y=y, text=s, fs=12) for t, y, s in cand], pad=3)
A[3] = dict(sym='NIFTY', tf='15M', start='2026-07-23 12:00', end='2026-07-24 15:15', title='A3 · Candle 4: biggest body, closes above every high since the gap', fmt='%d %b %H:%M', nt=6,
            levels=[dict(y=23764, col=GOLD, ls='--', label='Post-gap high 23,764', t0='2026-07-24 09:15')],
            tags=[dict(t=t, y=y, text=s, fs=12, col=UP if s == '4' else GREY) for t, y, s in cand], rings=[('2026-07-24 12:15', 23784)])
# Q4 Fibonacci
Q[4] = dict(sym='BANKNIFTY', tf='D', start='2025-01-27', end='2025-03-14', title='Q4 · BANKNIFTY · Daily · How deep did the pullback retrace the fall?', fmt='%d %b %y',
            lines=[(('2025-02-19', 49628), ('2025-03-03', 47841), VIO, ':')], tags=[dict(t='2025-03-06', y=48839, text='Pullback high ?')], pad=4)
A[4] = dict(sym='BANKNIFTY', tf='D', start='2025-01-27', end='2025-03-14', title='A4 · Between Fib 50% and 61.8%, then a commitment candle down', fmt='%d %b %y',
            fib=dict(ta='2025-02-19', a=49628, tb='2025-03-03', b=47841, lv=[0.382, 0.5, 0.618]),
            tags=[dict(t='2025-03-06', y=48839, text='High 48,839'), dict(t='2025-03-10', y=48125, text='Commitment', prefer='down'),
                  dict(t='2025-03-11', y=47703, text='Low 47,841 retaken', col=DN, prefer='down')], rings=[('2025-03-10', 48217)])
# Q5 RSI divergence
Q[5] = dict(sym='BANKNIFTY', tf='1H', start='2026-08-20', end='2026-09-01 15:15', title='Q5 · BANKNIFTY · 1 Hour · Compare price and RSI at the two highs', fmt='%d %b', rsi=True,
            tags=[dict(t='2026-08-26 09:15', y=57996, text='High 1'), dict(t='2026-08-27 09:15', y=58012, text='High 2')], pad=3)
A[5] = dict(sym='BANKNIFTY', tf='1H', start='2026-08-20', end='2026-09-01 15:15', title='A5 · Bearish divergence: price higher, RSI lower', fmt='%d %b', rsi=True,
            lines=[(('2026-08-26 09:15', 57996), ('2026-08-27 09:15', 58012), GOLD, '-')],
            tags=[dict(t='2026-08-26 09:15', y=57996, text='High 1'), dict(t='2026-08-27 09:15', y=58012, text='High 2 (higher)'),
                  dict(t='2026-08-28 12:15', y=57312, text='Fall ~800 pts follows', col=DN, prefer='down')],
            rsi_lines=[(('2026-08-26 09:15', 66), ('2026-08-27 09:15', 58))], rsi_tags=[('2026-08-31 12:15', 78, 'RSI 66 → 58')], pad=3)
# Q6 false break / spring
D6 = load('NIFTY', 'D'); i6 = D6.index.get_loc(pd.Timestamp('2024-06-04')); m6 = D6.low.iloc[i6-30:i6].min(); t6 = D6.low.iloc[i6-30:i6].idxmin()
Q[6] = dict(sym='NIFTY', tf='D', start='2024-04-01', end='2024-06-28', title='Q6 · NIFTY · Daily · What happened on the ringed day?', fmt='%d %b %y', rings=[('2024-06-04', 21281)], pad=4)
A[6] = dict(sym='NIFTY', tf='D', start='2024-04-01', end='2024-06-28', title='A6 · False break (spring): below range low, close back inside', fmt='%d %b %y',
            levels=[dict(y=m6, col=UP, ls='--', label=f'Range low {fmtp(m6)}', t0=str(t6.date()))],
            tags=[dict(t='2024-06-04', y=21281, text='Low 21,281', prefer='down'), dict(t='2024-06-04', y=21884, text='Close 21,884 back inside'),
                  dict(t='2024-06-27', y=24087, text='Rally follows', col=UP)], rings=[('2024-06-04', 21281)])
# Q8 plan
Z8 = dict(t0=0, lo=22643, hi=22821, col=UP, label='Demand 22,643–22,821')
Q[8] = dict(sym='NIFTY', tf='D', start='2024-12-02', end='2025-02-07', title='Q8 · NIFTY · Daily · Price returns to a daily demand. Plan entry, SL, target', fmt='%d %b %y', zones=[Z8],
            tags=[dict(t='2025-01-27', y=22787, text='Touch', prefer='down')])
A[8] = dict(sym='NIFTY', tf='D', start='2024-12-02', end='2025-02-07', title='A8 · Entry on the commitment close, SL beyond the zone, T at the last swing high', fmt='%d %b %y', zones=[Z8],
            levels=[L(23163, 'Entry', GOLD, '-', '2025-01-29'), L(22620, 'SL', DN, '--', '2025-01-29'), L(23426, 'T1', UP, '--', '2025-01-29')],
            tags=[dict(t='2025-01-29', y=23163, text='Commitment', prefer='down'), dict(t='2025-01-21', y=23426, text='Last swing high'),
                  dict(t='2025-01-31', y=23547, text='T1 hit', col=UP)], rings=[('2025-01-29', 23163)])
# Q9 A-B-C
Q[9] = dict(sym='BANKNIFTY', tf='1H', start='2026-07-14', end='2026-07-29 15:15', title='Q9 · BANKNIFTY · 1 Hour · Count the swings of the fall. Impulse or correction?', fmt='%d %b',
            tags=[dict(t='2026-07-17 14:15', y=58597, text='Start')], pad=3)
A[9] = dict(sym='BANKNIFTY', tf='1H', start='2026-07-14', end='2026-07-29 15:15', title='A9 · Three swings A-B-C (correction in an uptrend); C ≈ 0.7 × A', fmt='%d %b',
            lines=[(('2026-07-17 14:15', 58597), ('2026-07-22 12:15', 56971), GOLD, '-'), (('2026-07-22 12:15', 56971), ('2026-07-22 15:15', 57179), GOLD, '-'),
                   (('2026-07-22 15:15', 57179), ('2026-07-24 09:15', 56024), GOLD, '-')],
            tags=[dict(t='2026-07-22 12:15', y=56971, text='A', prefer='down', fs=12), dict(t='2026-07-22 15:15', y=57179, text='B', fs=12),
                  dict(t='2026-07-24 09:15', y=56024, text='C', prefer='down', fs=12), dict(t='2026-07-29 09:15', y=57316, text='Trend resumes', col=UP)], pad=3)
# Q10 options plan
Q[10] = dict(sym='BANKNIFTY', tf='D', start='2026-08-20', end='2026-10-09', title='Q10 · BANKNIFTY · Daily · Bearish view at supply: choose bear call spread strikes', fmt='%d %b',
             zones=[dict(t0='2026-09-24', lo=55374, hi=55763, col=DN, label='Supply 55,374–55,763')])
A[10] = dict(sym='BANKNIFTY', tf='D', start='2026-08-20', end='2026-10-09', title='A10 · Sell call above the area, buy a higher call; exit on close above the area', fmt='%d %b',
             zones=[dict(t0='2026-09-24', lo=55374, hi=55763, col=DN, label='Supply 55,374–55,763')],
             levels=[L(56000, 'Sell 56000 CE', GOLD, '-', '2026-09-24'), L(56500, 'Buy 56500 CE', BLUE, '-', '2026-09-24'), L(55763, 'Exit if close >', DN, '--', '2026-09-24')], gapf=0.085)
# Q7 VSA (custom, futures volume)
def vsa(path, ans):
    F = load('NIFTY', 'FUT_D'); d = F.loc['2020-02-10':'2020-04-15']; n = len(d)
    fig, (ax, av) = newfig('A7 · Climax then a low-volume lower low (test) → rally' if ans else 'Q7 · NIFTY futures · Daily · What do volumes at bars A and B say?', rows=[3, 1.1])
    style(ax); style(av); candles(ax, d, w=0.62); xt(av, d, fmt='%d %b', n=7); ax.set_xlim(-1, n+3); av.set_xlim(-1, n+3)
    plt.setp(ax.get_xticklabels(), visible=False)
    ia = d.index.get_loc(pd.Timestamp('2020-03-13')); ib = d.index.get_loc(pd.Timestamp('2020-03-24'))
    av.bar(range(n), d.volume/1e5, color=[UP if c >= o else DN for o, c in zip(d.open, d.close)], width=0.65)
    vm = (d.volume.rolling(20).mean()/1e5).values; av.plot(range(n), vm, color=GOLD, lw=1.2)
    av.text(0.005, 0.92, 'Volume (lakh contracts) · gold = 20-bar average', transform=av.transAxes, color=TXT, fontsize=9.5, va='top', fontweight='bold')
    ax.set_ylim(6700, 12600)
    for i, lab in [(ia, 'A'), (ib, 'B')]:
        ax.text(i, d.high.iloc[i]+260, lab, color=GOLD, fontsize=14, fontweight='bold', ha='center')
        av.text(i, d.volume.iloc[i]/1e5+0.3, lab, color=GOLD, fontsize=12, fontweight='bold', ha='center')
    if ans:
        ring(ax, ia, d.close.iloc[ia]); ring(ax, ib, d.low.iloc[ib])
        box(ax, ia-15, 8100, 'A: widest range, highest volume,\nclose near the high = absorption (climax)', col=UP, fs=10.5)
        box(ax, ib-11, 6980, 'B: lower low on much lower volume = test', col=GOLD, fs=10.5, ha='left')
        box(ax, n-17, 11800, 'Rally starts after the test', col=UP, fs=10.5)
    av.set_ylim(0, 8.2); save(fig, path)
vsa(O + 'chart_q7.png', False); vsa(O + 'chart_a7.png', True)
for k in Q:
    w1 = draw(Q[k], O + f'chart_q{k}.png'); w2 = draw(A[k], O + f'chart_a{k}.png'); print(k, w1, w2)
