# AI page and claim review: EB002 (The One-Person AI Company)

Date: 2 December 2026
Method: every page of ebooks/EB002/v2/final/EB002_V2_Premium_Ebook.pdf rendered with pdftoppm at 75 dpi, combined two pages side by side (no further scaling), and each combined image read.
- Original PDF: pages viewed 106 of 106.
- After fixes: the first rebuild (108 pages) was viewed in full, 108 of 108. After four more small fixes, the eight pages they affected in the final 109-page build were viewed again (pages 13–14, 58–59, 63–64 and 86–87), and the text of pages 100–108 was checked.
- Claims: the 48 UNVERIFIED and VENDOR-PARTLY rows of qa/FACT_CHECK_REGISTER_2026-11-29.md, plus 19 further unsupported generalisations found while reading the pages.

## 1. Page findings and fixes

Page numbers are the printed numbers in the original 106-page PDF.

| Page | Issue | Fix applied (file: change) |
|---|---|---|
| 1 | Contents list shows only the front matter and appendices; no chapters are listed (chapter headings sit inside nested divs created by the shared build tool) | Not fixed: shared tool (tools/build_business_book.py). See open items |
| 3 | "Publishing imprint: pending owner decision." is internal production language printed in the book | Not fixed: the text comes from the shared tool's front_md(). See open items |
| 2 | "Record your own results on the test-tracking sheet supplied with the book": EB002's worksheet file has no such sheet (sheets: Capacity, Cash flow, Error log) | Not fixed: shared tool's front matter. See open items |
| 4 | Unsupported figure "an hour ... may take fifteen minutes" | ch01: reworded to "much less of your time, plus checking; your own time log shows how much less" |
| 5–6 | Self-assessment table: "#" column took a third of the width; statements squeezed into narrow column | ch01: pipe-table column widths set (narrow #, wide Statement) |
| 11 | "usually 30–40%" unsupported range | ch02: reader measures own share (register row 10) |
| 12 | "Scope creep is the most common reason ..." unsupported ranking | ch02: reworded as a mechanism (unpriced hours lower the effective rate) |
| 13 | "The EB002 worksheet" (internal product code) | ch02: "The worksheet supplied with this book" |
| 15 | "often describe their tools as 'my team'" unsupported observation | ch03: "It is tempting to describe ..." |
| 17 | Wrong cross-reference: "see Chapter 4 for prompt structure"; Chapter 4 of this book has no prompt-structure section (EB001 Chapter 4 is Practical Prompt Engineering) | ch03: "see EB001 Chapter 4" |
| 17–18 | Five job cards rendered as run-on paragraphs with " - Purpose: ... - Inputs ..." (list not recognised) | ch03: blank line inserted so each card renders as a bullet list |
| 21 | "fails more often from disorganisation than from lack of skill" unsupported comparison | ch04: "can struggle from disorganisation even when the owner's skill is sound" |
| 23 | Sample week contradicted its own text: 22 sellable hours, 15 planned, "remainder kept as reserve", but the table showed only 3 reserve hours | ch04: Reserve (2 h) added on Thursday and Friday afternoons; text now states 15 delivery + 7 reserve = 22. Arithmetic record updated |
| 28 | "Most service owners can work with three levels" unsupported | ch05: "This book uses three levels of offer ..." |
| 30 | Offer named "— Standard", but the three levels are Entry, Core and Extended | ch05: "— Core" |
| 34 | "Most errors repeat in a small number of root causes" unsupported | ch06: "Look for root causes that repeat ..." |
| 35–36 | Error-log table: "#" column too wide, text columns cramped | ch06: column widths set |
| 44 | "than most owners expect" unsupported | ch08: "than the owner expects; your time log will show the real share" |
| 46 | "Most misunderstandings start in the first two weeks" unsupported | ch08: "can shape the whole engagement" |
| 51 | "warning signs appear in the quality of your work before they appear anywhere else" unsupported absolute claim | ch09: "can show ... before you notice them yourself" |
| 54 | "Most solo operators find at least one task ..." unsupported | ch09: "Look for at least one task ..." |
| 57 | "At minimum, most owners keep" unsupported; heading "Records you must keep" overstated legal duty | ch10: "A starting list to discuss with your adviser"; heading "Records to keep" |
| 63 | Orphan line "time." at top of page | ch11: decision rule 3 shortened by two words; it now fits (Chapter 11 starts on a fresh page) |
| 65 | "which is a common and useful result" unsupported | ch11: "which can be a useful result" |
| 74, 76, 78 | Three unsupported generalisations: "Many solo operators spend ...", "cheapest source of new work for most service businesses", "Keeping a client is usually cheaper" | ch13: reworded as reasoning from the book's own steps |
| 78 | Duplicate fictional name: "Ana" (translator) clashes with "Ana Ruiz" (copywriter, Ch 4) | ch13: "Hana" |
| 81 | "Many disputes in small service work start with ..." unsupported | ch14: "A dispute is hard to settle when the point in question was never written down" |
| 84 | "Late or missing payment is a frequent financial problem for solo operators" unsupported | ch14: "hits a solo operator's cash directly" |
| 84–85 | Risk register header words broken mid-word ("Likelihood (low/medi um/high)") | ch14: headers "Likelihood" / "Impact", column widths set, L/M/H scale moved into the note below the table |
| 86 | Duplicate fictional name: "Kofi" (web developer) clashes with "Kofi Mensah" (illustrator, Ch 9) | ch14: "Tariq" (both mentions) |
| 89 | "Most solo operators should build in that order" unsupported | ch15: "This book recommends building in that order" |
| 91 | "all vary by country" checked; EU example added from the official source | ch15: sentence now names the EU VAT place-of-supply rule (verified) |
| 94–95 | Phase task lists rendered as run-on paragraphs (" - Complete ... - Choose ...") | ch16: blank line inserted so all five task lists render as bullet lists |
| 100 | File path "templates/EB002_worksheets.xlsx" (wrong for the package, which ships worksheets/) and "IF is confirmed on Google's function list" (production wording) | ap-A: "the worksheet file supplied with this book (EB002_worksheets.xlsx in the worksheets folder)"; IF statement rewritten and checked against Google and Microsoft |
| 101 | "Actual local test: LibreOffice headless ..." and file path "Results: ebooks/business_workbook_fixture_results_2026-11-29.md" | ap-A: plain statement that the sheet was recalculated in LibreOffice Calc only, with the reader asked to repeat the four checks; path removed |
| 102 | "Limitations and unverified points" production wording | ap-A: "Limitations"; same honest limit kept |
| 102 | Case B1 titled "A consultant ..." but text describes a bookkeeper | ap-B: title "A bookkeeper moves ..." |
| 103–104 | References: "in this production run", "project's research folder (ebooks/EB002/research/SOURCE_REGISTER.md)", "must be re-checked before publication" | references-glossary: rewritten for readers; lists the six official pages read on 2 Dec 2026 and states that no vendor prices are quoted |

Checked and found correct (no change): all worked arithmetic (Ch 2 sensitivity table, Ch 6 error-log counts 4/3/2/1 and 4 caught by client, Ch 7 cash flow 7,100 and 6,600, Ch 7 cost-based price and allocation, Ch 9 load, Ch 11 contractor and weighted scores, Ch 12 effective rates, Ch 13 pipeline 24/15/12/3 with 9 lost); cross-references to EB001 Ch 6, 7, 9, 13, EB003 workflow 42 (Payment reminder schedule) and EB005/EB006 topics; the standard label "Prompt (untested in this environment)"; contrast and colour boxes; no cut-off text or code. The tables are standard pipe tables in the EPUB source. Only the column-width markers changed, so the EPUB table logic is unchanged.

## 2. Claim summary

File: ebooks/EB002/qa/claim_verification.json (69 entries; every match string is checked to be present in the current manuscript).

| Status | Count |
|---|---|
| VERIFIED | 4 |
| QUALIFIED | 17 |
| METHOD | 32 |
| HYPOTHETICAL | 16 |

All 48 register rows marked UNVERIFIED or VENDOR-PARTLY are covered: 4 VERIFIED, 1 QUALIFIED, 30 METHOD and 13 HYPOTHETICAL. The other 21 entries are:
- 16 QUALIFIED and 2 METHOD: generalisations found and rewritten during the page review;
- 3 HYPOTHETICAL: register rows already marked HYPOTHETICAL (rows 18, 29 and 34), included because row 18 was rewritten.

Sources used (all accessed 2 Dec 2026):
- Google Sheets function list: https://support.google.com/docs/table/25273 (IF syntax)
- Microsoft Support, IF function: https://support.microsoft.com/en-us/office/if-function-69aed7c9-4e8a-4755-a9bc-aa8bbff73be2
- SBA, Choose a business structure: https://www.sba.gov/business-guide/launch-your-business/choose-business-structure
- GOV.UK, Set up as a sole trader: https://www.gov.uk/set-up-sole-trader
- GOV.UK, Employing staff for the first time: https://www.gov.uk/employing-staff
- SBA, Hire and manage employees: https://www.sba.gov/business-guide/manage-your-business/hire-manage-employees
- European Commission, VAT One Stop Shop: https://vat-one-stop-shop.ec.europa.eu/one-stop-shop_en

No prices, statistics, model names or test results were added.

## 3. Arithmetic

One figure set changed: the Chapter 4 sample week. 15 delivery hours plus 7 reserve hours equals 22, and 22 × 0.7 = 15.4. Four rows were added to ebooks/EB002/qa/WORKED_ARITHMETIC_CHECK_2026-12-01.md; the result is now 30/30 PASS.

## 4. Rebuilt page count

`python3 tools/build_business_book.py ebooks/EB002 pdf` → **109 pages** rendered. Before the fixes it had 106. No substantive content was removed. The extra pages come from lists that now render properly, the wider tables, the added references and the fresh page for Chapter 11. Only the PDF was rebuilt. The EPUB, DOCX, sample and package files still need the coordinator's regeneration.

## 5. Open items

1. **Contents page omits all 16 chapters** (shared tool: pandoc `--toc-depth=1` does not pick up chapter headings nested inside the part/chapter-open divs that `enrich()` creates). Needs a change to tools/build_business_book.py; outside this reviewer's scope.
2. **"Publishing imprint: pending owner decision."** is printed on the copyright page from the shared tool's `front_md()`. Owner decision plus a tool change needed.
3. **"test-tracking sheet supplied with the book"** (front matter, shared tool) does not exist in EB002_worksheets.xlsx. Either add the sheet or change the tool text.
4. **Worksheet note** in ebooks/EB002/templates/EB002_worksheets.xlsx, Capacity!C3, still says "about 30-40% off". The manuscript no longer states that range. The template is outside the files this brief allows me to edit.
5. Product codes (EB001, EB003, EB005, EB006) are used as reader-facing cross-references. This follows the series convention and the references were checked as correct. Whether to add titles is a series-level decision.
6. Minor layout left as is: a one-row table start before a page break (Ch 8 onboarding table, Ch 10 records table, Ch 16 tracker) and some white space where a box moved whole to the next page. These come from the shared CSS page-break rules.
