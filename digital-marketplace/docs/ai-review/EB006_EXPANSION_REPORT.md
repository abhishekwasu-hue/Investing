# EB006 expansion report (2026-12-03)

Book: "AI for Accounting & Business Finance" (author Sharayu Gaigole). Goal: from 49 PDF pages to at least 100 substantive rendered A5 pages with genuinely new content. This is an AI-written expansion. It is NOT an accountant, CA or lawyer review and must not be described as one. No git write command was run. Only `digital-product-factory/ebooks/EB006/**` and this report were touched; shared `tools/` and `theme.css` are unchanged (`git diff tools/` empty).

## 1. Audit (before)

| Item | Before |
|---|---|
| PDF pages (V2 Premium_Ebook.pdf, from git HEAD) | 49 |
| Cover pages | 2 (pp. 1, 49) |
| TOC and front matter | pp. 2-4 |
| Chapters 1-10 | pp. 5-41 |
| Appendices (visual guides, A, B) | pp. 42-45 |
| References and Glossary | pp. 46-48 |
| **Substantive pages (pp. 5-45, appendices included)** | **41** (chapters only: 37) |
| Deficit to 100 | 59 pages (63 on the chapters-only count) |
| Words (manuscript, tables counted as words not pipes) | about 6,440 |

## 2. Plan (as executed)

Principle: add only what a small-business owner or bookkeeper needs and what fits the book's promise; keep the voice and the box patterns; one fictional running business ("Meadowbrook Candles") so numbers tie across chapters; every number computed.

| New or expanded | What it adds |
|---|---|
| Ch 1 (expanded) | Sample chart of accounts with "goes in / does not go in", weekly rhythm table, neutral questions for choosing where to keep books (no products named) |
| Ch 2 (expanded) | Reading a 50-line tool test by confidence label (17.5% wrong on "High"), four-question "should AI do this task" frame, tool scorecard |
| Ch 3 NEW: How the Books Fit Together | Double entry in plain terms, trial balance and what it does not prove, finding a transposition, cash vs accrual (no jurisdiction claim), prepayments and accruals with computed schedules, adjustment list |
| Ch 4 (was 3, expanded) | Capture log worked on six documents (duplicate and net+tax checks), status definitions, evidence by payment type |
| Ch 5 (was 4, expanded) | Which-side table, full worked reconciliation with ledger-side entries, a reconciliation that does not close (direction-of-difference reasoning), transposition table, stale items, sign-off block |
| Ch 6 (was 5, expanded) | Aging worked through, customer statements, credit notes and refunds with entries, DSO, decision frame for a stuck invoice |
| Ch 7 (was 6, expanded) | Three-way mismatch, supplier-statement reconciliation, expense policy and approval-limit design, claim form, subscription review, payment-run prioritising |
| Ch 8 NEW: Cash Handling and Petty Cash | Imprest petty cash (computed), till count, card settlement gross-to-payout, cash differences, prompt |
| Ch 9 NEW: Inventory and Cost of Sales | COGS working, FIFO vs weighted average on one data set, stock count with value differences, stock health measures, reorder point, prompt |
| Ch 10 NEW: Payroll-Related Bookkeeping | Concept only: gross, deductions withheld, employer costs as amounts supplied by a provider, journal, liability clearing, reconciliation to the provider summary, payroll controls, data-safety prompt. No rates, no thresholds |
| Ch 11 (was 7, expanded) | Full month-end walkthrough: trial balance, P&L, balance sheet, cash statement, profit-to-cash bridge, sign-off; close task table; when the close goes wrong |
| Ch 12 (was 8, expanded) | Ratios (gross and operating margin, DSO, DPO, stock days), margin vs markup, burn and runway, page-by-page pack, commentary limits, traps |
| Ch 13 NEW: Budgets, Variances and Cash Forecasts | Budget vs actual with a fixed sign convention, flexing for volume, driver-based three-month cash forecast plus a slower-collection case |
| Ch 14 (was 9, expanded) | Monthly pack in detail, writing a good question, meeting preparation, year-end information request |
| Ch 15 (was 10, expanded) | Who-does-what matrix for a small team, fraud patterns and the control for each, incident steps, control scoring, backup and restore |
| Ch 16 NEW: Audit-, Lender- and Year-End-Ready Records | Records index, roll-forwards (computed), fixed-interval sampling (computed), test table, lender and review preparation without overstating status |
| Ch 17 NEW: AI Prompt Recipes and Test Records | Data classes, five-part prompt anatomy, 10 recipes each with "verify" and "limit", test method with a computed result, test record template |
| App C NEW | 20 exercises with a full answer key (all answers computed) |
| App D NEW | 10 plain-table templates (close sheet, reconciliation sheet, query log, expense claim, adjustment log, control register, accountant questions, prompt test record, weekly tracker) |
| Glossary | 12 new terms |
| Not added | New diagrams (the diagram tool is shared; tables used instead). Worksheet exercises in the tested workbook (not changed; exercises are plain tables in the book) |

