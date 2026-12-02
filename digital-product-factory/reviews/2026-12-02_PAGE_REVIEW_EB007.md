# AI page and claim review: AI Automation for Retail Businesses

- Date: 2 December 2026
- Method: the PDF (ebooks/EB007/v2/final/EB007_V2_Premium_Ebook.pdf) was first rebuilt with the fixed shared builder. Every page was then rendered with pdftoppm at 75 dpi, pages were joined in side-by-side pairs with PIL, and every pair was read. Pages viewed: 109 of 109 in the original build, and all 109 again in the rebuilt file after the fixes (pages that changed were checked again after each further rebuild). Every manuscript line with a finding was also read in the source. The full manuscript was searched for production language and for codes that stand for other books.
- EPUB text logic: the tables that were restructured were run through pandoc to HTML. Each one parses as a real table, and none falls back to raw pipe text.

## Page findings

Page numbers are the printed footer numbers in the original build.

| Page | Issue | Fix applied (file: change) |
|---|---|---|
| 2 | About text named other books by code ("EB003", "EB001 Chapter 10") | book.json: replaced with *100 Practical AI Workflows for Business* and *AI for Small Business Owners*, Chapter 10 |
| 5 | Routine-map table had 7 columns, so words broke mid-word ("Frequen cy", "spreadshe et") | ch01: shorter headers (How often, Tools, Time, Risk), plus a one-line key for the headers |
| 5–8 | Contradiction: the error-cost score said "low scores are better to automate", but "Scoring candidates" said "score 3 for low cost". The example said price changes "scored high on error cost" | ch01: one direction throughout (3 = a mistake is cheap and caught quickly; 1 = costly); the example and the quick-ranking text were aligned |
| 6–7 | Header "Candidate for automatio n?" broke | ch01: header changed to "Verdict", and the caption explains it |
| 8 | Net-time formula counted the checking time twice ("time after, including the new checking time" and then "+ checking time") | ch01: the checking time is now recorded separately |
| 8 | "the measure is kept in Chapter 10" was unclear | ch01: the figure is now said to be kept in the automation register (Chapter 10) |
| 10/12 | Two name rules in one chapter conflicted ("type, attribute, size" against "Brand, product, key attribute") | ch02: one rule (type, key attributes, size); examples and the duplicate-name example updated to match |
| 14 | Arithmetic: 41 products differed, but 36 were corrected plus "four others" (40). Selling prices were checked against supplier invoices, which hold costs, not prices | ch02: "five others" (36 + 5 = 41); the check is now against the dated price change record, with the sample matched to the price list |
| 17 | "the policy note in the QA folder" is internal and not shipped to the reader | ch03: now refers to Appendix A only |
| 18 | Heading "Prompt: Explain a reorder flag (untested in this environment)" used the environment phrase outside the standard label | ch03: heading shortened; the standard bold label is kept |
| 23–24 | "EB006, Chapter 6" by code; the two descriptions of the three-way check did not match | ch04: full title *AI for Accounting & Business Finance*, Chapter 6; the invoice is named as the third part of the check |
| 24 | Receiving-log table had 9 columns with broken words ("Suppli er", "Actio n") | ch04: changed to a Field / Example entry table with the same content |
| 28 | "Fixture-tested examples" is production language | ch05: "Examples checked in the worksheet" |
| 28–29 | Header "Investig ate? (thresho ld 50)" broke | ch05: short headers (Value, Above 50?); the threshold is explained in the lead-in |
| 35 | Price change record table had 8 columns with broken words; "applied on both channels" while the record lists three channels | ch06: table transposed (Field / Change 1 / Change 2); "every channel listed in the record" |
| 44 | Contradiction: grade B goes "back to stock", but the text said stock is updated "for grade A only" | ch08: a tool may update stock automatically for grade A only; grade B returns after a person sets its price; C and D stay out of the sellable count |
| 44 | Legal point on return rights gave no example and no direction to an adviser | ch08: added the EU/UK 14-day online example (verified) and "an official source or a qualified adviser" |
| 48 | Consent rules gave no direction to an adviser | ch09: "with a qualified adviser where you are unsure" |
| 51 | "This final chapter" on Chapter 10 of 20 | ch10: "This chapter" |
| 51 | Header-only register table with broken words ("Automat ion"); "EB001, Chapter 12, and EB003, Chapter 9" by code | ch10: field list written as a sentence; full titles used (targets checked: Business Automation, and Automation and Integration Workflows) |
| 53 | Filled register table had 7 columns with broken words ("availabilit y", "confirmati on") | ch10: transposed to Field / three automations |
| 70 | "EB006 Chapter 12" by code | ch14: *AI for Accounting & Business Finance*, Chapter 12 (target checked: Margin and Break-Even) |
| 87 | Opening and closing checklists ran together inline ("Opening 1. … 2. …") because a blank line was missing | ch18: blank lines added, so both now render as numbered lists |
| 93 | The calendar shows each group counted once or twice a year, against the monthly/quarterly/twice-yearly cycle counts in Chapters 5 and 14 | ch19: the note says the calendar counts are full group counts and the cycle counts continue every month |
| 100–103 | Appendix A production language: "verified verbatim in this review", "NOT confirmed … in this review", "LibreOffice headless … 29 Nov 2026", the file paths ebooks/business_workbook_fixture_results… and ebooks/EB007/qa/REORDER_POLICY_RESEARCH…, "Before this correction", "templates/" path | ap-A: rewritten in reader-facing form: the package location of the worksheet, the verified function list, the honest test limit (LibreOffice recalculation; not run in Excel or Google Sheets; repeat the normal case), "A common error is …", and the policy explained in one sentence |
| 100 | Function list left out COUNT, MIN, OR and SUM, which the worksheet uses; formula R shown without its input-check wrapper | ap-A: all functions listed; formula R matches the worksheet, and the input check is explained |
| 102 | The expected-output list ran together inline | ap-A: blank line added, so it renders as a list |
| 106 | References: "Accessed 28 November 2026 … research/COMPETITOR_SCAN.md … search-snippet observations" (file path, internal) | references-glossary: replaced with the four sources checked today. The duplicated disclaimer sentence was removed (it is already on the copyright page), which also pulled the last glossary entry off an otherwise empty page |

