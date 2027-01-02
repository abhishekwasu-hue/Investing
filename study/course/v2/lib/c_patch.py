"""c_patch.py - helpers for agent C's v2 make_content patches (block replace by slide id, exact string replace)."""
import re

GEN = 'सर्वसामान्य माहिती (आपल्या ग्रंथालयाबाहेरची)'
GTAG = ' 〔' + GEN + '〕'
ENTRY = 'Entry च्या अटी: प्रकरण 26'


def block_span(s, sid):
    a = s.index(f"add('{sid}',")
    m = re.compile(r"\n(add\('|S\.append\(|meta = )").search(s, a + 5)
    return a, (m.start() + 1 if m else len(s))


def replace_block(s, sid, new):
    a, b = block_span(s, sid)
    return s[:a] + new.rstrip('\n') + '\n' + s[b:]


def rep(s, old, new, count=1):
    n = s.count(old)
    assert n >= 1, ('missing', old[:80])
    if count == 1: assert n == 1, ('not unique', old[:80], n)
    return s.replace(old, new)


def sl_span(s, sid):
    """Block of a `sl.append(S("Sxx", ...))` slide (Ch15-Ch17 scripts)."""
    a = s.index(f'sl.append(S("{sid}",')
    m = re.compile(r'\n(sl\.append\(|for i, x in enumerate)').search(s, a + 5)
    return a, (m.start() + 1 if m else len(s))


def replace_sl(s, sid, new):
    a, b = sl_span(s, sid)
    return s[:a] + (new.rstrip('\n') + '\n' if new else '') + s[b:]
