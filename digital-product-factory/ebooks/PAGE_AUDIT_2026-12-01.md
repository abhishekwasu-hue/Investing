# Substantive page audit (tools/page_audit.py)

Substantive page audit for EB001-EB010 premium PDFs, using the same page classification as
tools/page_ledger.py (owner definition: excludes covers, everything before the first chapter heading,
references/glossary and near-blank pages; short pages count provisionally pending visual adjudication). Strict count = included pages with >=120 words.

Per-page detail: ebooks/EBxxx/qa/PAGE_LEDGER_2026-12-01.md.

| Book | Rendered pages | Confirmed substantive | Provisional (short pages not yet adjudicated) | Strict (≥120 words) | Gate (≥100 confirmed; fails closed) |
|---|---|---|---|---|---|
| EB001 | 125 | 114 | 0 | 98 | PASS |
| EB002 | 106 | 101 | 0 | 94 | PASS |
| EB003 | 113 | 108 | 0 | 105 | PASS |
| EB004 | 106 | 101 | 0 | 87 | PASS |
| EB005 | 105 | 100 | 0 | 97 | PASS |
| EB006 | 108 | 101 | 0 | 94 | PASS |
| EB007 | 108 | 103 | 0 | 93 | PASS |
| EB008 | 44 | 33 | 6 | 33 | FAIL (33 confirmed; short by 67) |
| EB009 | 47 | 36 | 6 | 36 | FAIL (36 confirmed; short by 64) |
| EB010 | 48 | 39 | 3 | 39 | FAIL (39 confirmed; short by 61) |
