#!/usr/bin/env bash
# Handoff runner (revision-aware). Lifecycle:
#   pending  --process (non-empty, newer-than-review correction commits on origin)-->  processed
#   processed --complete (exact structured evidence, tracked in git)-->  completed
# Never publishes, spends, force-pushes, edits books, or starts Claude Code.
#   usage: run_handoff_cycle.sh [run | process <review> <corrections-file> | complete <review> <evidence-file> | status]
# Overrides for isolated tests: HANDOFF_REPO, HANDOFF_BRANCH, HANDOFF_DIR; HANDOFF_FAIL_WRITE=1 forces a state-write failure (test hook only).
set -u
REPO="${HANDOFF_REPO:-$(cd "$(dirname "$0")/../.." && pwd)}"
BRANCH="${HANDOFF_BRANCH:-ccr-0b0b0dcc-uue4vt}"
DIR="${HANDOFF_DIR:-$(cd "$(dirname "$0")" && pwd)}"
cd "$REPO" || exit 1
PREFIX="$(git rev-parse --show-prefix)"           # e.g. digital-product-factory/ when the repo root is one level up
LOCK="$DIR/.runner.lock"; STATE="$DIR/state.json"; LOG="$DIR/runner.log"; OUT="$DIR/last_run.md"; ERR="$DIR/fetch.err"
NOW="$(date -u +%Y-%m-%dT%H:%M:%SZ)"; MODE="${1:-run}"
log(){ echo "- $NOW $*" >> "$LOG"; }
fail(){ log "$1"; echo "$1"; exit "${2:-1}"; }

if [ "$MODE" = "status" ]; then
  python3 -c "import json;d=json.load(open('$STATE'));[print(k,v['status'],v.get('blob','')[:10],'revised' if v.get('revised') else '') for k,v in d.get('reviews',{}).items()]" 2>/dev/null || echo "no state yet"; exit 0
fi
exec 9>"$LOCK"
flock -n 9 || { log "lock held by another run; exiting without change"; echo "another run is active; exiting"; exit 0; }

if [ "$MODE" = "process" ]; then
  NAME="${2:-}"; CORR="${3:-}"
  [ -n "$NAME" ] && [ -f "$CORR" ] || { echo "usage: process <review> <corrections-file>"; exit 2; }
  SHAS="$(grep -v '^\s*$' "$CORR" | tr -d ' \t')"
  [ -n "$SHAS" ] || fail "process refused for $NAME: corrections file is empty" 3
  git fetch -q origin "$BRANCH" 2>"$ERR" || fail "process: fetch failed" 1
  REV_COMMIT=$(python3 -c "import json;print(json.load(open('$STATE'))['reviews']['$NAME']['commit'])" 2>/dev/null) || fail "process refused: unknown review $NAME" 3
  while read -r SHA; do
    git cat-file -e "$SHA^{commit}" 2>/dev/null || fail "process refused: commit $SHA not found" 3
    git merge-base --is-ancestor "$SHA" FETCH_HEAD 2>/dev/null || fail "process refused: commit $SHA is not on origin/$BRANCH (push it first)" 3
    [ "$SHA" != "$REV_COMMIT" ] && git merge-base --is-ancestor "$REV_COMMIT" "$SHA" 2>/dev/null || fail "process refused: commit $SHA is not newer than the review commit ${REV_COMMIT:0:10}" 3
  done <<< "$SHAS"
  python3 - "$STATE" "$NAME" "$NOW" "$SHAS" <<'PY' || fail "process: state write failed" 6
import json, os, sys, tempfile
path, name, now, shas = sys.argv[1:5]
d = json.load(open(path))
r = d['reviews'][name]
if r['status'] != 'pending': print('refused: review is not pending'); sys.exit(1)
r.update(status='processed', corrections=[s.strip() for s in shas.split('\n') if s.strip()], processed_at=now)
if os.environ.get('HANDOFF_FAIL_WRITE'): raise OSError('simulated write failure (test hook)')
fd, tmp = tempfile.mkstemp(dir=os.path.dirname(path)); os.write(fd, json.dumps(d, indent=1).encode()); os.close(fd); os.replace(tmp, path)
print('processed:', name)
PY
  log "process $NAME"; exit 0
fi

if [ "$MODE" = "complete" ]; then
  NAME="${2:-}"; EVID="${3:-}"
  [ -n "$NAME" ] && [ -f "$EVID" ] || { echo "usage: complete <review> <evidence-file>"; exit 2; }
  git ls-files --error-unmatch -- "$EVID" >/dev/null 2>&1 || fail "complete refused: evidence file must be committed to git" 3
  python3 - "$STATE" "$NAME" "$EVID" "$NOW" <<'PY' || fail "complete refused (see reason above)" 4
import json, os, sys, tempfile
path, name, evid, now = sys.argv[1:5]
d = json.load(open(path))
if name not in d.get('reviews', {}): print('refused: unknown review'); sys.exit(1)
r = d['reviews'][name]
if r['status'] != 'processed': print('refused: review must be processed first'); sys.exit(1)
lines = [l.rstrip('\n') for l in open(evid)]
def field(prefix):
    hits = [l[len(prefix):].strip() for l in lines if l.startswith(prefix)]
    return hits
if lines.count('VERIFIED: yes') != 1 or any(l.startswith('VERIFIED:') and l != 'VERIFIED: yes' for l in lines):
    print("refused: evidence needs exactly one line 'VERIFIED: yes' and no other VERIFIED line"); sys.exit(1)
