"""STATIC prompt quality check (rule-based). NOT a live model test: no model was run.
Checks wording only: input placeholders, output format, verification request, privacy risk, ambiguity."""
import re, glob, sys
from pathlib import Path
root = Path(sys.argv[1]) if len(sys.argv) > 1 else Path('ebooks/EB001/v2')
files = sorted(glob.glob(str(root / 'manuscript' / 'ch*.md')) + glob.glob(str(root / 'manuscript' / 'ap-*.md')) + [str(f) for f in [root / 'companion' / 'prompt-library.md'] if f.exists()])
VAGUE = re.compile(r'\b(improve|better|good|nice|some|a few|etc\.?|stuff|things|whatever|as needed)\b', re.I)
PRIVACY = re.compile(r'\b(customer|employee|phone|bank|salary|account number|passport|identity|address|name)\b', re.I)
REDACT = re.compile(r'(redact|remove personal|anonymi[sz]ed|synthetic|fictional|without personal|do not paste)', re.I)
OUTPUT = re.compile(r'\b(table|list|under \d+|words|bullet|headings|format|sections|columns|labels?|return|output|one line|lines?)\b', re.I)
VERIFY = re.compile(r'\b(check|verify|quote|show (the )?arithmetic|recalculat|do not (guess|estimate|invent|add)|mark .* as|if .* missing|cannot)\b', re.I)
def extract(text):
    """Return the body of each prompt: the first fenced block after a prompt label, label-by-label (no cross-matching)."""
    out = []; lines = text.split('\n'); i = 0
    while i < len(lines):
        ln = lines[i]
        if re.match(r'^(\*\*Prompt[^\n]*\*\*|- \*\*Prompt:\*\*)\s*$', ln) or ln.startswith('**Prompt (untested'):
            j = i + 1
            while j < len(lines) and not lines[j].startswith('```') and not re.match(r'^(\*\*Prompt|- \*\*Prompt|## |### )', lines[j]):
                j += 1
            if j < len(lines) and lines[j].startswith('```'):
                k = j + 1; body = []
                while k < len(lines) and not lines[k].startswith('```'):
                    body.append(lines[k]); k += 1
                out.append('\n'.join(body)); i = k
        i += 1
    return out
rows = []; seen = set()
for f in files:
    for body in extract(Path(f).read_text()):
        key = (Path(f).name, body.strip())
        if key in seen: continue
        seen.add(key); rows.append((Path(f).name, body))
print('| # | Source | Inputs marked | Output format stated | Verification stated | Privacy risk | Vague wording | Result |')
print('|---|---|---|---|---|---|---|---|')
summary = {'pass': 0, 'review': 0}
for i, (src, body) in enumerate(rows, 1):
    inputs = bool(re.search(r'\[[^\]]+\]', body))
    out = bool(OUTPUT.search(body))
    ver = bool(VERIFY.search(body))
    priv = bool(PRIVACY.search(body)) and not bool(REDACT.search(body))
    vague = sorted(set(w.lower() for w in VAGUE.findall(body)))
    ok = inputs and out and ver and not priv and not vague
    summary['pass' if ok else 'review'] += 1
    flag = lambda b: 'yes' if b else 'NO'
    print(f"| {i} | {src} | {flag(inputs)} | {flag(out)} | {flag(ver)} | {'REVIEW' if priv else 'no'} | {', '.join(vague) or 'none'} | {'pass (static)' if ok else 'review'} |")
print()
print(f"Total prompts checked (static): {len(rows)}; pass (static): {summary['pass']}; review: {summary['review']}")
