# EB006 AI page and claim review — *AI for Accounting & Business Finance*

**Date:** 2 Dec 2026
**Method:** the PDF was rebuilt first with the builder fixed today, so the review covers current output. Every page was rendered with pdftoppm at 75 dpi, pages were combined two at a time side by side, and every combined image was read. **Pages viewed: 109 of 109.** After the fixes, the PDF was rebuilt (110 pages) and every changed page was viewed again. The EPUB was checked for table markup: 25 `<table>` elements for the 25 manuscript tables, and no raw pipe tables.
**Kept unchanged:** all corrections from the AI finance specialist review (`reviews/2026-12-02_AI_SPECIALIST_REVIEW_EB006_FINANCE.md`, FIN-01 to FIN-29). The contents page was not reviewed as an issue because the builder fix covers it.

## 1. Page findings

Page numbers are the printed footer numbers before the fixes (PDF page = footer + 1).

| Page | Issue | Fix applied (file: change) |
|---|---|---|
| 24, 30, 47 | "The worksheet in this package" is package wording and does not match the other references, which say "supplied with this book" | ch04, ch05, ch08: now "The workbook supplied with this book (EB006_reconciliation_and_aging.xlsx)" |
| 31 | The rounded shares (13.8 + 15.4 + 36.9 + 33.8) add to 99.9%, but the Total row shows 100% | ch05: the note under the table now says the shares are rounded to one decimal and add to 99.9% |
| 38 | The heading "A duplicate payment check" nearly repeats "Duplicate payment check" on p37 | ch06: renamed to "The duplicate check, worked through" |
| 40 | The learning objective "Run the month-end close in three working days" contradicts the five-day calendar on p43 and the chapter opening (FIN-21) | chapter_extras.json ch07: "Run the month-end close on a fixed calendar in the first working days of the month." |
| 46 | The learning objective "Build a four-page reporting pack" contradicts the five-page pack (FIN-24) | chapter_extras.json ch08: "Build a reporting pack of five pages or fewer with defined figures." |
| 51 | The assignment "Build a four-page synthetic pack" has the same contradiction | chapter_extras.json ch08: "Build a synthetic reporting pack of five pages or fewer…" |
| 63 | The table cell "Software subscriptions" breaks as "subscription / s" in a narrow column | ch11: the row label is now "Software" |
| 67–68 | The formula lines run together in one bold paragraph (gross profit/margin; contribution margin, ratio, break-even) | ch12: the formulas are now separate paragraphs |
| 68 | Pointer to another book in the set: the buyer may not own it | ch12: "*AI Marketing Playbook* in this set, sold separately"; content checked (that book's Ch 12 covers how discounts affect margin) |
| 90, 91 | Same issue for *AI Automation for Retail Businesses* | ch17 (intro and count-variance sentence): "sold separately" added; that book's count-variance sheet and reorder points were confirmed in its tutorial |
| 99 | Diagram subtitle "Three working days" conflicts with the five-day calendar | diagram_specs.json and v2/diagrams/eb006-month-end-close.svg: "Fixed close calendar; owner signs (Chapter 7)" |
| 100 | File path "templates/EB006_…xlsx" in the tutorial header | ap-A: "with the workbook EB006_reconciliation_and_aging.xlsx supplied with this book (sheets …)" |
| 102 | Internal wording: "Actual local test: LibreOffice headless recalculation" and the file path "ebooks/business_workbook_fixture_results_2026-11-29.md" | ap-A step 7: "The workbook was recalculated in LibreOffice on 29 Nov 2026…"; path removed; LibreOffice-only limitation kept |
| 103 | Case B1 heading "closes its month in three days" contradicts its own five-day calendar and the fifth-working-day result | ap-B: "…in five working days" |
| 106 | References give the internal path "research/COMPETITOR_SCAN.md" and say there are no citations, although sources are now relied on | references-glossary: path removed; the six official sources used, with the access date, are listed; tax pages are marked as examples only |
| 4 (Ch 1), 86 (Ch 16) | Unsourced claims (see section 2) | ch01, ch12, ch16 rewording |

Checked and left as is: the "Reviewer action" column (p13) and "the reviewer" in the bookkeeping text mean the person checking entries, not production wording. Tutorial step 10 ("checked in an AI specialist review … not reviewed by a licensed accountant") is the FIN-02 text and is an honest limitation. The standard prompt label is kept. Large white space below some boxes and the diagrams (p11, p47, p99–100) comes from keep-together blocks and is not avoidable without changing the shared builder. No cut-off text, overflowing code, broken characters or wrong chapter cross-references were found; every "(Chapter N)" pointer was checked against its topic.

## 2. Claim verification (`ebooks/EB006/qa/claim_verification.json`)

The file covers all 49 UNVERIFIED and VENDOR-PARTLY register rows, plus one extra sentence that was rewritten (50 entries).

| Status | Count |
|---|---|
| VERIFIED | 5 |
| QUALIFIED | 4 |
| METHOD | 35 |
| HYPOTHETICAL | 6 |

Sources (all accessed 2 Dec 2026):
- Google Sheets function list (IF, COUNT, ROUND, MAX, SUMIF): https://support.google.com/docs/table/25273
- Microsoft SUMIF (applies to Excel for Microsoft 365, 2024, 2021, 2019, 2016): https://support.microsoft.com/en-us/office/sumif-function-169b8c99-c05c-4483-a712-1697a653039b
- OpenAI Help Center, "Does ChatGPT tell the truth?" (supports "confident errors"): https://help.openai.com/en/articles/8313428-does-chatgpt-tell-the-truth
- GOV.UK VAT Notice 700, para 16.3.1 (an example of local invoice-content rules): https://www.gov.uk/guidance/vat-guide-notice-700
- GOV.UK PAYE keeping records (3 years) and IRS Employment Tax Recordkeeping (at least 4 years), the examples behind the payroll-retention sentence: https://www.gov.uk/paye-for-employers/keeping-records ; https://www.irs.gov/businesses/small-businesses-self-employed/employment-tax-recordkeeping

The four qualified rewrites:
- Ch 1: "They cannot decide" became "They should not be left to decide".
- Ch 12: "rules that differ by country" became "can differ".
- Ch 16: "change often" became "can change".
- Ch 16: "Most small businesses use a payroll provider" became "Many".

The Ch 16 retention sentence now names the UK and US tax authorities as examples, without giving any periods.

## 3. Arithmetic
No existing figure was changed. One check was added to `qa/WORKED_ARITHMETIC_CHECK_2026-12-01.md`: the displayed shares add to 99.9%. The record now shows 22/22 PASS.

## 4. Rebuilt page count
`python3 tools/build_business_book.py ebooks/EB006 pdf` gives **110 pages**. Before the fixes it was 109 with the current builder. The extra page comes from the separated formula lines in Ch 12 and the source list in References. No substantive content was removed.

## 5. Open items
- **Two PDF builds.** The PDF was built twice: once before the review, because the final PDF predated today's builder fix, and once after the fixes. The coordinator still needs to run the page ledger, audit, extras and manifest/zip tools. The EPUB, DOCX and zip were not rebuilt.
- **Diagram SVG edited directly.** `v2/diagrams/eb006-month-end-close.svg` was edited by hand, and `diagram_specs.json` was updated to match. No diagram generator is referenced by `tools/*.py`, so if a diagram tool is re-run elsewhere, check that the subtitle still reads "Fixed close calendar".
- **Fact-check register not regenerated.** `qa/FACT_CHECK_REGISTER_2026-11-29.md` is auto-generated and was not edited. Its excerpts for rows 13 and 58 now differ from the reworded sentences; the verification file uses the new text.
- **Deterrence sentence.** In Ch 13, "people are less likely to attempt fraud where they know payments are checked" is not in the register. It is left as general reasoning, without a source.
