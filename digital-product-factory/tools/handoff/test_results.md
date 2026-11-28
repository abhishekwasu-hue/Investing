# Handoff runner test results (isolated, synthetic reviewer file)

Run: 2026-11-28T18:10:24Z. Remote: a local bare repository inside .handoff-test (not the real remote). Synthetic reviewer file: reviews/SYNTH-TEST-001.md.

| Test | Result | Detail |
|---|---|---|
| T0 baseline run | PASS | no reviews; exit 0 |
| T1 new-review detection | PASS | recorded as pending |
| T2 duplicate prevention | PASS | one entry after rerun |
| T3 lock | PASS | second run refused while lock held |
| T4 failure recovery | PASS | fetch fails: exit 1, state byte-identical |
| T4b recovery after restore | PASS | next run succeeds |
| T5 checkpoint persistence | PASS | pending survives a new process |
| T6a complete refused without VERIFIED line | PASS | exit 3 |
| T6b complete refused while pending | PASS | exit 4: must be processed first |
| T6c process refused for a commit not in repo | PASS | exit 3 |
| T6f process refused for a correction not pushed to origin | PASS | exit 3: not on authorised branch |
| T6d process accepted with a pushed correction commit | PASS | status processed |
| T6e complete accepted after processing and verification | PASS | status completed |
| T7 corrupt state refused | PASS | exit 5, no silent reset |

Totals: 14 passed, 0 failed.

Not tested: a real Claude Code invocation. The runner records state and prints the next action; it does not start Claude.