Kept on purpose:
- "Approval gate" (Chapters 1, 4 and 10, chapter boxes, cover bullet, diagram). Here it is the shop's own control step for orders, prices and refunds, defined in Chapter 4, and not production language. It also matches the diagram title in the visual guides.
- The worksheet file name "EB007_replenishment_worksheet.xlsx". This is the actual name of the file shipped in this book's package, not a reference to another book.
- The standard label "Prompt (untested in this environment)" and the builder's prompt box title.

## Claim summary

All 19 UNVERIFIED and VENDOR-PARTLY rows of qa/FACT_CHECK_REGISTER_2026-11-29.md are covered in ebooks/EB007/qa/claim_verification.json.

| Status | Count |
|---|---|
| VERIFIED | 4 |
| QUALIFIED | 1 |
| METHOD | 7 |
| HYPOTHETICAL | 7 |

Sources (accessed 2 December 2026):
- https://support.google.com/docs/table/25273: AVERAGE, IF, AND, OR, ABS, ROUNDUP, COUNT, MIN and SUM were confirmed in the raw page HTML.
- https://support.microsoft.com/en-us/office/excel-functions-alphabetical-b3944572-255d-4efb-bb96-c6d90033e188: the same nine functions were confirmed in the page text.
- https://europa.eu/youreurope/citizens/consumers/shopping/returns/index_en.htm: 14 days to cancel purchases made online, by phone or at the doorstep.
- https://www.gov.uk/accepting-returns-and-giving-refunds: 14 days for distance sales; no refund required for a change of mind on goods bought in person.

No prices, statistics or model names were added.

## Arithmetic

One figure changed (Chapter 2: four → five queries). It was recomputed, and 7 rows were added to qa/WORKED_ARITHMETIC_CHECK_2026-12-01.md (7/7 PASS). Every other worked figure seen on the pages was rechecked during the review (Chapters 3, 4, 5, 6, 11, 12, 14, 15, 16, 19, 20 and Appendix A), and all agree.

## Rebuilt page count

109 pages (`python3 tools/build_business_book.py ebooks/EB007 pdf`). The count was 109 before the fixes. No substantive content was removed: the tables were restructured, not cut, and the only deletion was a sentence in References that repeated the disclaimer.

## Left open

1. templates/EB007_replenishment_worksheet.xlsx, column S header, reads "Order quantity to reach point". The formula actually orders up to the target (column T). The brief does not permit edits to the templates, so this is not fixed. Suggested header: "Order quantity to reach target (whole units, rounded up)".
2. qa/WORKED_ARITHMETIC_CHECK_2026-12-01.md has an older row, "Ch 15 sell-through 60/80 = 75". It no longer matches the book, which uses 60/(20+80) = 60%; that later row in the same file is correct. The row was left as it is, because it is part of the earlier record.
3. Page 91 ends with the lead-in "Worked example (hypothetical, one month, all at cost):", and its table starts on page 92. This is a builder pagination matter (keep-with-next); the text is correct.
4. On page 80, the empty "Comparing channels" layout table wraps "Own website" and "Marketplace A" because the data columns are empty. It is readable, so it was left as it is.
5. The packaged EPUB, DOCX and ZIP were not rebuilt, because the brief allows a PDF rebuild only. The coordinator's package step will carry these text changes into them.
