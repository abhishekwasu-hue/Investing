# Handoff runner — operating instructions

## What it does
`run_handoff_cycle.sh` fetches the authorised branch (`ccr-0b0b0dcc-uue4vt`), finds reviewer files in `reviews/`, and records each new file as **pending** in `state.json`. It then writes `last_run.md`, which says what needs production work.

## Review lifecycle (enforced by the script)
1. **pending** — recorded by `run`. Created once per file (duplicates are not added).
2. **processed** — `process <review> <corrections-file>`. The file lists commit SHAs of the corrections. Each SHA must exist in the repository **and** be on the fetched remote branch. A local-only commit is refused.
3. **completed** — `complete <review> <evidence-file>`. The evidence file must contain the line `VERIFIED: yes`, and the review must already be processed. Verification (rebuild, QA, tests) is the producer's job; the script checks only the recorded evidence.

Commands:
```
bash tools/handoff/run_handoff_cycle.sh run
bash tools/handoff/run_handoff_cycle.sh process reviews/<file>.md <corrections.txt>
bash tools/handoff/run_handoff_cycle.sh complete reviews/<file>.md <evidence.txt>
bash tools/handoff/run_handoff_cycle.sh status
```

## Safety
- **Lock:** `flock` on `.runner.lock`; a second run exits without change.
- **Failure recovery:** if the fetch fails, the state file is unchanged and the run exits 1.
- **Checkpoints:** state is written atomically (temporary file, then rename), so an interrupted write cannot corrupt it.
- **Corrupt state:** refused with exit 5. Restore from backup; the script never resets silently.
- **No publication, no spending, no force-push, no edits to books.** It does not start Claude Code.

## Tests
`bash tools/handoff/test_handoff.sh` runs 14 scenarios against an isolated local remote with a **synthetic** reviewer file. Results are in `test_results.md`. The real remote is never used.

## What is NOT automated
- No Claude Code invocation has been tested. The runner prints the next action; a Claude Code session must read it and act. A file in GitHub does not start Claude by itself.
- Scheduling (cron or similar) is the operator's choice. Run it only while a Claude Code session is available to act on the output.
