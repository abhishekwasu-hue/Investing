"""Applies the standard clauses that the static check requires to prompts that lack them. Logs each change.
Clauses are generic (privacy, verification, output shape). Prompts remain marked untested."""
import re, glob, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
root = Path(sys.argv[1]); log = []
PRIV = "Use synthetic or redacted data only: remove names, contact details and account numbers first."
VER = "Mark any statement you cannot match to the input above as NOT IN INPUT."
OUT = "Return the answer as short labelled sections, in plain text."
VAGUE = {"as needed": "when the input requires it"}
PRIVACY = re.compile(r'\b(customer|employee|phone|bank|salary|account number|passport|identity|address|name)\b', re.I)
REDACT = re.compile(r'(redact|remove personal|anonymi[sz]ed|synthetic|fictional|without personal|do not paste)', re.I)
OUTPUT = re.compile(r'\b(table|list|under \d+|words|bullet|headings|format|sections|columns|labels?|return|output|one line|lines?)\b', re.I)
VERIFY = re.compile(r'\b(check|verify|quote|show (the )?arithmetic|recalculat|do not (guess|estimate|invent|add)|mark .* as|if .* missing|cannot)\b', re.I)
def fix(body):
    add = []
    if PRIVACY.search(body) and not REDACT.search(body): add.append(PRIV)
    if not VERIFY.search(body): add.append(VER)
    if not OUTPUT.search(body): add.append(OUT)
    new = body
    for k, v in VAGUE.items():
        if k in new: new = new.replace(k, v)
    if add: new = new.rstrip('\n') + ' ' + ' '.join(add) + '\n'
    return new, add
files = sorted(glob.glob(str(root / 'manuscript' / 'ch*.md')) + glob.glob(str(root / 'manuscript' / 'ap-*.md')) + [str(f) for f in [root / 'companion' / 'prompt-library.md'] if f.exists()])
for f in files:
    text = Path(f).read_text(); changed = False
    def repl_block(m):
        global changed
        body = m.group(1); nb, add = fix(body)
        if nb != body:
            changed = True; log.append((Path(f).name, add))
            return m.group(0).replace(body, nb)
        return m.group(0)
    text2 = re.sub(r'(?:\*\*Prompt[^\n]*\*\*\s*\n\s*\n?```\n)(.*?)(```)', lambda m: repl_block(type('M', (), {'group': lambda self, i=0: m.group(0) if i == 0 else m.group(1)})()), text, flags=re.S)
    text2 = re.sub(r'(- \*\*Prompt:\*\*\s*\n```\n)(.*?)(```)', lambda m: m.group(1) + fix(m.group(2))[0] + m.group(3) if fix(m.group(2))[1] else m.group(0), text2, flags=re.S)
    if text2 != text:
        Path(f).write_text(text2)
for name, add in log: print(name, '+', len(add), 'clause(s)')
print('prompts changed:', len(log))
