# Handoff runner test results (isolated, synthetic reviewer file, subdirectory layout)

Run: 2026-11-29T02:26:32Z. Remote: local bare repository inside .handoff-test (not the real remote).

| Test | Result | Detail |
|---|---|---|
| T0 baseline run (subdirectory repo layout) | PASS | no reviews; exit 0 |
| T1 new-review detection (subdirectory layout) | PASS | pending; review commit and blob recorded |
| T2 duplicate prevention | PASS | one entry after rerun |
| T3 lock | PASS | second run refused while lock held |
| T4 failure recovery | PASS | fetch fails: exit 1, state byte-identical |
| T4b recovery after restore | PASS | next run succeeds |
| T5 checkpoint persistence | PASS | pending survives a new process |
| T6a complete refused while pending | PASS | non-zero exit |
| T6b process refused: empty corrections file | PASS | exit 3 |
| T6c process refused: correction older than review | PASS | exit 3 |
| T6d process refused: correction not pushed | PASS | exit 3 |
| T6e process accepted with pushed correction newer than review | PASS | status processed |
| T6f complete refused: 'VERIFIED: yes-but' | PASS | exit 4 |
| T6g complete refused: CORRECTIONS line does not match processed commits | PASS | exit 4 |
| T6h complete refused: evidence not committed to git | PASS | exit 3 |
| T6i complete accepted with exact committed evidence | PASS | status completed |
| T7 revised review detected by blob and returned to pending | PASS | revised flag set; previous blob kept in history |
| T7b evidence files are not reviews | PASS | no evidence or .txt entries in state |
| T8 dirty tree refuses the run | PASS | exit 1 |
| T9 state-write failure reported | PASS | exit 6; state unchanged |
| T10 corrupt state refused | PASS | exit 5; no silent reset |

Totals: 21 passed, 0 failed.

Not tested: a real Claude Code invocation. The runner records state and prints the next action; it does not start Claude. Test-only hook: HANDOFF_FAIL_WRITE=1 forces a state-write failure.
