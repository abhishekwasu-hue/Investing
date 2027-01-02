"""Ch24 worked trades: 4 trades x 5 charts (Weekly, Daily, 1H, 15M, outcome). Levels below were found by
scan_trades.py + the printed data checks; every number is read from data_pack."""
import sys; sys.path.insert(0, '.')
from tdlib import *
O = '/home/claude/trade-data/research/course/v2/ch24_Top_Down_Analysis/charts/'
E = dict(col=GOLD, ls='-'); S = dict(col=DN, ls='--'); T = dict(col=UP, ls='--')
def lv(y, name, kind, t0=None):
    k = {'E': (GOLD, '-'), 'SL': (DN, '--'), 'T': (UP, '--'), 'X': (GREY, ':')}[kind]
    return dict(y=y, col=k[0], ls=k[1], label=f'{name} {fmtp(y)}', t0=t0)
specs = {}
def rsi_at(sym, tf, t):
    d = load(sym, tf); return float(rsi(d.close.values)[d.index.get_loc(pd.Timestamp(t))])
# ---------------- Trade 1: BANKNIFTY long (Jul 2026) ----------------
specs['t1_W'] = dict(ylim=(46500, 63800), sym='BANKNIFTY', tf='W', start='2025-01-01', end='2026-07-24', title='BANKNIFTY · Weekly · Step 1: trend UP (HH + HL after the crash)', fmt='%b %y',
    tags=[dict(t='2026-02-06', y=61765, text='Swing high 61,765'), dict(t='2026-04-03', y=49955, text='Crash low 49,955', prefer='down'),
          dict(t='2026-05-22', y=52783, text='HL 52,783', prefer='down'), dict(t='2026-06-26', y=58706, text='HH 58,706'),
          dict(t='2026-07-24', y=56024, text='This week: pullback', prefer='down')],
    rings=[('2026-07-24', 56024)])
specs['t1_D'] = dict(sym='BANKNIFTY', tf='D', start='2026-04-20', end='2026-07-24', title='BANKNIFTY · Daily · Step 2: area = range support (Fib 38.2% as a measuring tool)', fmt='%d %b',
    fib=dict(ta='2026-05-22', a=52783, tb='2026-06-25', b=58706, lv=[0.382, 0.5]),
    zones=[dict(t0='2026-07-08', lo=56443, hi=56549, col=UP, label='Area 56,443–56,549')],
    tags=[dict(t='2026-07-08', y=56549, text='Range low 56,549', prefer='down'), dict(t='2026-07-24', y=56024, text='False break 56,024\nclose back inside', prefer='down'),
          dict(t='2026-06-25', y=58706, text='Range high'), dict(t='2026-07-17', y=58597, text='Equal high')],
    rings=[('2026-07-24', 56024)])
specs['t1_1H'] = dict(sym='BANKNIFTY', tf='1H', start='2026-07-16', end='2026-07-24 13:00', title='BANKNIFTY · 1 Hour · Step 3: correction into the area, momentum fading', fmt='%d %b', rsi=True,
    zones=[dict(t0='2026-07-16', lo=56443, hi=56549, col=UP, label='Daily area')],
    lines=[(('2026-07-17 14:15', 58597), ('2026-07-24 09:15', 56343), GREY, '--')],
    tags=[dict(t='2026-07-22 09:15', y=57249, text='Wide drop candles', prefer='down'), dict(t='2026-07-24 09:15', y=56024, text='Low 56,024', prefer='down')],
    rsi_lines=[(('2026-07-23 12:15', 21), ('2026-07-24 09:15', 21))], rsi_tags=[('2026-07-20 12:15', 25, 'RSI no longer falling')])
