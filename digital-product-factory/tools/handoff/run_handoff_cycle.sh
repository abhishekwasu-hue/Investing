#!/usr/bin/env bash
# Safe handoff cycle: lock, fetch, detect new review files, record state. Does not publish or modify books.
set -u
REPO="$(cd "$(dirname "$0")/../.." && pwd)"; cd "$REPO" || exit 1
BRANCH="ccr-0b0b0dcc-uue4vt"; DIR="tools/handoff"; LOCK="$DIR/.runner.lock"; STATE="$DIR/state.json"; LOG="$DIR/runner.log"; OUT="$DIR/last_run.md"
exec 9>"$LOCK"
if ! flock -n 9; then echo "another run is active; exiting" | tee -a "$LOG"; exit 0; fi
NOW="$(date -u +%Y-%m-%dT%H:%M:%SZ)"
if ! git diff --quiet -- . ':!tools/handoff' ; then
  echo "- $NOW: refused: uncommitted changes to tracked files" >> "$LOG"
  printf '# Handoff run %s\nStatus: REFUSED (uncommitted changes to tracked files). Commit or stash, then rerun.\n' "$NOW" > "$OUT"; exit 1
fi
if ! git fetch -q origin "$BRANCH" 2>"$DIR/fetch.err"; then
  echo "- $NOW: fetch failed: $(head -c 200 "$DIR/fetch.err")" >> "$LOG"
  printf '# Handoff run %s\nStatus: FETCH FAILED. See runner.log. No changes made.\n' "$NOW" > "$OUT"; exit 1
fi
REMOTE="$(git rev-parse FETCH_HEAD)"; LOCAL="$(git rev-parse HEAD)"
LAST_SEEN="$(python3 -c "import json,sys;print(json.load(open('$STATE')).get('last_remote','') if __import__('os').path.exists('$STATE') else '')")"
NEW_REVIEWS="$(git ls-tree -r --name-only "$REMOTE" -- reviews/ 2>/dev/null | sort)"
SEEN_REVIEWS="$(python3 -c "import json,os;p='$STATE';print('\n'.join(json.load(open(p)).get('reviews_seen',[])) if os.path.exists(p) else '')" | sort)"
COMMON="$(comm -23 <(echo "$NEW_REVIEWS" | sed '/^$/d') <(echo "$SEEN_REVIEWS" | sed '/^$/d'))"
{
  echo "# Handoff run $NOW"
  echo "- Branch: $BRANCH"
  echo "- Local HEAD: $LOCAL"
  echo "- Remote HEAD: $REMOTE"
  if [ "$LOCAL" = "$REMOTE" ]; then echo "- Local and remote are the same commit."; else echo "- Remote differs from local: merge with 'git merge --no-edit FETCH_HEAD' in a Claude Code session (never force-push)."; fi
  if [ -n "$COMMON" ]; then echo "- NEW review files (not yet processed):"; echo "$COMMON" | sed 's/^/  - /'; echo "- Next action: Claude Code reads these reviews, implements verified corrections, rebuilds, runs QA, updates STATUS.md, commits and pushes."; else echo "- No new review files."; fi
} > "$OUT"
python3 - "$STATE" "$REMOTE" "$NEW_REVIEWS" <<'PY'
import json, sys, os
path, remote, reviews = sys.argv[1], sys.argv[2], sys.argv[3]
seen = json.load(open(path)).get('reviews_seen', []) if os.path.exists(path) else []
allrev = sorted(set(seen) | set(r for r in reviews.split('\n') if r))
json.dump({"last_remote": remote, "reviews_seen": allrev}, open(path, 'w'), indent=1)
PY
echo "- $NOW: cycle complete; remote=$REMOTE" >> "$LOG"
cat "$OUT"
