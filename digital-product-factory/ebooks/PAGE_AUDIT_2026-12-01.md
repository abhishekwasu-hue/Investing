# Substantive page audit (tools/page_audit.py)

Substantive page audit for EB001-EB010 premium PDFs.
Owner definition (gate): rendered A5 pages excluding covers (first and last page), blank or near-blank pages
(fewer than 45 words and no image), table-of-contents pages, and reference/glossary pages.
Strict measure (reported alongside): pages from the owner measure that also carry at least 120 words of text.
Front matter (about, copyright) is excluded from both, to be conservative.

| Book | Rendered pages | Substantive (owner definition) | Strict (≥120 words) | Gate (≥100, owner definition) |
|---|---|---|---|---|
| EB001 | 126 | 116 | 97 | PASS |
| EB002 | 56 | 50 | 47 | FAIL (short by 50) |
| EB003 | 112 | 107 | 105 | PASS |
| EB004 | 50 | 46 | 41 | FAIL (short by 54) |
| EB005 | 48 | 43 | 37 | FAIL (short by 57) |
| EB006 | 49 | 44 | 40 | FAIL (short by 56) |
| EB007 | 48 | 44 | 39 | FAIL (short by 56) |
| EB008 | 44 | 38 | 32 | FAIL (short by 62) |
| EB009 | 47 | 43 | 37 | FAIL (short by 57) |
| EB010 | 48 | 43 | 40 | FAIL (short by 57) |