Renumbering: chapters 3-10 became 4-7, 11, 12, 14, 15. Cross-references, the diagram subtitles (SVGs and diagram_specs.json), book.json ("Chapters 1-3 ... Chapter 11") and chapter_extras.json (all 17 chapters, objectives, takeaways, assignments, parts I-IV) were updated. Old files ch03-ch10 were renamed with `mv` (git will show them as delete plus add; stage with `git add -A ebooks/EB006`).

## 3. New files and word counts (manuscript source; tables counted by cell text, not pipes)

| File | Before | After | Change |
|---|---:|---:|---:|
| ch01 | 491 | 1,009 | +518 |
| ch02 | 607 | 1,027 | +420 |
| ch03 NEW | 0 | 1,441 | +1,441 |
| ch04 (old ch03) | 527 | 1,074 | +547 |
| ch05 (old ch04) | 622 | 1,702 | +1,080 |
| ch06 (old ch05) | 640 | 1,598 | +958 |
| ch07 (old ch06) | 495 | 1,516 | +1,021 |
| ch08 NEW | 0 | 1,304 | +1,304 |
| ch09 NEW | 0 | 1,520 | +1,520 |
| ch10 NEW | 0 | 1,256 | +1,256 |
| ch11 (old ch07) | 514 | 1,826 | +1,312 |
| ch12 (old ch08) | 535 | 1,273 | +738 |
| ch13 NEW | 0 | 1,489 | +1,489 |
| ch14 (old ch09) | 467 | 1,167 | +700 |
| ch15 (old ch10) | 593 | 1,423 | +830 |
| ch16 NEW | 0 | 1,487 | +1,487 |
| ch17 NEW | 0 | 2,110 | +2,110 |
| ap-C NEW | 0 | 1,812 | +1,812 |
| ap-D NEW | 0 | 406 | +406 |
| glossary | 220 | 536 | +316 |
| ap-00, ap-A, ap-B | 729 | 729 | 0 |
| **Total** | **6,440** | **27,705** | **+21,265** |

Prompts: 9 to 25 in the book (Prompt Library regenerated, 25 prompts, all labelled untested). Static prompt check 25/25 pass (rule-based wording check only; no live model).

## 4. Page-count method and result

Method: `pdfinfo` page count, then each page's text (`pdftotext -layout`) classified by heading. Excluded: both covers, TOC and front matter ("About this edition", colour key, copyright), the References heading and the Glossary. Appendices are counted as substantive because they contain explanatory content, but both counts are given. No page is blank; the shortest body pages hold 75-100 words (chapter-end boxes such as takeaways and assignments).

| Measure | Before | After |
|---|---:|---:|
| PDF pages (A5, 420 x 595.92 pt) | 49 | **160** |
| Covers | 2 | 2 (pp. 1, 160) |
| TOC and front matter | pp. 2-4 | pp. 2-4 |
| Chapters (all body chapters) | pp. 5-41 = 37 | pp. 5-141 = **137** |
| Appendices (visual guides p. 142, A 143-144, B 145-146, C 147-152, D 153-157 shared with the References heading) | 4 | 15 (pp. 142-156) |
| References and Glossary | pp. 46-48 | p. 157 (heading only) and pp. 158-159 |
| **Substantive pages incl. appendices** | **41** | **152** (pp. 5-156) |
| **Substantive, chapters only (excluding all appendices)** | **37** | **137** |

Requirement (at least 100): met on the strict chapters-only count (137) and on the inclusive count (152). Even without Appendices C and D the total is 141.

