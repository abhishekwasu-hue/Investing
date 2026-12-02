# Substantive page audit (tools/page_audit.py)

Substantive page audit for EB001-EB010 premium PDFs, using the same page classification as
tools/page_ledger.py (owner definition: excludes covers, everything before the first chapter heading,
references/glossary and near-blank pages; short pages count provisionally pending visual adjudication). Strict count = included pages with >=120 words.

Per-page detail: ebooks/EBxxx/qa/PAGE_LEDGER_2026-12-01.md.

| Book | Rendered pages | Confirmed substantive | Provisional (short pages not yet adjudicated) | Strict (≥120 words) | Gate (≥100 confirmed; fails closed) |
|---|---|---|---|---|---|
| EB001 | 127 | 114 | 0 | 100 | PASS |
| EB002 | 109 | 102 | 0 | 97 | PASS |
| EB003 | 113 | 107 | 0 | 104 | PASS |
| EB004 | 107 | 101 | 0 | 89 | PASS |
| EB005 | 108 | 102 | 0 | 94 | PASS |
| EB006 | 110 | 103 | 0 | 96 | PASS |
| EB007 | 109 | 103 | 0 | 95 | PASS |
| EB008 | 109 | 103 | 0 | 100 | PASS |
| EB009 | 114 | 108 | 0 | 96 | PASS |
| EB010 | 122 | 113 | 0 | 100 | PASS |
