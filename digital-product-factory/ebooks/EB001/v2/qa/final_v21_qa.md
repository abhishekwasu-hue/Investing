# EB001 V2.1 final QA results (28 Nov 2026)

| Check | Result |
|---|---|
| Premium PDF pages | 116 |
| Premium PDF contains 'undefined' | False |
| Premium PDF orphaned labels | 0 |
| Sample_Preview pages | 16 |
| AI_Prompt_Library pages | 12 |
| Business_Workbook pages | 8 |
| 90_Day_Implementation_Planner pages | 4 |
| DOCX rendered pages (LibreOffice) | 59 |
| ZIP testzip | OK |
| Manifest hash mismatches | none |
| EPUBCheck 5.4.0 | 0 fatals, 0 errors, 0 warnings (see qa/v21/epubcheck.txt, run above) |
| Static prompt check | 42 of 42 pass static rules (not live tests) |
| Viewport tests | Simulated in Chromium at 375 px and 768 px: no horizontal overflow (not physical devices) |
| Toolkit formulas | Recalculated by LibreOffice; key values match hand checks |

## Not tested
- Live AI prompt tests (no model endpoint; 401 from router).
- Physical phone and tablet devices.
- Every page at full resolution (contact-sheet review in V2.0 covered all pages at thumbnail size; V2.1 changed pages checked at readable size: chapter 5 table, chapter 10 opener, exception table).
- Claude Code invocation by the handoff runner.

## Limits
- Some chapters keep their original prose; V2.1 targeted chapters 2, 8, 9, 10, 11, 12.
- A few short chapter-end pages remain due to keep-together rules (page count now 116).
