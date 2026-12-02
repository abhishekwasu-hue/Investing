# EB009 AI Business Automation Without Coding: AI page and claim review

- Date: 2 December 2026
- Method: the PDF was rebuilt with the fixed shared builder first (`python3 tools/build_business_book.py ebooks/EB009 pdf`), then `pdftoppm -r 75` on `ebooks/EB009/v2/final/EB009_V2_Premium_Ebook.pdf`. Pages were joined two per image side by side and every image was read at full size. **Pages viewed: 113 of 113** (both covers included). Text checks were cross-checked against `manuscript/*.md`. After the fixes, the book was rebuilt and every page that differed from the first render (found by a pixel comparison) was viewed again: 33 pages after the main rebuild, 2 pages after each of the two later rebuilds.
- EPUB table check: `v2/final/EB009_V2_Ebook.epub` holds 21 `<table>` elements, which matches the 21 pipe tables in the manuscript. No raw `|---` text appears in the EPUB. No change was needed. The edits below keep the table count at 21. The EPUB itself was not rebuilt, because the brief asks for a PDF rebuild only.
- Scope of edits: `ebooks/EB009/manuscript/*.md`, `ebooks/EB009/book.json`, `ebooks/EB009/qa/claim_verification.json` and `ebooks/EB009/qa/WORKED_ARITHMETIC_CHECK_2026-12-01.md`. One diagram caption was also changed in two files that belong only to this book: `ebooks/EB009/diagram_specs.json` and `ebooks/EB009/v2/diagrams/eb009-automation-anatomy.svg` (see page 103). No shared tool and no other book was edited. Nothing was committed.

## 1. Page findings and fixes

Page numbers are the printed page numbers (PDF page = printed page + 1), taken from the first render.

| Page | Issue | Fix applied (file: change) |
|---|---|---|
| 2 | Contradiction: the About text said "Part IV (Chapters 11–22)", but the Chapter 10 opener is tagged PART IV | book.json: changed to "Part IV (Chapters 10–22) starts with that rollout and then covers …" |
| 7 | Layout: the 7-column scoring table broke words in the middle ("Frequen cy", "(reverse d)", "complaint s") | ch01: shorter headings (Freq., Time, Data, Error cost, Rule). The intro line now says that the headings are shortened and that error cost is the reversed score. Words no longer break. One table row now sits at the bottom of page 6 and the rest continue on page 7 with the header repeated |
| 10 | Layout: the 8-column data-map table broke most words ("Custome r name", "Dropdo wn text", "Conver sion rule", "Requir ed?") | ch02: the eight columns are now listed in the sentence, with a note to write the source and destination apps once when they are the same for every field. The example table has 6 columns (Source field, Source format, Sheet field, Sheet format, Rule, Required?). No content was lost |
| 11–12 | Layout: header breaks "Destinatio n field", "Conversio n rule" | ch02: headings changed to Form field, Form format, Sheet field, Sheet format, Rule, Required? |
| 21 | Production wording: the heading "Prompt: Check the build against the design card (untested in this environment)" repeats "in this environment" outside the standard label | ch04: the heading is now "Prompt: Check the build against the design card". The standard label stays on the prompt box |
| 26 | "Hypothetical example (continued)", but the garage case it continues is printed at the end of the chapter (p.28), after this table | ch05: changed to "*Hypothetical example* (the garage case that closes this chapter). The garage's 30 test requests …". Kept to two lines, so the Total row stays on the same page (checked) |
| 27 | Unclear sentence: "The table shows more than the total:" | ch05: changed to "The breakdown shows where the misses fall:" |
| 37, 51–52 | Layout: the header "Automatio n" breaks mid-word | ch07 and ch10: the column header changed to "Name" |
| 40 | Wrong formula: "Monthly cost = monthly units ÷ units included in plan × plan price, or the overage rate …" disagrees with the worksheet and the worked table on pp.41–42 (20 + 85.60 = 105.60) | ch08: "Monthly cost = plan price + (monthly units − units included in the plan) × overage rate". Added that the second part applies only above the included units, and that a plan priced differently (fixed tiers, for example) follows the rule on its own price page. The worked figures (20.00 and 105.60) are unchanged and were recomputed |
| 40 | Production wording: "The worksheet in this package (EB009_cost_and_test_log.xlsx)" | ch08: "The cost and test log workbook supplied with this book (EB009_cost_and_test_log.xlsx)" |
| 49 | "This final chapter …" in Chapter 10, but 12 more chapters follow | ch10: "This chapter …" |
| 60 | Wrong cross-reference: "Moving is a project in its own right (Chapter 19)". Chapter 19 covers duplicates, retries and reconciliation, not moving a data store | ch12: "run it through the change routine (Chapter 9), with a data map (Chapter 2) from the old structure to the new" |
| 72 | Internal book code: "(EB008 covers backups for the owner's own files)" | ch15: "(the companion book *AI Productivity for Entrepreneurs*, Chapter 16, covers backups for the owner's own files)". Checked that Chapter 16 of that book has the section "Backups and security" |
| 84 | Unsourced general claim: "Some laws set short time limits for notification" | ch18: kept, and added a verified example: under UK rules, a notifiable breach must be reported to the regulator without undue delay and not later than 72 hours after becoming aware of it (UK ICO, cited in References). The advice to take professional advice stays |
| 103 | Contradiction: the diagram caption says "Four parts …", but Chapter 1 says "The three parts of every automation" (trigger, steps, output). The caption also mentions an approval that the diagram does not show | diagram_specs.json and the SVG (both used only by this book): the caption now reads "Trigger, steps (check and action) and a logged output; add approval where money or customers are involved (Chapters 1 and 5)" |
| 105 | Production wording and a file path: "file templates/EB009_cost_and_test_log.xlsx". The function note was garbled and incomplete: it listed IF, MAX and SUM with "not confirmed there in this review", while the formulas also use MIN, COUNT, COUNTIF, OR and INT | ap-A: the Tool line names the workbook supplied with this book. The function line lists all eight functions and states that each appears on Google's and Microsoft's function lists (checked today; see References) |
| 105 | Production wording: "the worksheet in the package's worksheets folder" | ap-A: names the supplied workbook and its two sheets |
| 106 | Production wording: "LibreOffice headless recalculation, 29 Nov 2026", "no automation exists in this environment", and a repository file path | ap-A step 7: plain reader text. The limitation stays honest: recalculated in LibreOffice only, and the matrix was not run because it is a template for the reader's own automation. Added the blank-row, all-zero-row and offsetting-error results, which the local test record supports |
| 107 | Production wording: "Limitations and unverified points … not confirmed on the function list in this review" | ap-A step 10: "Limitations." The formulas were recalculated in LibreOffice only and not run in Excel or Google Sheets, so the reader should check the results against step 6. Platform prices are not stated |
| 111 | Production wording and a file path: "Accessed 28 November 2026 … research/COMPETITOR_SCAN.md" | references: replaced with a plain statement (no platform named or priced; check vendor pages; take advice on data-protection rules) and the four sources checked on 2 December 2026 |
| 6, 41, 46, 102 | Minor layout: page 6 ends with the intro line and one row of the scoring table; one row of the running-cost table sits at the bottom of p.41; the heading and intro "A change log, filled in" sit at the bottom of p.46 with the table on p.47; the book's Closing note comes before the Chapter 22 Key takeaways box, which the build tool inserts | No change. The tables are too tall to keep together, and the box order is set by the shared build tool |
| 22, 46–47 | Checked for consistency: the time-zone fault appears in the Chapter 4 build log, in Chapter 6 matrix case 3 (before go-live), and as the version 1.1 fix in the Chapter 9 change log (after go-live) | No change. These are separate events in a hypothetical example and do not contradict each other; the test-record figures (8 passed, 1 N/A) agree on pp.17, 32 and 47 |

