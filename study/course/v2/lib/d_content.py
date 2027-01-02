"""v2 agent D (Ch18-Ch21): helpers to write content.json from facts_v2.json and to audit slide numbers.

- Every number on a slide is pulled from facts_v2.json through F(key) / C(key) (never typed by hand).
- MARK-GENERAL points end with ' *' and the slide subtitle carries the grey tag GEN_LEGEND.
- audit(content, facts) lists every number in slide text (titles, subtitles, blocks, notes) that is not in the facts.
"""
import json, re, os

GEN = ' *'
GEN_TAG = 'सर्वसामान्य माहिती (आपल्या ग्रंथालयाबाहेरची)'
GEN_LEGEND = '* = ' + GEN_TAG
ENTRY_PTR = 'Entry च्या अटी: प्रकरण 26'


class FactBook:
    def __init__(self, path):
        self.path = path
        self.d = json.load(open(path))

    def v(self, key):
        return self.d[key]['value']

    def put(self, key, val, src):
        self.d[key] = {'value': val, 'source': src}

    def save(self):
        json.dump(self.d, open(self.path, 'w'), ensure_ascii=False, indent=1, sort_keys=True)

    def n(self, key, dec=0, comma=False, sign=False, idx=None):
        x = self.v(key)
        if idx is not None:
            x = x[idx]
        if isinstance(x, str):
            return x
        fmt = ('{:+' if sign else '{:') + (',' if comma else '') + f'.{dec}f' + '}'
        return fmt.format(x)


def sub(text, general=False):
    """Subtitle; general=True appends the grey general-information tag."""
    if general:
        return (text + '  ·  ' if text else '') + GEN_LEGEND
    return text


def bl(*items):
    return {'kind': 'bullets', 'items': list(items)}


def cards(*items):
    return {'kind': 'cards', 'items': [{'title': t, 'body': b} for t, b in items]}


def steps(*items):
    return {'kind': 'steps', 'items': [{'title': t, 'body': b} for t, b in items]}


def table(headers, rows):
    return {'kind': 'table', 'headers': headers, 'rows': rows}


def slide(sid, title, subtitle='', blocks=(), notes='', chart=None, **kw):
    s = {'id': sid, 'title_mr': title}
    if subtitle:
        s['subtitle_mr'] = subtitle
    if chart:
        s['chart'] = chart
    s['blocks'] = list(blocks)
    s['speaker_notes_mr'] = notes
    s.update(kw)
    return s


# ---------- number audit ----------
NUM = re.compile(r'\d[\d,]*(?:\.\d+)?')
MONTHS = {}


def _norm(tok):
    t = tok.replace(',', '').rstrip('.')
    try:
        x = float(t)
    except ValueError:
        return None
    return x


def _fact_numbers(facts):
    out = set()

    def walk(v):
        if isinstance(v, dict):
            for x in v.values():
                walk(x)
        elif isinstance(v, (list, tuple)):
            for x in v:
                walk(x)
        elif isinstance(v, bool):
            return
        elif isinstance(v, (int, float)):
            for r in (v, abs(v), round(v), round(abs(v)), round(v, 1), round(abs(v), 1), round(abs(v), 2)):
                out.add(float(r))
        elif isinstance(v, str):
            for tok in NUM.findall(v):
                x = _norm(tok)
                if x is not None:
                    out.add(x)
                    # dates: 2023-07-17 gives 2023, 07 -> 7, 17
    for k, e in facts.items():
        walk(e['value'] if isinstance(e, dict) and 'value' in e else e)
    return out


def _texts(content):
    for s in content['slides']:
        sid = s.get('id')
        for k in ('title_mr', 'subtitle_mr', 'speaker_notes_mr', 'badge_mr', 'caption_mr'):
            if s.get(k):
                yield sid, k, s[k]
        for b in s.get('blocks', []):
            for it in b.get('items', []):
                if isinstance(it, str):
                    yield sid, b['kind'], it
                else:
                    for v in it.values():
                        if isinstance(v, str):
                            yield sid, b['kind'], v
            for q in b.get('questions', []):
                yield sid, 'quiz', q['q']
                for o in q['options']:
                    yield sid, 'quiz', o
            for r in b.get('rows', []):
                for c in r:
                    yield sid, 'table', str(c)
            for h in b.get('headers', []):
                yield sid, 'table', h


def audit(content, facts, allow=(), extra_texts=()):
    """Return list of (slide, field, number, text) for numbers not found in facts.
    allow = numbers that are not quantities (enumeration, chapter pointers)."""
    ok = _fact_numbers(facts) | {float(a) for a in allow}
    bad = []
    for sid, k, t in list(_texts(content)) + list(extra_texts):
        for tok in NUM.findall(t):
            x = _norm(tok)
            if x is None or x in ok:
                continue
            bad.append((sid, k, tok, t[:90]))
    return bad


def answers(rows):
    """Quiz answers as cards (fills the slide better than a short table): title 'Q. answer', body = reason."""
    return {'kind': 'cards', 'items': [{'title': f'प्रश्न {r[0]}: {r[1]}', 'body': r[2]} for r in rows]}
