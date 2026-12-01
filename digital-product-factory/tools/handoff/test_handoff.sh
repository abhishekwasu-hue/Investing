#!/usr/bin/env bash
# Isolated tests of the handoff runner. Local bare remote, reviewer and producer clones, synthetic review.
# Layout mirrors the real repo: the git root holds a subdirectory 'digital-product-factory/' with reviews/.
# The real remote is never touched. Results: test_results.md.
set -u
HERE="$(cd "$(dirname "$0")" && pwd)"; ROOT="$(cd "$HERE/../.." && pwd)"
T="${HANDOFF_TEST_DIR:-$ROOT/.handoff-test}"; rm -rf "$T"; mkdir -p "$T"
RUNNER="$HERE/run_handoff_cycle.sh"; BR="testbranch"; RES="$HERE/test_results.md"; PASS=0; FAIL=0; LINES=()
ok(){ PASS=$((PASS+1)); LINES+=("| $1 | PASS | $2 |"); }
ko(){ FAIL=$((FAIL+1)); LINES+=("| $1 | FAIL | $2 |"); }
export HANDOFF_BRANCH=$BR HANDOFF_DIR="$T/state"; mkdir -p "$HANDOFF_DIR"
git init -q --bare -b $BR "$T/remote.git"
git init -q -b $BR "$T/seed" && cd "$T/seed" && mkdir -p digital-product-factory/reviews && echo "# readme" > digital-product-factory/reviews/README.md && git add . && git -c user.email=t@t -c user.name=test commit -q -m "base" && git push -q "$T/remote.git" $BR 2>/dev/null
git clone -q -b $BR "$T/remote.git" "$T/producer" 2>/dev/null
REPO_SUB="$T/producer/digital-product-factory"; mkdir -p "$REPO_SUB"
export HANDOFF_REPO="$REPO_SUB"
cd "$T/producer"; BASE=$(git rev-list --max-parents=0 HEAD)
# T0 baseline from a subdirectory layout
(cd "$REPO_SUB" && bash "$RUNNER" run >/dev/null 2>&1) && grep -q "No new or revised" "$HANDOFF_DIR/last_run.md" && ok "T0 baseline run (subdirectory repo layout)" "no reviews; exit 0" || ko "T0 baseline" "unexpected"
# reviewer pushes a synthetic review under digital-product-factory/reviews/
git clone -q -b $BR "$T/remote.git" "$T/reviewer" 2>/dev/null && cd "$T/reviewer" && mkdir -p digital-product-factory/reviews && printf '# SYNTHETIC reviewer file (test only)\nFinding: synthetic.\n' > digital-product-factory/reviews/SYNTH-TEST-001.md && git add . && git -c user.email=r@t -c user.name=reviewer commit -q -m "synthetic review" && git push -q origin $BR 2>/dev/null
REVIEW_COMMIT=$(git rev-parse HEAD)
cd "$REPO_SUB" && bash "$RUNNER" run >/dev/null 2>&1
REV="reviews/SYNTH-TEST-001.md"
python3 -c "import json;d=json.load(open('$HANDOFF_DIR/state.json'));r=d['reviews']['$REV'];import sys;sys.exit(0 if r['status']=='pending' and r['commit']=='$REVIEW_COMMIT' and len(r['blob'])==40 else 1)" && ok "T1 new-review detection (subdirectory layout)" "pending; review commit and blob recorded" || ko "T1 detection" "state wrong"
bash "$RUNNER" run >/dev/null 2>&1; N=$(python3 -c "import json;print(len(json.load(open('$HANDOFF_DIR/state.json'))['reviews']))"); [ "$N" = "1" ] && ok "T2 duplicate prevention" "one entry after rerun" || ko "T2" "entries=$N"
( exec 8>"$HANDOFF_DIR/.runner.lock"; flock -x 8; sleep 5 ) & sleep 1
OUT3=$(bash "$RUNNER" run 2>&1); echo "$OUT3" | grep -q "another run is active" && ok "T3 lock" "second run refused while lock held" || ko "T3 lock" "$OUT3"
wait
BEFORE=$(md5sum < "$HANDOFF_DIR/state.json"); git -C "$REPO_SUB" remote set-url origin "$T/nowhere.git" 2>/dev/null; cd "$REPO_SUB" && git remote set-url origin "$T/nowhere.git"; bash "$RUNNER" run >/dev/null 2>&1; RC=$?
[ $RC -eq 1 ] && [ "$BEFORE" = "$(md5sum < "$HANDOFF_DIR/state.json")" ] && ok "T4 failure recovery" "fetch fails: exit 1, state byte-identical" || ko "T4" "rc=$RC"
git remote set-url origin "$T/remote.git"; bash "$RUNNER" run >/dev/null 2>&1 && ok "T4b recovery after restore" "next run succeeds" || ko "T4b" "still failing"
bash -c "python3 -c \"import json;print(json.load(open('$HANDOFF_DIR/state.json'))['reviews']['$REV']['status'])\"" | grep -q pending && ok "T5 checkpoint persistence" "pending survives a new process" || ko "T5" "lost"
EV="$T/evidence.txt"
# T6 negatives (before any correction exists)
bash "$RUNNER" complete $REV "$T/evidence.txt" >/dev/null 2>&1; [ $? -ne 0 ] && ok "T6a complete refused while pending" "non-zero exit" || ko "T6a" "accepted while pending"
: > "$T/corr_empty.txt"; bash "$RUNNER" process $REV "$T/corr_empty.txt" >/dev/null 2>&1; [ $? -eq 3 ] && ok "T6b process refused: empty corrections file" "exit 3" || ko "T6b" "accepted empty list"
echo "$BASE" > "$T/corr_old.txt"; bash "$RUNNER" process $REV "$T/corr_old.txt" >/dev/null 2>&1; [ $? -eq 3 ] && ok "T6c process refused: correction older than review" "exit 3" || ko "T6c" "accepted older commit"
cd "$T/producer" && echo "synthetic correction" > correction.txt && git add correction.txt && git -c user.email=p@t -c user.name=producer commit -q -m "synthetic correction" && LOCALSHA=$(git rev-parse HEAD)
echo "$LOCALSHA" > "$T/corr_unpushed.txt"; cd "$REPO_SUB" && bash "$RUNNER" process $REV "$T/corr_unpushed.txt" >/dev/null 2>&1; [ $? -eq 3 ] && ok "T6d process refused: correction not pushed" "exit 3" || ko "T6d" "accepted unpushed"
cd "$T/producer" && git fetch -q origin $BR && git -c user.email=p@t -c user.name=producer merge -q --no-edit FETCH_HEAD 2>/dev/null; git push -q origin $BR 2>/dev/null
REALSHA=$(git rev-parse HEAD); echo "$REALSHA" > "$T/corr_real.txt"; cd "$REPO_SUB" && bash "$RUNNER" process $REV "$T/corr_real.txt" >/dev/null 2>&1 && ok "T6e process accepted with pushed correction newer than review" "status processed" || ko "T6e" "refused"
# evidence checks: each must fail
mk(){ printf '%s\n' "$@" > "$T/ev_$1.txt"; }
printf 'VERIFIED: yes-but\nREVIEW: %s\nBLOB: %s\nCORRECTIONS: %s\n' "$REV" "$(python3 -c "import json;print(json.load(open('$HANDOFF_DIR/state.json'))['reviews']['$REV']['blob'])")" "$REALSHA" > "$T/ev_yesbut.txt"
cp "$T/ev_yesbut.txt" "$REPO_SUB/ev_yesbut.txt" && (cd "$REPO_SUB" && git add ev_yesbut.txt && git -c user.email=p@t -c user.name=producer commit -q -m "yes-but evidence" && git push -q origin $BR 2>/dev/null)
bash "$RUNNER" complete $REV ev_yesbut.txt >/dev/null 2>&1; [ $? -eq 4 ] && ok "T6f complete refused: 'VERIFIED: yes-but'" "exit 4" || ko "T6f" "accepted yes-but"
printf 'VERIFIED: yes\nREVIEW: %s\nBLOB: %s\nCORRECTIONS: %s\n' "$REV" "$(python3 -c "import json;print(json.load(open('$HANDOFF_DIR/state.json'))['reviews']['$REV']['blob'])")" "$BASE" > "$T/ev_wrongcorr.txt"
git -C "$REPO_SUB" add -A 2>/dev/null; cp "$T/ev_wrongcorr.txt" "$REPO_SUB/ev_wrongcorr.txt" && (cd "$REPO_SUB" && git add ev_wrongcorr.txt && git -c user.email=p@t -c user.name=producer commit -q -m "test evidence" && git push -q origin $BR 2>/dev/null)
bash "$RUNNER" complete $REV ev_wrongcorr.txt >/dev/null 2>&1; [ $? -eq 4 ] && ok "T6g complete refused: CORRECTIONS line does not match processed commits" "exit 4" || ko "T6g" "accepted wrong corrections"
printf 'VERIFIED: yes\nREVIEW: %s\nBLOB: %s\nCORRECTIONS: %s\n' "$REV" "$(python3 -c "import json;print(json.load(open('$HANDOFF_DIR/state.json'))['reviews']['$REV']['blob'])")" "$REALSHA" > "$T/ev_untracked.txt"
bash "$RUNNER" complete $REV "$T/ev_untracked.txt" >/dev/null 2>&1; [ $? -eq 3 ] && ok "T6h complete refused: evidence not committed to git" "exit 3" || ko "T6h" "accepted untracked evidence"
printf 'VERIFIED: yes\nREVIEW: %s\nBLOB: %s\nCORRECTIONS: %s\n' "$REV" "$(python3 -c "import json;print(json.load(open('$HANDOFF_DIR/state.json'))['reviews']['$REV']['blob'])")" "$REALSHA" > "$REPO_SUB/ev_ok.txt"
(cd "$REPO_SUB" && git add ev_ok.txt && git -c user.email=p@t -c user.name=producer commit -q -m "verification evidence for synthetic review" && git push -q origin $BR 2>/dev/null)
bash "$RUNNER" complete $REV ev_ok.txt >/dev/null 2>&1 && python3 -c "import json;assert json.load(open('$HANDOFF_DIR/state.json'))['reviews']['$REV']['status']=='completed'" && ok "T6i complete accepted with exact committed evidence" "status completed" || ko "T6i" "not completed"
# T7 revision: reviewer revises the same file -> pending again, history kept
cd "$T/reviewer" && git pull -q --no-edit origin $BR && printf '# SYNTHETIC reviewer file (revised)\nFinding: revised synthetic.\n' > digital-product-factory/reviews/SYNTH-TEST-001.md && git add . && git -c user.email=r@t -c user.name=reviewer commit -q -m "revise synthetic review" && git push -q origin $BR 2>/dev/null
cd "$REPO_SUB" && git fetch -q origin $BR 2>/dev/null; bash "$RUNNER" run >/dev/null 2>&1
python3 -c "import json;r=json.load(open('$HANDOFF_DIR/state.json'))['reviews']['$REV'];assert r['status']=='pending' and r.get('revised') and len(r.get('history',[]))==1" && ok "T7 revised review detected by blob and returned to pending" "revised flag set; previous blob kept in history" || ko "T7 revision" "not detected"
# T7b evidence and sub-folder files are never treated as reviews
mkdir -p "$REPO_SUB/reviews/evidence" && printf 'VERIFIED: yes\n' > "$REPO_SUB/reviews/evidence/some.evidence.txt" && (cd "$REPO_SUB" && git add reviews/evidence && git -c user.email=p@t -c user.name=producer commit -q -m "evidence only" && git push -q origin $BR 2>/dev/null)
bash "$RUNNER" run >/dev/null 2>&1; python3 -c "import json,sys;d=json.load(open('$HANDOFF_DIR/state.json'));bad=[k for k in d['reviews'] if '/evidence/' in k or not k.endswith('.md')];sys.exit(1 if bad else 0)" && ok "T7b evidence files are not reviews" "no evidence or .txt entries in state" || ko "T7b" "evidence treated as a review"
# T8 untracked change in working tree refuses the run
touch "$REPO_SUB/stray-untracked.txt"; bash "$RUNNER" run >/dev/null 2>&1; [ $? -eq 1 ] && ok "T8 dirty tree refuses the run" "exit 1" || ko "T8" "ran with a stray file"; rm -f "$REPO_SUB/stray-untracked.txt"
# T9 state-write failure is reported, not swallowed
MD=$(md5sum < "$HANDOFF_DIR/state.json"); HANDOFF_FAIL_WRITE=1 bash "$RUNNER" run >/dev/null 2>&1; RC=$?
[ $RC -eq 6 ] && [ "$MD" = "$(md5sum < "$HANDOFF_DIR/state.json")" ] && ok "T9 state-write failure reported" "exit 6; state unchanged" || ko "T9" "rc=$RC"
# T10 corrupt state refused
cp "$HANDOFF_DIR/state.json" "$T/state.bak"; echo "{bad" > "$HANDOFF_DIR/state.json"; bash "$RUNNER" run >/dev/null 2>&1; [ $? -eq 5 ] && ok "T10 corrupt state refused" "exit 5; no silent reset" || ko "T10" "not refused"; cp "$T/state.bak" "$HANDOFF_DIR/state.json"
{ echo "# Handoff runner test results (isolated, synthetic reviewer file, subdirectory layout)"; echo; echo "Run: $(date -u +%Y-%m-%dT%H:%M:%SZ). Remote: local bare repository inside .handoff-test (not the real remote)."; echo; echo "| Test | Result | Detail |"; echo "|---|---|---|"; printf '%s\n' "${LINES[@]}"; echo; echo "Totals: $PASS passed, $FAIL failed."; echo; echo "Not tested: a real Claude Code invocation. The runner records state and prints the next action; it does not start Claude. Test-only hook: HANDOFF_FAIL_WRITE=1 forces a state-write failure."; } > "$RES"
echo "passed=$PASS failed=$FAIL"