specs['t1_15M'] = dict(sym='BANKNIFTY', tf='15M', start='2026-07-23 09:15', end='2026-07-24 15:15', title='BANKNIFTY · 15 Min · Step 4: trigger candle (book form) + plan', fmt='%d %b %H:%M', rsi=True, nt=6,
    zones=[dict(t0='2026-07-23 09:15', lo=56443, hi=56549, col=UP, label='Daily area')],
    levels=[lv(56694, 'Entry', 'E', '2026-07-24 12:15'), lv(55960, 'SL', 'SL', '2026-07-24 12:15'), lv(57800, 'Target', 'T', '2026-07-24 12:15')],
    tags=[dict(t='2026-07-24 12:15', y=56733, text='Trigger candle closes\n(book: close-confirmed)'), dict(t='2026-07-24 09:45', y=56024, text='Narrow bars, sellers tire', prefer='down'),
          dict(t='2026-07-23 13:00', y=56375, text='Low 1', prefer='down')],
    rings=[('2026-07-24 12:15', 56694)],
    rsi_lines=[(('2026-07-23 13:00', 20), ('2026-07-24 09:45', 23))], rsi_tags=[('2026-07-24 13:30', 30, 'Higher RSI low')], ylim=(55850, 57950))
specs['t1_out'] = dict(sym='BANKNIFTY', tf='1H', start='2026-07-22', end='2026-08-04 10:15', title='BANKNIFTY · 1 Hour · Step 5: management and result', fmt='%d %b',
    levels=[lv(56694, 'Entry', 'E', '2026-07-24 12:15'), lv(55960, 'SL', 'SL', '2026-07-24 12:15'), lv(57800, 'Target', 'T', '2026-07-24 12:15')],
    tags=[dict(t='2026-08-03 09:15', y=57800, text='Target hit: +1,106 pts (+1.5R)', col=UP, prefer='down'), dict(t='2026-07-28 12:15', y=56672, text='Sideways days: hold, plan unchanged', prefer='down')],
    rings=[('2026-08-03 09:15', 57800)])
# ---------------- Trade 2: NIFTY long, LOSS (Aug 2026) ----------------
specs['t2_W'] = dict(ylim=(21600, 27300), sym='NIFTY', tf='W', start='2025-06-01', end='2026-08-21', title='NIFTY · Weekly · Step 1: sideways under a weekly supply (no clear trend)', fmt='%b %y',
    zones=[dict(t0='2026-02-27', lo=24660, hi=25180, col=DN, label='Weekly supply 24,660–25,180')],
    tags=[dict(t='2026-01-09', y=26373, text='High 26,373'), dict(t='2026-04-03', y=22183, text='Low 22,183', prefer='down'),
          dict(t='2026-08-07', y=24704, text='24,704 into supply'), dict(t='2026-07-24', y=23606, text='HL 23,606', prefer='down')],
    rings=[('2026-08-21', 24026)])
specs['t2_D'] = dict(sym='NIFTY', tf='D', start='2026-06-01', end='2026-08-20', title='NIFTY · Daily · Step 2: uptrend, area = RBR demand (Fib 61.8% as a measuring tool)', fmt='%d %b',
    fib=dict(ta='2026-07-24', a=23606, tb='2026-08-04', b=24704, lv=[0.5, 0.618]),
    zones=[dict(t0='2026-07-27', lo=23892, hi=24041, col=UP, label='RBR demand 23,892–24,041')],
    tags=[dict(t='2026-07-24', y=23606, text='HL 23,606', prefer='down'), dict(t='2026-08-04', y=24704, text='HH 24,704'),
          dict(t='2026-08-19', y=24026, text='Touch 24,026', prefer='down')],
    rings=[('2026-08-19', 24026)])
specs['t2_1H'] = dict(sym='NIFTY', tf='1H', start='2026-08-04', end='2026-08-20 10:15', title='NIFTY · 1 Hour · Step 3: staircase correction, small bars at the area', fmt='%d %b', rsi=True,
    zones=[dict(t0='2026-08-04', lo=23892, hi=24041, col=UP, label='Daily demand')],
    lines=[(('2026-08-04 09:15', 24704), ('2026-08-17 13:15', 24360), GREY, '--')],
    tags=[dict(t='2026-08-19 12:15', y=24045, text='Bars shrink at the area', prefer='down'), dict(t='2026-08-12 11:15', y=24266, text='Lower highs', prefer='down')],
    rsi_tags=[('2026-08-14 12:15', 22, 'Last two pushes: RSI lower too = no divergence')])
