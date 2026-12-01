# Substantive page audit (tools/page_audit.py)

Substantive page audit for EB001-EB010 premium PDFs, using the same page classification as
tools/page_ledger.py (owner definition: excludes covers, contents, front matter, references/glossary and
near-blank pages; diagram, table and box pages count). Strict count = included pages with >=120 words.

Per-page detail: ebooks/EBxxx/qa/PAGE_LEDGER_2026-12-01.md.

| Book | Rendered pages | Substantive (owner definition) | Strict (≥120 words) | Gate (≥100) |
|---|---|---|---|---|
| EB001 | 126 | 116 | 97 | PASS |
| EB002 | 56 | 50 | 47 | FAIL (short by 50) |
| EB003 | 112 | 108 | 106 | PASS |
| EB004 | 50 | 46 | 41 | FAIL (short by 54) |
| EB005 | 48 | 43 | 37 | FAIL (short by 57) |
| EB006 | 49 | 44 | 40 | FAIL (short by 56) |
| EB007 | 48 | 44 | 39 | FAIL (short by 56) |
| EB008 | 44 | 40 | 33 | FAIL (short by 60) |
| EB009 | 47 | 43 | 37 | FAIL (short by 57) |
| EB010 | 48 | 43 | 40 | FAIL (short by 57) |
