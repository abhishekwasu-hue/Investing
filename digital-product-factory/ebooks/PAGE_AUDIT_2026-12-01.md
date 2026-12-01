# Substantive page audit (tools/page_audit.py)

Substantive page audit for EB001-EB010 premium PDFs, using the same page classification as
tools/page_ledger.py (owner definition: excludes covers, everything before the first chapter heading,
references/glossary and near-blank pages; short pages count provisionally pending visual adjudication). Strict count = included pages with >=120 words.

Per-page detail: ebooks/EBxxx/qa/PAGE_LEDGER_2026-12-01.md.

| Book | Rendered pages | Substantive (owner definition) | Short pages still pending visual adjudication | Strict (≥120 words) | Gate (≥100) |
|---|---|---|---|---|---|
| EB001 | 125 | 114 | 0 | 97 | PASS |
| EB002 | 106 | 101 | 0 | 94 | PASS |
| EB003 | 113 | 108 | 0 | 105 | PASS |
| EB004 | 106 | 101 | 0 | 87 | PASS |
| EB005 | 105 | 100 | 0 | 97 | PASS |
| EB006 | 108 | 101 | 0 | 94 | PASS |
| EB007 | 107 | 102 | 0 | 92 | PASS |
| EB008 | 44 | 39 | 6 | 33 | FAIL (short by 61) |
| EB009 | 47 | 42 | 6 | 36 | FAIL (short by 58) |
| EB010 | 48 | 42 | 3 | 39 | FAIL (short by 58) |