specs['t2_15M'] = dict(sym='NIFTY', tf='15M', start='2026-08-18 12:00', end='2026-08-21 15:15', title='NIFTY · 15 Min · Step 4: gap up, trigger candle (book form), plan', fmt='%d %b %H:%M', nt=6,
    zones=[dict(t0='2026-08-18 12:00', lo=23892, hi=24041, col=UP, label='Daily demand')],
    levels=[lv(24222, 'Entry', 'E', '2026-08-20 10:00'), lv(23870, 'SL', 'SL', '2026-08-20 10:00'), lv(24590, 'Target', 'T', '2026-08-20 10:00')],
    tags=[dict(t='2026-08-20 10:00', y=24222, text='Trigger candle closes\n(book: close-confirmed)'), dict(t='2026-08-19 13:30', y=24038, text='Narrow bars at 24,030-24,060', prefer='down')],
    rings=[('2026-08-20 10:00', 24222)], ylim=(23800, 24660))
specs['t2_out'] = dict(sym='NIFTY', tf='D', start='2026-07-20', end='2026-09-07', title='NIFTY · Daily · Step 5: stop hit through a gap, bias flips', fmt='%d %b',
    levels=[lv(24222, 'Entry', 'E', '2026-08-20'), lv(23870, 'SL', 'SL', '2026-08-20'), lv(24590, 'Target', 'T', '2026-08-20')],
    tags=[dict(t='2026-08-26', y=24379, text='Lower high 24,379'), dict(t='2026-09-02', y=23787, text='Gap below SL: filled 23,858 = -364 pts (-1.03R)', col=DN, prefer='down')],
    rings=[('2026-09-02', 23870)])
# ---------------- Trade 3: NIFTY short (Sep 2026) ----------------
specs['t3_W'] = dict(ylim=(21600, 27300), sym='NIFTY', tf='W', start='2025-06-01', end='2026-09-18', title='NIFTY · Weekly · Step 1: lower high, weekly low broken = trend DOWN', fmt='%b %y',
    levels=[dict(y=23606, col=DN, ls='--', label='Old weekly low 23,606 = now resistance', t0='2026-07-24')],
    tags=[dict(t='2026-01-09', y=26373, text='High 26,373'), dict(t='2026-08-07', y=24704, text='Lower high 24,704'),
          dict(t='2026-09-11', y=23231, text='Break below', prefer='down')],
    rings=[('2026-09-18', 23389)])
specs['t3_D'] = dict(sym='NIFTY', tf='D', start='2026-07-20', end='2026-09-22', title='NIFTY · Daily · Step 2: downtrend, area = supply + swap (Fib levels as a measuring tool)', fmt='%d %b',
    fib=dict(ta='2026-09-15', a=23593, tb='2026-09-16', b=23116, lv=[0.618, 0.786], leg=False),
    zones=[dict(t0='2026-09-15', lo=23418, hi=23606, col=DN, label='Area 23,418–23,606')],
    tags=[dict(t='2026-08-04', y=24704, text='High'), dict(t='2026-08-26', y=24379, text='LH 24,379'), dict(t='2026-09-02', y=23787, text='LL', prefer='down'),
          dict(t='2026-09-16', y=23116, text='LL 23,116', prefer='down'), dict(t='2026-09-15', y=23593, text='Rejection 23,593')],
    rings=[('2026-09-22', 23489)])
