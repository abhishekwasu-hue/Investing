#!/usr/bin/env bash
# Isolated tests of the handoff runner: local bare remote, producer and reviewer clones, synthetic review file.
# The real remote is never used. Results: test_results.md.
set -u
HERE="$(cd "$(dirname "$0")" && pwd)"; ROOT="$(cd "$HERE/../.." && pwd)"
T="${HANDOFF_TEST_DIR:-$ROOT/.handoff-test}"; rm -rf "$T"; mkdir -p "$T"
RUNNER="$HERE/run_handoff_cycle.sh"; BR="testbranch"; RES="$HERE/test_results.md"; PASS=0; FAIL=0; LINES=()
ok(){ PASS=$((PASS+1)); LINES+=("| $1 | PASS | $2 |"); }
ko(){ FAIL=$((FAIL+1)); LINES+=("| $1 | FAIL | $2 |"); }
export HANDOFF_BRANCH=$BR HANDOFF_DIR="$T/state"; mkdir -p "$HANDOFF_DIR"
git init -q --bare -b $BR "$T/remote.git"
git init -q -b $BR "$T/seed" && cd "$T/seed" && mkdir -p reviews && echo "# readme" > reviews/README.md && git add . && git -c user.email=t@t -c user.name=test commit -q -m "base" && git push -q "$T/remote.git" $BR
git clone -q -b $BR "$T/remote.git" "$T/producer" 2>/dev/null
export HANDOFF_REPO="$T/producer"; cd "$HANDOFF_REPO"
# T0 baseline run
bash "$RUNNER" run >/dev/null 2>&1 && grep -q "No new review files" "$HANDOFF_DIR/last_run.md" && ok "T0 baseline run" "no reviews; exit 0" || ko "T0 baseline run" "unexpected"
# T1 new synthetic review detected
git clone -q -b $BR "$T/remote.git" "$T/reviewer" && cd "$T/reviewer" && mkdir -p reviews && printf '# SYNTHETIC reviewer file (test only)\nFinding: synthetic.\n' > reviews/SYNTH-TEST-001.md && git add . && git -c user.email=r@t -c user.name=reviewer commit -q -m "synthetic review" && git push -q origin $BR
cd "$HANDOFF_REPO" && bash "$RUNNER" run >/dev/null 2>&1
python3 -c "import json,sys;d=json.load(open('$HANDOFF_DIR/state.json'));sys.exit(0 if d['reviews'].get('reviews/SYNTH-TEST-001.md',{}).get('status')=='pending' else 1)" && ok "T1 new-review detection" "recorded as pending" || ko "T1 new-review detection" "not recorded"
# T2 duplicate prevention
bash "$RUNNER" run >/dev/null 2>&1; N=$(python3 -c "import json;print(len(json.load(open('$HANDOFF_DIR/state.json'))['reviews']))"); [ "$N" = "1" ] && ok "T2 duplicate prevention" "one entry after rerun" || ko "T2 duplicate prevention" "entries=$N"
# T3 locking
( exec 8>"$HANDOFF_DIR/.runner.lock"; flock -x 8; sleep 6 ) & sleep 1
OUT3=$(bash "$RUNNER" run 2>&1); echo "$OUT3" | grep -q "another run is active" && ok "T3 lock" "second run refused while lock held" || ko "T3 lock" "$OUT3"
wait
# T4 failure recovery
BEFORE=$(md5sum < "$HANDOFF_DIR/state.json")
git remote set-url origin "$T/nowhere.git"; bash "$RUNNER" run >/dev/null 2>&1; RC=$?
AFTER=$(md5sum < "$HANDOFF_DIR/state.json")
[ $RC -eq 1 ] && [ "$BEFORE" = "$AFTER" ] && grep -q "FETCH FAILED" "$HANDOFF_DIR/last_run.md" && ok "T4 failure recovery" "fetch fails: exit 1, state byte-identical" || ko "T4 failure recovery" "rc=$RC"
git remote set-url origin "$T/remote.git"; bash "$RUNNER" run >/dev/null 2>&1 && ok "T4b recovery after restore" "next run succeeds" || ko "T4b recovery" "still failing"
# T5 checkpoint persistence (new process)
bash -c "python3 -c \"import json;print(json.load(open('$HANDOFF_DIR/state.json'))['reviews']['reviews/SYNTH-TEST-001.md']['status'])\"" | grep -q pending && ok "T5 checkpoint persistence" "pending survives a new process" || ko "T5 checkpoint" "lost"
# T6 lifecycle gating
EV="$T/evidence.txt"; echo "no verdict here" > "$EV"
bash "$RUNNER" complete reviews/SYNTH-TEST-001.md "$EV" >/dev/null 2>&1; [ $? -eq 3 ] && ok "T6a complete refused without VERIFIED line" "exit 3" || ko "T6a" "accepted"
bash "$RUNNER" complete reviews/SYNTH-TEST-001.md "$EV" >/dev/null 2>&1; printf 'VERIFIED: yes\n' > "$EV"
bash "$RUNNER" complete reviews/SYNTH-TEST-001.md "$EV" >/dev/null 2>&1; [ $? -eq 4 ] && ok "T6b complete refused while pending" "exit 4: must be processed first" || ko "T6b" "accepted while pending"
echo "0000000000000000000000000000000000000001" > "$T/corr_fake.txt"
bash "$RUNNER" process reviews/SYNTH-TEST-001.md "$T/corr_fake.txt" >/dev/null 2>&1; [ $? -eq 3 ] && ok "T6c process refused for a commit not in repo" "exit 3" || ko "T6c" "accepted fake commit"
# T6d-prep: a correction committed locally but NOT pushed must be refused
echo "synthetic correction" > correction.txt && git add correction.txt && git -c user.email=p@t -c user.name=producer commit -q -m "synthetic correction for test review" && LOCALSHA=$(git rev-parse HEAD)
echo "$LOCALSHA" > "$T/corr_unpushed.txt"
bash "$RUNNER" process reviews/SYNTH-TEST-001.md "$T/corr_unpushed.txt" >/dev/null 2>&1; [ $? -eq 3 ] && ok "T6f process refused for a correction not pushed to origin" "exit 3: not on authorised branch" || ko "T6f" "accepted an unpushed commit"
# merge the remote first (never force), then push the correction
git fetch -q origin $BR && git -c user.email=p@t -c user.name=producer merge -q --no-edit FETCH_HEAD 2>/dev/null; git push -q origin $BR 2>/dev/null
REALSHA=$(git rev-parse HEAD); echo "$REALSHA" > "$T/corr_real.txt"
bash "$RUNNER" process reviews/SYNTH-TEST-001.md "$T/corr_real.txt" >/dev/null 2>&1 && ok "T6d process accepted with a pushed correction commit" "status processed" || ko "T6d process" "refused"
bash "$RUNNER" complete reviews/SYNTH-TEST-001.md "$EV" >/dev/null 2>&1 && python3 -c "import json;d=json.load(open('$HANDOFF_DIR/state.json'));assert d['reviews']['reviews/SYNTH-TEST-001.md']['status']=='completed'" && ok "T6e complete accepted after processing and verification" "status completed" || ko "T6e" "not completed"
# T7 corrupt state refused
cp "$HANDOFF_DIR/state.json" "$T/state.bak"; echo "{bad" > "$HANDOFF_DIR/state.json"; bash "$RUNNER" run >/dev/null 2>&1; [ $? -eq 5 ] && ok "T7 corrupt state refused" "exit 5, no silent reset" || ko "T7" "not refused"
cp "$T/state.bak" "$HANDOFF_DIR/state.json"
{ echo "# Handoff runner test results (isolated, synthetic reviewer file)"; echo; echo "Run: $(date -u +%Y-%m-%dT%H:%M:%SZ). Remote: a local bare repository inside .handoff-test (not the real remote). Synthetic reviewer file: reviews/SYNTH-TEST-001.md."; echo; echo "| Test | Result | Detail |"; echo "|---|---|---|"; printf '%s\n' "${LINES[@]}"; echo; echo "Totals: $PASS passed, $FAIL failed."; echo; echo "Not tested: a real Claude Code invocation. The runner records state and prints the next action; it does not start Claude."; } > "$RES"
echo "passed=$PASS failed=$FAIL"