Typography: no CSS or build setting was changed. `git diff tools/` is empty; theme.css still sets body 10.2pt, line-height 1.55, A5 margins 18/16/20/16 mm. The page growth comes from content, not spacing. (Tables use pandoc's relative column widths, set only through the number of dashes in each table's separator row by `qa/eb006_table_tune.py`, so no word breaks inside a cell.)

## 5. Verification

| Check | Result |
|---|---|
| Calculation script `ebooks/EB006/qa/eb006_expansion_calcs.py` (python3 -I): double-entry ledger of the walkthrough month (trial balance 67,770 = 67,770; assets 48,935 = liabilities 10,570 + equity 38,365; bank change 735 by bridge and by cash statement), reconciliations, aging, DSO/DPO/stock days, FIFO/average (cost of sales plus closing stock = 2,060 in both), petty cash, till, card settlement, payroll journal, budget and flex, forecasts, sampling, 20 exercise answers, 40+ spot assertions | All assertions pass |
| `--check`: each of 37 generated tables appears verbatim in the manuscript | 37 of 37, 0 missing |
| Two arithmetic slips caught and fixed by the script during the work | loan-principal sign in the profit-to-cash bridge; aging list total (14,900 vs 13,900 ledger) |
| Prose slips caught by reading and fixed | stray "?" reasoning in the first draft of the non-closing reconciliation (rewritten with the direction-of-difference logic); "Eight" vs seven lines with no variance; wrong "three overdue invoices on 14-day terms" sentence; "used only 8,450" wording; exercise 14 explanation of the flexed cost variance |
| Workbook tests `python3 tools/business_workbook_tests.py /tmp/eb006_wbt2.md` | 113/113 passed (workbook unchanged) |
| Importer tests `FACTORY_EBOOKS_DIR=... pytest -q tests/test_real_books.py tests/test_factory_adapter.py` | 10 passed (two runs). One earlier run printed 10 setup errors in 3 s while the parallel EB010 job was using the same database; the immediate rerun passed |
| Release manifest | regenerated by the build; 10 files; `sha256sum -c` 0 failures |
| PDF | opens, 160 pages, A5; Sample_Preview.pdf rebuilt from chapters 1-2 |
| EPUB | zip valid, mimetype `application/epub+zip` first, 33 XML parts all well-formed with xmllint. **EPUBCheck not run (not available in this sandbox).** |
| DOCX | converts and opens in LibreOffice (text export 30,424 words). Pandoc cannot embed SVG in DOCX (rsvg-convert missing), same as the earlier build: the three diagrams are absent from the DOCX only |
| ZIP | testzip OK, 13 entries (same set as before) |
| Forbidden-leftover grep (final MD, Prompt Library, PDF text, DOCX text): repo paths, templates/, research/, "blocked", "pending owner", "accountant has reviewed", "GST-compliant", COUNTIF, [REDACTED], undefined, unresolved placeholders | no hits |
| Rendered pages inspected visually (PNG at 75 dpi) | 27 body pages (PDF page numbers 7, 18, 20, 27, 34, 36, 43, 52, 60, 67, 69, 75, 84, 87, 95, 103, 106, 112, 117, 121, 126, 133, 138, 142, 150, 154, 156), plus TOC pp. 2-3 and the back cover. Viewed after the table-width fix and before the last small wording edits to prompts; the page count (160) did not change afterwards. Problems found and fixed: broken words in narrow table columns (capture log, budget, small-team matrix, templates) fixed by column widths and shorter headers and wording. Left as is: some tables split across a page with the header row repeated, and one chapter-intro page has a short gap before a table that is kept together |
| Existing fixes kept | no repo paths in reader text; "not accounting or tax advice" stance; jurisdiction-neutral; no claim that an accountant reviewed it; MSMED wording unchanged; no prompt asks for unredacted data (payroll and redaction prompts say totals or synthetic only) |

## 6. Claims table (factual statements added, and their basis)

No tax rate, threshold, filing date, statistic, legal citation or software feature was added. All business figures are fictional and labelled so. Statements below are the only general factual claims; none was checked against a primary source I opened this session.