specs['t3_1H'] = dict(sym='NIFTY', tf='1H', start='2026-09-14', end='2026-09-22 11:15', title='NIFTY · 1 Hour · Step 3: slow overlapping rise into the area', fmt='%d %b', rsi=True,
    zones=[dict(t0='2026-09-14', lo=23418, hi=23606, col=DN, label='Daily area')],
    lines=[(('2026-09-16 09:15', 23116), ('2026-09-22 10:15', 23363), GREY, '--')],
    tags=[dict(t='2026-09-15 10:15', y=23500, text='Fast drop'), dict(t='2026-09-18 12:15', y=23306, text='Slow, overlapping bars', prefer='down')],
    )
specs['t3_15M'] = dict(sym='NIFTY', tf='15M', start='2026-09-21 09:15', end='2026-09-23 15:15', title='NIFTY · 15 Min · Step 4: divergence + trigger candle (book form) + plan', fmt='%d %b %H:%M', rsi=True, nt=6,
    zones=[dict(t0='2026-09-21 09:15', lo=23418, hi=23606, col=DN, label='Daily area')],
    levels=[lv(23383, 'Entry', 'E', '2026-09-22 10:30'), lv(23620, 'SL', 'SL', '2026-09-22 10:30'), lv(23130, 'T1', 'T', '2026-09-22 10:30')],
    tags=[dict(t='2026-09-22 10:30', y=23368, text='Trigger candle closes (book form)', prefer='down'), dict(t='2026-09-21 13:45', y=23467, text='High 1'), dict(t='2026-09-22 09:15', y=23489, text='High 2 (higher)')],
    rings=[('2026-09-22 10:30', 23383)],
    rsi_lines=[(('2026-09-21 13:45', 73), ('2026-09-22 10:00', 67))], rsi_tags=[('2026-09-23 10:00', 78, 'Lower RSI high = divergence')], ylim=(23100, 23650))
specs['t3_out'] = dict(sym='NIFTY', tf='1H', start='2026-09-21', end='2026-09-30 12:15', title='NIFTY · 1 Hour · Step 5: half at T1, stop to entry, rest at T2', fmt='%d %b',
    levels=[lv(23383, 'Entry', 'E', '2026-09-22 10:15'), lv(23620, 'SL', 'SL', '2026-09-22 10:15'), lv(23130, 'T1', 'T', '2026-09-22 10:15'), lv(22717, 'T2 (161.8%)', 'T', '2026-09-22 10:15')],
    tags=[dict(t='2026-09-24 13:15', y=23130, text='T1 hit: +253', col=UP, prefer='down'), dict(t='2026-09-29 09:15', y=22717, text='T2 hit: +666', col=UP, prefer='down'),
          dict(t='2026-09-23 12:15', y=23467, text='Lower high: hold')],
    rings=[('2026-09-24 13:15', 23130), ('2026-09-29 09:15', 22717)])
# ---------------- Trade 4: BANKNIFTY short (Sep 2026) ----------------
specs['t4_W'] = dict(ylim=(46500, 63800), sym='BANKNIFTY', tf='W', start='2025-06-01', end='2026-09-18', title='BANKNIFTY · Weekly · Step 1: falling highs, weekly low broken = trend DOWN', fmt='%b %y',
    levels=[dict(y=56024, col=DN, ls='--', label='Old weekly low 56,024', t0='2026-07-24')],
    lines=[(('2026-06-26', 58706), ('2026-09-04', 58025), GOLD, '--')],
    tags=[dict(t='2026-02-06', y=61765, text='High 61,765'), dict(t='2026-06-26', y=58706, text='Falling highs'), dict(t='2026-09-11', y=55699, text='Break below', prefer='down')],
    rings=[('2026-09-18', 56497)])
