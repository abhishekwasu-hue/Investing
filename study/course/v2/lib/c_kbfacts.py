"""c_kbfacts.py - KB-cited figures used on Ch15-Ch17 slides, PARSED from the KB text (so slide numbers come from a script output).
Private KB: trade-data only."""
import re
KB = '/tmp/claude-0/-home-claude/1092679b-b4b5-50ab-b220-d7069478cd79/scratchpad/KB.md'


def kb_facts():
    t = open(KB, encoding='utf8').read()
    out = {}
    m = re.search(r'SEBI: \*\*(\d+)–(\d+)% individual F&O traders तोट्यात\*\* \((FY\d+)–(FY\d+)\)', t)
    out['sebi'] = dict(lo=int(m.group(1)), hi=int(m.group(2)), fy_from=m.group(3), fy_to=m.group(4))
    m = re.search(r'NIFTY lot (\d+)', t) or re.search(r'lot (\d+)', t)
    out['nifty_lot'] = int(m.group(1)) if m else None
    m = re.search(r'Osler ([\d.]+)% vs ([\d.]+)%', t) or re.search(r'Osler[^\n]*?([\d.]+)%[^\n]*?([\d.]+)%', t)
    out['osler'] = (m.group(1), m.group(2)) if m else None
    return out


if __name__ == '__main__':
    print(kb_facts())