if field('REVIEW:') != [name]: print('refused: evidence REVIEW line must name this review exactly'); sys.exit(1)
if field('BLOB:') != [r.get('blob','')]: print('refused: evidence BLOB line must equal the reviewed blob'); sys.exit(1)
if field('CORRECTIONS:') != [' '.join(r.get('corrections', []))]: print('refused: evidence CORRECTIONS line must list the processed correction commits'); sys.exit(1)
r.update(status='completed', evidence=evid, completed_at=now)
if os.environ.get('HANDOFF_FAIL_WRITE'): raise OSError('simulated write failure (test hook)')
fd, tmp = tempfile.mkstemp(dir=os.path.dirname(path)); os.write(fd, json.dumps(d, indent=1).encode()); os.close(fd); os.replace(tmp, path)
print('completed:', name)
PY
  log "complete $NAME"; exit 0
fi

# ---- run ----
[ -f "$STATE" ] && ! python3 -c "import json;json.load(open('$STATE'))" 2>/dev/null && fail "state.json is corrupt; restore from backup (no silent reset)" 5
if [ -n "$(git status --porcelain -- . ':!tools/handoff')" ]; then fail "refused: uncommitted or untracked changes present (staged or not)" 1; fi
git fetch -q origin "$BRANCH" 2>"$ERR" || { log "fetch failed: $(head -c 160 "$ERR" | tr '\n' ' ')"; printf '# Handoff run %s\nStatus: FETCH FAILED. State unchanged.\n' "$NOW" > "$OUT"; exit 1; }
REMOTE="$(git rev-parse FETCH_HEAD)"
git ls-tree -r "$REMOTE" --full-tree "${PREFIX}reviews/" 2>/dev/null | awk -v p="$PREFIX" '$2=="blob"{split($0,a,"\t"); print $3" "a[2]}' > "$DIR/.remote_reviews"
python3 - "$STATE" "$REMOTE" "$NOW" "$DIR/.remote_reviews" "$DIR/last_new.txt" "$PREFIX" <<'PY' || fail "state write failed; state unchanged or only partly written? check state.json" 6
import json, os, sys, tempfile, subprocess
path, remote, now, rlist, newfile, prefix = sys.argv[1:7]
d = json.load(open(path)) if os.path.exists(path) else {"reviews": {}}
d.setdefault("reviews", {})
new, revised = [], []
for line in open(rlist):
    line = line.strip()
    if not line: continue
    blob, full = line.split(" ", 1)
    rel = full[len(prefix):] if full.startswith(prefix) else full
    # review files are top-level Markdown files in reviews/ only (not README.md, not evidence/ or other subfolders)
    if os.path.basename(rel) == "README.md" or not rel.endswith(".md") or "/" in rel[len("reviews/"):]:
        continue
    commit = subprocess.run(["git", "log", "--format=%H", "-1", "--diff-filter=A", remote, "--", ":(top)" + full], capture_output=True, text=True).stdout.strip()
    rec = d["reviews"].get(rel)
    if rec is None:
        d["reviews"][rel] = {"status": "pending", "blob": blob, "commit": commit, "first_seen": now}; new.append(rel)
    elif "blob" not in rec:
        # migration for entries written before blob tracking: record blob and introducing commit, keep status
        rec.update(blob=blob, commit=commit or rec.get("commit", ""), migrated_at=now)
    elif rec.get("blob") != blob:
        # a revised review file is a new review: back to pending, with history kept
        rec.setdefault("history", []).append({"blob": rec.get("blob"), "status": rec.get("status")})
        rec.update(status="pending", blob=blob, commit=commit, revised=True, revised_at=now); revised.append(rel)
d["last_remote"] = remote; d["last_run"] = now
if os.environ.get("HANDOFF_FAIL_WRITE"): raise OSError("simulated write failure (test hook)")
fd, tmp = tempfile.mkstemp(dir=os.path.dirname(path)); os.write(fd, json.dumps(d, indent=1).encode()); os.close(fd); os.replace(tmp, path)
open(newfile, "w").write("\n".join(new + ["REVISED:" + r for r in revised]) + "\n")
PY
[ $? -eq 0 ] || exit 6
NEW="$(cat "$DIR/last_new.txt" 2>/dev/null)"; LOCAL="$(git rev-parse HEAD)"
PENDING=$(python3 -c "import json;d=json.load(open('$STATE'));print(sum(1 for v in d.get('reviews',{}).values() if v.get('status')=='pending'))")
{
  echo "# Handoff run $NOW"
  echo "- Branch: $BRANCH   Local HEAD: ${LOCAL:0:10}   Remote HEAD: ${REMOTE:0:10}   Review folder prefix: '${PREFIX}reviews/'"
  if [ -n "$NEW" ]; then echo "- Reviews recorded as PENDING (new or revised):"; echo "$NEW" | sed 's/^/  - /'; echo "- Next action: a Claude Code session reads each pending review, implements verified corrections, commits them, runs 'process' with the commit list, rebuilds and runs QA, then runs 'complete' with a committed evidence file."; else echo "- No new or revised review files."; fi
  echo "- Reviews pending: $PENDING"
} > "$OUT"
log "run complete; changed=$(echo "$NEW" | grep -c .) remote=${REMOTE:0:10}"
cat "$OUT"