specs['t4_D'] = dict(sym='BANKNIFTY', tf='D', start='2026-07-20', end='2026-09-23', title='BANKNIFTY · Daily · Step 2: downtrend, area = RBD supply (Fib levels as a measuring tool)', fmt='%d %b',
    fib=dict(ta='2026-09-15', a=56996, tb='2026-09-15', b=55795, lv=[0.618, 0.786], leg=False),
    zones=[dict(t0='2026-09-15', lo=56550, hi=56996, col=DN, label='Supply 56,550–56,996')],
    tags=[dict(t='2026-08-03', y=58248, text='High'), dict(t='2026-08-31', y=58025, text='LH 58,025'), dict(t='2026-09-11', y=55699, text='LL 55,699', prefer='down'),
          dict(t='2026-09-15', y=56996, text='Fast drop from 56,996')],
    rings=[('2026-09-23', 56624)])
specs['t4_1H'] = dict(sym='BANKNIFTY', tf='1H', start='2026-09-14', end='2026-09-23 15:15', title='BANKNIFTY · 1 Hour · Step 3: grind up, two pushes into the supply, RSI lower at push 2', fmt='%d %b', rsi=True,
    zones=[dict(t0='2026-09-14', lo=56550, hi=56996, col=DN, label='Daily supply')],
    tags=[dict(t='2026-09-22 09:15', y=56671, text='Push 1: high 56,671'), dict(t='2026-09-23 10:15', y=56624, text='Push 2: equal high\n(into push-1 wick-body band)'), dict(t='2026-09-17 12:15', y=56038, text='Overlapping bars', prefer='down')],
    rsi_lines=[(('2026-09-22 09:15', rsi_at('BANKNIFTY', '1H', '2026-09-22 09:15')), ('2026-09-23 10:15', rsi_at('BANKNIFTY', '1H', '2026-09-23 10:15')))], rsi_tags=[('2026-09-17 12:15', 82, 'RSI lower at push 2 = divergence (evidence only)')])
specs['t4_15M'] = dict(sym='BANKNIFTY', tf='15M', start='2026-09-22 09:15', end='2026-09-24 10:00', title='BANKNIFTY · 15 Min · Step 4: next visit, trigger after the equal high', fmt='%d %b %H:%M', nt=6,
    zones=[dict(t0='2026-09-22 09:15', lo=56550, hi=56996, col=DN, label='Daily supply')],
    levels=[lv(56514, 'Entry', 'E', '2026-09-23 14:45'), lv(57030, 'SL', 'SL', '2026-09-23 14:45'), lv(55750, 'T1', 'T', '2026-09-23 14:45')],
    tags=[dict(t='2026-09-23 14:45', y=56498, text='Trigger candle closes (book form)', prefer='down'), dict(t='2026-09-22 10:30', y=56339, text='First rejection', prefer='down'),
          dict(t='2026-09-24 09:15', y=55621, text='Gap through T1', col=UP, prefer='down')],
    rings=[('2026-09-23 14:45', 56514)], ylim=(55450, 57100))
specs['t4_out'] = dict(sym='BANKNIFTY', tf='1H', start='2026-09-22', end='2026-09-29 13:15', title='BANKNIFTY · 1 Hour · Step 5: T1 filled at the gap, T2 at 161.8%', fmt='%d %b',
    levels=[lv(56514, 'Entry', 'E', '2026-09-23 14:15'), lv(57030, 'SL', 'SL', '2026-09-23 14:15'), lv(55750, 'T1', 'T', '2026-09-23 14:15'), lv(54728, 'T2 (161.8%)', 'T', '2026-09-23 14:15')],
    tags=[dict(t='2026-09-24 09:15', y=55711, text='T1 filled at open 55,711: +803', col=UP, prefer='down'), dict(t='2026-09-28 09:15', y=54728, text='T2 hit: +1,786', col=UP, prefer='down')],
    rings=[('2026-09-24 09:15', 55711), ('2026-09-28 09:15', 54728)])
if __name__ == '__main__':
    only = sys.argv[1:]
    for k, s in specs.items():
        if only and k not in only: continue
        w = draw(s, O + f'chart_{k}.png'); print(k, 'warn' if w else 'ok', w)
