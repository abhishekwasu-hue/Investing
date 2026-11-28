#!/usr/bin/env bash
# Handoff runner. Detects new reviewer files on the authorised branch and records them as pending.
# Lifecycle: pending --process (needs real correction commits)--> processed --complete (needs VERIFIED evidence)--> completed.
# Never publishes, never spends, never force-pushes, never edits books, never starts Claude.
#   usage: run_handoff_cycle.sh [run | process <review> <corrections-file> | complete <review> <evidence-file> | status]
# Overrides for isolated tests: HANDOFF_REPO, HANDOFF_BRANCH, HANDOFF_DIR
set -u
REPO="${HANDOFF_REPO:-$(cd "$(dirname "$0")/../.." && pwd)}"
BRANCH="${HANDOFF_BRANCH:-ccr-0b0b0dcc-uue4vt}"
DIR="${HANDOFF_DIR:-$(cd "$(dirname "$0")" && pwd)}"
cd "$REPO" || exit 1
LOCK="$DIR/.runner.lock"; STATE="$DIR/state.json"; LOG="$DIR/runner.log"; OUT="$DIR/last_run.md"; ERR="$DIR/fetch.err"
NOW="$(date -u +%Y-%m-%dT%H:%M:%SZ)"
MODE="${1:-run}"
log(){ echo "- $NOW $*" >> "$LOG"; }
save_state(){ python3 -c "import json,os,sys,tempfile
p=sys.argv[1]; d=json.loads(sys.stdin.read())
fd,t=tempfile.mkstemp(dir=os.path.dirname(p)); os.write(fd,json.dumps(d,indent=1).encode()); os.close(fd); os.replace(t,p)" "$STATE"; }

if [ "$MODE" = "status" ]; then
  python3 -c "import json;d=json.load(open('$STATE'));[print(k,v['status']) for k,v in d.get('reviews',{}).items()]" 2>/dev/null || echo "no state yet"; exit 0
fi

exec 9>"$LOCK"
if ! flock -n 9; then log "lock held by another run; exiting without change"; echo "another run is active; exiting"; exit 0; fi

if [ "$MODE" = "process" ]; then
  NAME="${2:-}"; CORR="${3:-}"
  [ -n "$NAME" ] && [ -f "$CORR" ] || { echo "usage: process <review> <corrections-file>"; exit 2; }
  if ! git fetch -q origin "$BRANCH" 2>"$ERR"; then log "process: fetch failed"; echo "refused: fetch failed"; exit 1; fi
  while read -r SHA; do
    [ -z "$SHA" ] && continue
    git cat-file -e "$SHA^{commit}" 2>/dev/null || { log "process refused for $NAME: commit $SHA not found"; echo "refused: commit $SHA not found"; exit 3; }
    git merge-base --is-ancestor "$SHA" FETCH_HEAD 2>/dev/null || { log "process refused for $NAME: commit $SHA is not on origin/$BRANCH"; echo "refused: commit $SHA is not on the authorised remote branch (push it first)"; exit 3; }
  done < "$CORR"
  python3 - "$STATE" "$NAME" "$CORR" "$NOW" <<'PY' || { log "process refused for $NAME"; exit 4; }
import json, sys
path, name, corr, now = sys.argv[1:5]
d = json.load(open(path))
if name not in d.get('reviews', {}): print('refused: unknown review'); sys.exit(1)
if d['reviews'][name]['status'] != 'pending': print('refused: review is not pending'); sys.exit(1)
shas = [l.strip() for l in open(corr) if l.strip()]
d['reviews'][name].update(status='processed', corrections=shas, processed_at=now)
import os, tempfile
fd, tmp = tempfile.mkstemp(dir=os.path.dirname(path)); os.write(fd, json.dumps(d, indent=1).encode()); os.close(fd); os.replace(tmp, path)
print('processed:', name)
PY
  log "process $NAME"; exit 0
fi

if [ "$MODE" = "complete" ]; then
  NAME="${2:-}"; EVID="${3:-}"
  [ -n "$NAME" ] && [ -f "$EVID" ] || { echo "usage: complete <review> <evidence-file>"; exit 2; }
  grep -q '^VERIFIED: yes' "$EVID" || { log "complete refused for $NAME: evidence lacks 'VERIFIED: yes'"; echo "refused: evidence must contain 'VERIFIED: yes'"; exit 3; }
  python3 - "$STATE" "$NAME" "$EVID" "$NOW" <<'PY' || { log "complete refused for $NAME"; exit 4; }
import json, sys, os, tempfile
path, name, evid, now = sys.argv[1:5]
d = json.load(open(path))
if name not in d.get('reviews', {}): print('refused: unknown review'); sys.exit(1)
if d['reviews'][name]['status'] != 'processed': print('refused: review must be processed first'); sys.exit(1)
d['reviews'][name].update(status='completed', evidence=os.path.abspath(evid), completed_at=now)
fd, tmp = tempfile.mkstemp(dir=os.path.dirname(path)); os.write(fd, json.dumps(d, indent=1).encode()); os.close(fd); os.replace(tmp, path)
print('completed:', name)
PY
  log "complete $NAME"; exit 0
fi

# ---- run ----
if [ -f "$STATE" ] && ! python3 -c "import json;json.load(open('$STATE'))" 2>/dev/null; then
  log "state file corrupt; refusing to continue"; echo "state.json is corrupt; restore it from backup"; exit 5
fi
if ! git diff --quiet -- . ":!tools/handoff"; then log "refused: uncommitted tracked changes"; echo "refused: uncommitted changes"; exit 1; fi
if ! git fetch -q origin "$BRANCH" 2>"$ERR"; then
  log "fetch failed: $(head -c 160 "$ERR" | tr '\n' ' ')"
  printf '# Handoff run %s\nStatus: FETCH FAILED. State unchanged.\n' "$NOW" > "$OUT"; exit 1
fi
REMOTE="$(git rev-parse FETCH_HEAD)"
git ls-tree -r --name-only "$REMOTE" -- reviews/ | grep -E '\.md$' | grep -v '^reviews/README.md$' | sort > "$DIR/.remote_reviews"
python3 - "$STATE" "$REMOTE" "$NOW" "$DIR/.remote_reviews" "$DIR/last_new.txt" <<'PY'
import json, os, sys, tempfile
path, remote, now, rlist, newfile = sys.argv[1:6]
remote_reviews = [l.strip() for l in open(rlist) if l.strip()]
d = json.load(open(path)) if os.path.exists(path) else {"reviews": {}}
d.setdefault("reviews", {})  # migrate pre-lifecycle state files (they held no reviews)
new = []
for r in remote_reviews:
    if r not in d["reviews"]:
        d["reviews"][r] = {"status": "pending", "commit": remote, "first_seen": now}; new.append(r)
d["last_remote"] = remote; d["last_run"] = now
fd, tmp = tempfile.mkstemp(dir=os.path.dirname(path)); os.write(fd, json.dumps(d, indent=1).encode()); os.close(fd); os.replace(tmp, path)
open(newfile, "w").write("\n".join(new) + ("\n" if new else ""))
PY
NEW="$(cat "$DIR/last_new.txt" 2>/dev/null)"; LOCAL="$(git rev-parse HEAD)"
PENDING=$(python3 -c "import json;d=json.load(open('$STATE'));print(sum(1 for v in d.get('reviews',{}).values() if v.get('status')=='pending'))")
{
  echo "# Handoff run $NOW"
  echo "- Branch: $BRANCH   Local HEAD: ${LOCAL:0:10}   Remote HEAD: ${REMOTE:0:10}"
  if [ -n "$NEW" ]; then echo "- NEW review files recorded as PENDING:"; echo "$NEW" | sed 's/^/  - /'; echo "- Next action: a Claude Code session reads each pending review, implements verified corrections, commits them, runs 'process' with the commit list, rebuilds and runs QA, then runs 'complete' with verified evidence."; else echo "- No new review files."; fi
  echo "- Reviews pending: $PENDING"
} > "$OUT"
log "run complete; new=$(echo "$NEW" | grep -c .) remote=${REMOTE:0:10}"
cat "$OUT"
