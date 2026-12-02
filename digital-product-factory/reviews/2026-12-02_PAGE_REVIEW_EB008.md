# EB008 AI Productivity for Entrepreneurs: AI page and claim review

- Date: 2 December 2026
- Method: `pdftoppm -r 75` on `ebooks/EB008/v2/final/EB008_V2_Premium_Ebook.pdf` (built 2 Dec 2026 with the fixed shared builder), two pages per image side by side, every image read at full size. **Pages viewed: 109 of 109** (both covers included). Text checks were cross-checked against `manuscript/*.md`, `chapter_extras.json`, `book.json` and the time-audit workbook. After the fixes, every changed page was found by a pixel comparison and viewed again (35 pages after the first rebuild, 1 page after the second).
- EPUB table check: `v2/final/EB008_V2_Ebook.epub` holds 14 `<table>` elements, which matches the 14 pipe tables in the manuscript. No raw `|---` text appears in the EPUB. No change was needed.
- Scope of edits: `ebooks/EB008/manuscript/*.md`, `ebooks/EB008/chapter_extras.json`, `ebooks/EB008/book.json`, `ebooks/EB008/qa/claim_verification.json`, `ebooks/EB008/qa/WORKED_ARITHMETIC_CHECK_2026-12-01.md`. No shared tool and no other book was edited. This review made no commit (the coordinator's checkpoint commits `d7b20fb` and `dd079f0` picked up the manuscript edits while the review was running).
- Other books are named by full title, never by product code.

## 1. Page findings and fixes

Page numbers are the printed page numbers. PDF page = printed page + 1.

| Page | Issue | Fix applied (file: change) |
|---|---|---|
| 2 | About text named other books by product code ("business operating model (EB002)", "functions of a business (EB001)") | book.json: now names *The One-Person AI Company* and *AI for Small Business Owners* |
| 2–3 | Contradiction: "Part IV (Chapters 11–22)", but Chapter 10 is labelled PART IV · CHAPTER 10 | book.json: "Part IV opens with the monthly review and the 90-day system (Chapter 10); Chapters 11–22 then extend the system to…" |
| 7 vs 103 | Two hypothetical translators each with exactly 67 items but different places and outcome counts (Ch 1 vs Appendix B1) read as one case with conflicting figures | ch01: the Ch 1 example is now a tutor with 58 items (no other figure depended on 67) |
| 9 | Unsupported generalisation: "It usually surprises people: the time spent on email … is often larger than expected" | ch02: "It can show something you did not expect: for example…" |
| 10 | Production language and file name: "The worksheet in this package (EB008_time_audit.xlsx)" | ch02: "The time-audit workbook supplied with this book" |
| 11 vs 12 | Figures disagree: the first sheet's synthetic week has client work at 46.07%, but the comparison sheet's "first audit" has 41% and an extra category, with no explanation | ch02: states that the second sheet holds a separate synthetic example with its own figures, including unlogged interruptions |
| 20–21 | Logic error: rule 1 says "nearest deadline first", but the Friday client report was ordered 1 and the Thursday tax documents 2 | ch04: tax documents (Thursday) are now order 1, client report (Friday) order 2 |
| 28 | Unsupported claim: a card "saves hours of rework" | ch06: "can save a great deal of rework" |
| 30 | "roughly 80 minutes" for an exact 20 × 4 = 80 | ch06: "80 minutes over four weeks" |
| 33 | Unsupported superlative: the decision log "is the most valuable reference you will keep" | ch07: "a valuable reference to keep" |
| 34 | Broken word in table header: "Options considere / d" | ch07: header shortened to "Options" |
| 42 | Product code: "Rebuild the capacity sheet from EB002" | ch09: now *The One-Person AI Company* (checked: its Appendix A tutorial uses a Capacity sheet) |
| 44 | Wrong statement: "The final chapter sets a monthly review…" in Chapter 10 of 22 | ch10: "This chapter sets…" |
| 45 | Product code: "The EB008 time-audit worksheet" | ch10: "The time-audit workbook supplied with this book" |
| 48 | Unsupported claim that contradicts Ch 2's own data: messaging takes "more time than any single piece of client work. The time audit … usually confirms it" (Ch 2 shows client work 46%, messages 19%) | ch11: "take more time than they expect. The time audit in Chapter 2 shows how much." |
| 48 | "A common pattern is two or three sessions" (unsourced) | ch11: "One workable pattern is…" |
| 49, 52 | Unsupported superlative: an undecided message "is the most expensive kind" (text and Key takeaways) | ch11: "wastes time: it will be read again"; chapter_extras.json takeaway: "Decide each message when you read it; an undecided message gets read again." |
| 49 | "Most entrepreneurs write the same few replies" | ch11: "Many entrepreneurs…" |
| 50 | Unchecked vendor generalisation: "Most email and messaging tools let you sort…" | ch11: "Many email and messaging tools offer rules or filters … (check what yours supports)" |
| 54 | Legal point without professional direction: "many places have legal rules about recording conversations" | ch12: recording can be subject to legal rules and client contracts; check what applies and take legal advice if unsure |
| 58 | Unsupported: "The last step is the one most often skipped" | ch13: "The last step is easy to skip." |
| 58–59 | Arithmetic logic error: capacity 96 h; projects 60 + 40 kept = 100 h, which exceeds capacity, yet the text says "leaving a small margin". Also "roughly 96" for an exact 8 × 12 | ch13: estimates now 50, 40 and 30 (120 h); two kept projects 90 h, a 6-hour margin; "so 96 hours". Arithmetic record updated |
| 69 | Unsupported: tools "often cost more time than they save" | ch16: "can cost more time" |
| 74 | Absolute claim: "Plans that use every available hour fail at the first surprise" | ch17: "A plan that uses every available hour has no room for the first surprise." |
| 79 | Unsourced statistic-like claim: "Most late payments come from unclear terms or slow invoicing, not from bad clients" | ch18: "Unclear terms and slow invoicing are two causes of late payment that you control." |
| 83 | "estimates usually run over" | ch19: "often run over" |
| 89 | Legal claim "some laws set short time limits" with no example | ch20: added a verified example: UK regulator guidance, notifiable breach reported within 72 hours (source in References) |
| 91 | Unsupported generalisation: "Most people can start a routine; fewer keep it going…" | ch21: "Starting a routine is easy; keeping it going after the first busy week is harder." |
| 100 | Production language and file path: "file templates/EB008_time_audit.xlsx"; "SUM is not confirmed there in this review" | ap-A: names the supplied workbook; SUM and IF verified on Google's and Microsoft's function lists (see References) |
| 101–102 | Production language: "package's worksheets folder", "LibreOffice headless recalculation, 29 Nov 2026", a repository file path, "unverified points" | ap-A: plain reader notes. The limitation stays honest: recalculated in LibreOffice only, not run in Excel or Google Sheets; the normal-case and all-zero results are stated as the test record shows them |
| 103 | Cross-reference: "first full triage (Chapter 1)"; triage is run in Chapter 4 | ap-B: "(Chapters 1 and 4)" |
| 106 | Production language and file path: "research/COMPETITOR_SCAN.md as search-snippet observations", a dangling access date | references: path removed; lists the three pages read on 2 December 2026 |
| 107 | Near-empty page (five glossary lines at the end of the glossary) | references-glossary: added five useful entries for terms the book uses (Decision log, Exit check, Pre-mortem, Redaction, Slack); the page is now full |
| 16–17, 99–100 | Minor layout: one table row (Email) sits on p.16 before the rest of the table on p.17; the visual-guide diagrams use small text | No change. The table is too tall to keep together; the diagrams come from the diagram pipeline and are legible at full size |

All other pages were checked and showed no typo, broken character, cut-off text, overflow or contrast problem. The prompt label "COPY-READY PROMPT — UNTESTED IN THIS ENVIRONMENT" is the intentional standard label and was kept. The contents page was not assessed (fixed in the shared builder today).

All other worked figures were rechecked and are unchanged: Ch 1 triage (40), Ch 2 audit (2,670 minutes, 44.5 h, shares 46.07/13.48/15.73/3.37/19.10/2.25%) and comparison (each audit totals 100%), Ch 5 (14/20 = 70%), Ch 6 (45 − 25 = 20; × 4 = 80), Ch 8 session (60 minutes), Ch 18 money view (4,700; 2,900), Ch 19 (30 h + 6 = 36 h; 6 h a week), Ch 21 (85%), Ch 22 (300), Appendix B (67; 18; 40% and 80%; 84, 140, 65, 19).

## 2. Claim summary (`ebooks/EB008/qa/claim_verification.json`)

There are 31 register rows marked UNVERIFIED (21) or VENDOR-PARTLY (10), and all of them are covered. The file also covers two HYPOTHETICAL register rows (35, 43) and six sentences corrected in this review that were not in the register. Total entries: 39.

| Status | Register rows (UNVERIFIED / VENDOR-PARTLY) | Other entries | Total |
|---|---|---|---|
| VERIFIED | 2 (rows 2, 42) | 1 (ch20 72-hour example) | 3 |
| QUALIFIED | 3 (rows 9, 40, 41) | 5 (ch02, ch11 ×2, ch12, ch18 rewrites) | 8 |
| METHOD | 11 (rows 20, 22, 23, 24, 30, 31, 32, 33, 34, 36, 37) | 0 | 11 |
| HYPOTHETICAL | 15 (rows 11, 12, 14, 15, 16, 17, 19, 21, 25, 26, 27, 29, 38, 39, 44) | 2 (rows 35, 43) | 17 |

Sources read on 2 December 2026:
- https://support.google.com/docs/table/25273 (SUM and IF listed with syntax)
- https://support.microsoft.com/en-us/office/excel-functions-alphabetical-b3944572-255d-4efb-bb96-c6d90033e188 (SUM and IF listed)
- https://ico.org.uk/for-organisations/report-a-breach/personal-data-breach/personal-data-breaches-a-guide/ ("not later than 72 hours after becoming aware of it")
- Local test record: ebooks/business_workbook_fixture_results_2026-11-29.md (EB008 rows, all PASS)

## 3. Arithmetic

`qa/WORKED_ARITHMETIC_CHECK_2026-12-01.md` updated: Ch 13 now 50 + 40 + 30 = 120, 90 planned, 96 − 90 = 6 margin; Ch 1 example 58 − 22 − 19 = 17. Result 44/44 PASS, with a note on the correction.

## 4. Rebuilt page count

`python3 tools/build_business_book.py ebooks/EB008 pdf` (run twice; the second run added the Appendix B1 cross-reference fix): **109 pages**, the same as before. No substantive content was removed; the only additions are a one-sentence verified example in Ch 20, three reference entries and five glossary entries.

## 5. Open items

- EPUB, DOCX, sample and package files were not rebuilt (only the PDF, as the brief directs). The coordinator's tools should regenerate them so the EPUB carries the same text.
- `templates/EB008_time_audit.xlsx` was not changed. Its two sheets hold separate synthetic examples. The book now says so, and the figures match.
- The Ch 2 web developer and the Ch 10/Ch 11 marketing examples use similar figures (21% → 12%) to the synthetic comparison sheet. They are labelled hypothetical and do not conflict, so no change was made.
