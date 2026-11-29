# Consolidated acceptance matrix, EB001–EB010 (29 Nov 2026)

Three separate questions. Passing one does not imply the next.

## A. Manufacturing completion

| Criterion | EB001 | EB002 | EB003 | EB004 | EB005 | EB006 | EB007 | EB008 | EB009 | EB010 |
|---|---|---|---|---|---|---|---|---|---|---|
| EPUBCheck 5.4.0 (0 errors / 0 warnings) | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS |
| ZIP testzip and release-manifest SHA-256 | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS |
| Workbook fixture tests (formulas, boundaries) | PASS (EB001 toolkit recalc, V2.1 QA) | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS |
| Body text 10.2 pt (no shrink-to-fit) | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS |
| Sparse chapter-end pages (<45 words) | FAIL (pages 115) | FAIL (pages 54) | FAIL (pages 15, 24, 77, 86, 96) | FAIL (pages 9, 30, 53) | FAIL (pages 13, 50, 52) | FAIL (pages 14, 52) | FAIL (pages 33, 52) | FAIL (pages 20, 32, 36, 43, 49) | FAIL (pages 16, 51) | FAIL (pages 40, 52) |
| Page-by-page human visual review at readable size | FAIL (not completed; contact sheets only) | FAIL (not completed; contact sheets only) | FAIL (not completed; contact sheets only) | FAIL (not completed; contact sheets only) | FAIL (not completed; contact sheets only) | FAIL (not completed; contact sheets only) | FAIL (not completed; contact sheets only) | FAIL (not completed; contact sheets only) | FAIL (not completed; contact sheets only) | FAIL (not completed; contact sheets only) |
| Claim-level fact-check (every claim verified) | FAIL (register generated; claims not verified) | FAIL (register generated; claims not verified) | FAIL (register generated; claims not verified) | FAIL (register generated; claims not verified) | FAIL (register generated; claims not verified) | FAIL (register generated; claims not verified) | FAIL (register generated; claims not verified) | FAIL (register generated; claims not verified) | FAIL (register generated; claims not verified) | FAIL (register generated; claims not verified) |
| Calculations and formulas (tutorial and workbook) | PASS (V2.1 QA recalc) | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS |
| Prompt library produced (prompts UNTESTED) | PASS (static check only) | PASS (static check only) | PASS (static check only) | PASS (static check only) | PASS (static check only) | PASS (static check only) | PASS (static check only) | PASS (static check only) | PASS (static check only) | PASS (static check only) |
| Live AI prompt tests | BLOCKED (no model access; no credential requested) | BLOCKED (no model access; no credential requested) | BLOCKED (no model access; no credential requested) | BLOCKED (no model access; no credential requested) | BLOCKED (no model access; no credential requested) | BLOCKED (no model access; no credential requested) | BLOCKED (no model access; no credential requested) | BLOCKED (no model access; no credential requested) | BLOCKED (no model access; no credential requested) | BLOCKED (no model access; no credential requested) |
| Real-device phone and tablet test | BLOCKED (no device) | BLOCKED (no device) | BLOCKED (no device) | BLOCKED (no device) | BLOCKED (no device) | BLOCKED (no device) | BLOCKED (no device) | BLOCKED (no device) | BLOCKED (no device) | BLOCKED (no device) |
| Kindle Previewer test | BLOCKED (tool not available here) | BLOCKED (tool not available here) | BLOCKED (tool not available here) | BLOCKED (tool not available here) | BLOCKED (tool not available here) | BLOCKED (tool not available here) | BLOCKED (tool not available here) | BLOCKED (tool not available here) | BLOCKED (tool not available here) | BLOCKED (tool not available here) |
| India pricing evidence (INR) | BLOCKED (verified comparable ebooks insufficient) | BLOCKED (verified comparable ebooks insufficient) | BLOCKED (verified comparable ebooks insufficient) | BLOCKED (verified comparable ebooks insufficient) | BLOCKED (verified comparable ebooks insufficient) | BLOCKED (verified comparable ebooks insufficient) | BLOCKED (verified comparable ebooks insufficient) | BLOCKED (verified comparable ebooks insufficient) | BLOCKED (verified comparable ebooks insufficient) | BLOCKED (verified comparable ebooks insufficient) |
| USD pricing evidence (working band) | FAIL (too few fetched rows) | PASS (band from fetched rows) | PASS (band from fetched rows) | PASS (band from fetched rows) | PASS (band from fetched rows) | FAIL (too few fetched rows) | FAIL (too few fetched rows) | PASS (band from fetched rows) | PASS (band from fetched rows) | PASS (band from fetched rows) |
| Research register (sources with access dates) | PASS | PASS | FAIL (competitor scan only) | FAIL (competitor scan only) | FAIL (competitor scan only) | FAIL (competitor scan only) | FAIL (competitor scan only) | FAIL (competitor scan only) | FAIL (competitor scan only) | PASS |

Page counts (PDF): EB001 116, EB002 63, EB003 106, EB004 56, EB005 55, EB006 55, EB007 55, EB008 52, EB009 54, EB010 55

## B. External specialist approval (separate gates)

| Criterion | EB001 | EB002 | EB003 | EB004 | EB005 | EB006 | EB007 | EB008 | EB009 | EB010 |
|---|---|---|---|---|---|---|---|---|---|---|
| Specialist approval | N/A | N/A | N/A | N/A | N/A | BLOCKED (finance specialist review; external) | N/A (owner decision on inventory rule, not a specialist gate) | N/A | N/A | BLOCKED (legal and tax specialist review; external) |

N/A = no specialist gate defined for that book. BLOCKED = required approval not yet obtained.

## C. Commercial publication readiness

| Criterion | EB001 | EB002 | EB003 | EB004 | EB005 | EB006 | EB007 | EB008 | EB009 | EB010 |
|---|---|---|---|---|---|---|---|---|---|---|
| Owner approval and readiness | NOT READY | NOT READY | NOT READY | NOT READY | NOT READY | NOT READY | NOT READY | NOT READY | NOT READY | NOT READY |

Readiness requires: section A all PASS, the specialist gates in B resolved, and the owner's approval. None is met, so all books are NOT READY. EB001 is not in the same validation table as the other nine; its checks come from its own V2.1 QA report.