All other pages were checked and showed no typo, broken character, cut-off text, overflow or contrast problem. Cross-references were checked on every page; apart from the ones listed above, each pointed to the right chapter. The figures in Chapters 1, 3, 7, 8 and 10 and in Appendix B agree with each other (440 runs a month, 5.0% and 11.7% exception rates, 19.2 hours). The prompt label "COPY-READY PROMPT — UNTESTED IN THIS ENVIRONMENT" and the manuscript label "**Prompt (untested in this environment):**" are the intentional standard labels and were kept. As instructed, the contents page was not reviewed as an issue.

## 2. Claim summary

`ebooks/EB009/qa/claim_verification.json` holds 13 entries. They cover all 11 UNVERIFIED and VENDOR-PARTLY rows of the register (rows 2, 6, 8, 10, 13, 14, 15, 16, 17, 18, 19). Two more entries cover the rewritten tested-output text (row 5) and the new 72-hour example. Every match string was checked: it is 25–80 characters long and occurs exactly once in the current manuscript.

| Status | Count | Rows |
|---|---|---|
| VERIFIED | 5 | 2, 6, 16, 17, plus the new 72-hour sentence |
| QUALIFIED | 1 | 5 (honest test scope) |
| METHOD | 1 | 15 |
| HYPOTHETICAL | 6 | 8, 10, 13, 14, 18, 19 (each sits in a labelled example; the arithmetic was recomputed) |

Sources (all accessed 2 December 2026):
- https://support.google.com/docs/table/25273: IF, MAX, MIN, SUM, COUNT, COUNTIF, OR and INT are each listed.
- https://support.microsoft.com/en-us/office/excel-functions-alphabetical-b3944572-255d-4efb-bb96-c6d90033e188: the same eight functions are each listed.
- https://commission.europa.eu/law/law-topic/data-protection/data-protection-explained_en: the GDPR principles (purpose limitation, data minimisation, storage limitation) and the right to erasure.
- https://ico.org.uk/for-organisations/report-a-breach/personal-data-breach/personal-data-breaches-a-guide/: "without undue delay, but not later than 72 hours after becoming aware of it".

No vendor price, platform name, statistic or model name was added.

## 3. Arithmetic

No stated figure changed. The corrected Chapter 8 formula was recomputed against the worked table: 20 + max(0, 1,760 − 2,000) × 0.01 = 20.00, and 20 + (10,560 − 2,000) × 0.01 = 105.60. Two rows were added to `qa/WORKED_ARITHMETIC_CHECK_2026-12-01.md`, so the result is now 55/55 PASS.

## 4. Rebuilt page count

The final rebuild renders **114 pages** (113 before the changes). The extra page comes from the longer References list. No substantive content was removed; the page ledger was not run, because the coordinator runs it.

## 5. Open items

- Layout splits on pp.6, 41 and 46, and the order of the Closing note and the Key takeaways box on p.102, are set by table height and by the shared build tool. They were left unchanged.
- The diagram caption fix touched `diagram_specs.json` and the pre-rendered SVG. Both files belong only to EB009 but are not in the three files the brief names. The coordinator should confirm or revert this change.
- The EPUB, DOCX, sample, manifest and package were not rebuilt (PDF only, as the brief instructs). They still hold the old text until the coordinator runs the packaging tools.
