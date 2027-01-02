"""v2 content helpers (agent E: ch22-ch25). The builder has no tag element, so a MARK-GENERAL point carries a '*' and the
slide subtitle (grey italic, the builder's small grey line) carries the tag text; on slides without a subtitle slot the tag
goes in as the last line."""
import json

TAG = 'सर्वसामान्य माहिती (आपल्या ग्रंथालयाबाहेरची)'
STAR = ' *'
TAGLINE = '* = ' + TAG
ENTRY_PTR = 'Entry च्या अटी: प्रकरण 26'
DETECTOR = 'एंट्री नियम आपला (entry rule ours)'


def load(p):
    return json.load(open(p, encoding='utf8'))


def save(R, p):
    json.dump(R, open(p, 'w', encoding='utf8'), ensure_ascii=False, indent=1)


def sl(R, sid):
    return [s for s in R['slides'] if s.get('id') == sid][0]


def star(t):
    return t if t.endswith('*') else t + STAR


def add_tag(s):
    """Append the MARK-GENERAL legend to the slide subtitle."""
    sub = s.get('subtitle_mr', '')
    if TAGLINE in sub: return
    s['subtitle_mr'] = (sub + ' · ' if sub else '') + TAGLINE


def blk(s, kind, n=0):
    return [b for b in s['blocks'] if b['kind'] == kind][n]


def fR(x, d=1):
    """R value with the Unicode minus used on v1 slides."""
    v = f'{x:+.{d}f}R'
    return v.replace('-', '−')


def fp(x, d=0):
    return f'{x:.{d}f}%'


def fn(x):
    return f'{x:,.0f}'


def mi(x, d=1):
    return f'{x:.{d}f}'.replace('-', '−')


def _nums_in(obj, out):
    import re
    if isinstance(obj, dict):
        for v in obj.values(): _nums_in(v, out)
    elif isinstance(obj, (list, tuple)):
        for v in obj: _nums_in(v, out)
    elif isinstance(obj, (int, float)) and not isinstance(obj, bool):
        out.add(round(abs(float(obj)), 2))
        for d in (0, 1, 2): out.add(round(abs(float(obj)), d))
    elif isinstance(obj, str):
        for m in re.findall(r'\d[\d,]*\.?\d*', obj):
            try: out.add(round(float(m.replace(',', '').rstrip('.')), 2))
            except ValueError: pass


def audit(R, fact_files, allow=()):
    """List every number in the slide text (titles, subtitles, blocks, notes, gallery meta) that does not appear in the facts files
    (as a value or inside a string there) and is not in `allow` (course framing, book values, dates)."""
    import re, json
    have = set(round(float(a), 2) for a in allow)
    for f in fact_files: _nums_in(json.load(open(f)), have)
    bad = []
    def scan(sid, txt):
        for m in re.findall(r'\d[\d,]*\.?\d*', txt):
            v = round(float(m.replace(',', '').rstrip('.')), 2)
            if v not in have and round(v) not in have: bad.append((sid, m))
    for s in R['slides']:
        sid = s.get('id', '?')
        txt = json.dumps({k: v for k, v in s.items() if k != 'id'}, ensure_ascii=False)
        scan(sid, txt)
    scan('meta', json.dumps(R.get('meta', {}), ensure_ascii=False))
    return bad