| # | Claim (where) | Type | Basis | Status |
|---|---|---|---|---|
| 1 | Every double-entry transaction has equal debits and credits; assets and expenses rise with debits, liabilities, equity and income with credits (ch 3, glossary) | Standard bookkeeping convention | Textbook convention; computed trial balances balance | Not checked in a primary source; no standard is cited |
| 2 | A balanced trial balance does not prove accuracy (ch 3) | Logical statement | Follows from the definition | Logical |
| 3 | Swapping two digits changes a number by a multiple of 9 (ch 3, 5, App C) | Arithmetic | Recomputed on 6 examples in the script; text says it is a clue, never proof | Verified by arithmetic |
| 4 | Cash basis vs accrual basis described; which applies depends on jurisdiction (ch 3) | Definition, deferred | No jurisdiction stated | Deferred to the accountant |
| 5 | Prepayment, accrual and deferred-income treatment illustrated (ch 3) | Concept | Computed examples; "ask your accountant" stated | Illustration only |
| 6 | FIFO and weighted average cost described; which methods are permitted depends on jurisdiction (ch 9) | Definition, deferred | Computed example | Deferred to the accountant; no standard cited |
| 7 | Cost of stock may include costs such as delivery (ch 9) | Hedged | "Depending on the rules you follow"; accountant to list | Hedged, not verified |
| 8 | Margin, markup, DSO, DPO, runway and reorder-point definitions (ch 9, 12, 6) | Conventions | Stated as conventions; computed examples | Conventions, not rules |
| 9 | Imprest petty cash method; till and card settlement reconciliation (ch 8) | Standard control practice | Computed examples | Not verified in a source |
| 10 | Credit notes are issued instead of editing a sent invoice; content and numbering rules differ by jurisdiction (ch 6) | Practice, deferred | Same stance as the earlier edition (its review noted CGST s.34 exists; not repeated here) | Deferred |
| 11 | Payroll: gross, deductions withheld, employer costs; amounts come from a provider; employee vs contractor is a legal question (ch 10) | Concept, deferred | No rates or rules stated | Deferred to a professional |
| 12 | Fixed-interval sampling with a random start (ch 16, App C) | Method | Computed; text says no statistical confidence is claimed | Method only |
| 13 | Lender, auditor and accountant request lists vary; ask for theirs (ch 14, 16) | Hedged | "May", "often", "follow the actual request list" | Hedged |
| 14 | Fraud patterns table (ch 15) | Descriptive | No frequency or statistic given; patterns illustrate why a control exists | Descriptive |
| 15 | Hypothetical examples (market stall, soap maker, nursery, bakery, consultancy, landscaping firm) | Fictional | Each is labelled hypothetical; outcomes are not claims about real firms | Fictional |
| 16 | Time estimates in the close task table (ch 11) | Planning guide | Stated as an estimate to replace with the reader's own record | Not a measurement |

## 7. What I could not do, and caveats

- **EPUBCheck** could not be run here; XML well-formedness only. Run EPUBCheck before sale.
- **No accountant review.** Tax treatment, accounting-method, payroll and record-keeping statements are all deferred to a professional; a qualified accountant should still read the new chapters (especially 3, 9, 10, 15, 16) before any claim of professional review, which the book must not make.
- **No live AI test** of any prompt (25 prompts, all labelled untested; static wording check only).
- **No primary sources opened** this session. The factual statements in section 6 are standard conventions or hedged; I did not verify them against a published standard or official guidance, and the book cites none.
- **No new diagrams.** The existing diagram specs and the three SVGs were kept (only their "(Chapter N)" subtitles were updated). New figures would need the shared diagram tool.
- **Workbook unchanged.** Exercises and templates are plain tables in the book (Appendices C and D), not tested worksheets. Appendix A (tutorial) and Appendix B (case studies) are unchanged.
- **Appendix D** is partly blank forms (about 5 pages); even excluding Appendices C and D the book has 141 substantive pages.
- **DOCX** has no diagrams (SVG not convertible here), as in the earlier build.
- **V1 copy** in `ebooks/EB006/final/` was not touched; it is stale and must not be sold.
- **Marketplace/store listing** text, price, imprint and release authorisation are owner decisions and were not changed. The factory-wide STATUS and QUESTIONS files and shared tools were not touched.
- Fictional dates in the aging example (30 September, 2026 calendar) are used only to compute days overdue.
- An unexpected result worth knowing: the book is now far above the 100-page minimum (137 chapter pages). If a shorter book is preferred, Appendix D, chapter 17's recipes 6 to 9, and parts of chapters 13 and 16 are the least essential candidates; none is padding.
