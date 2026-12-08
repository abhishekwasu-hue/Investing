# EB007 expansion report (2026-12-08)

Book: "AI Automation for Retail Businesses" (author Sharayu Gaigole). Goal: from 48 PDF pages (41 substantive) to at least 100 substantive rendered A5 pages with genuinely new content. This is an AI-assisted expansion. It is NOT a lawyer, accountant or other professional review and must not be described as one. No git write command was run. Only `digital-product-factory/ebooks/EB007/**` and this report were touched. Shared `tools/` and `theme.css` are unchanged. `ebooks/PORTFOLIO.md` (EB007 row still says "48 pp") and the factory STATUS and QUESTIONS files were NOT edited (outside my scope); the lead should update them.

## 1. Audit (before)

| Item | Before |
|---|---|
| PDF pages (V2 Premium_Ebook.pdf) | 48 |
| Covers, TOC, front matter | pp 1-4 |
| Chapters 1-10 | pp 5-40 |
| Appendices (visual guides, A, B) | pp 41-45 |
| References and Glossary | pp 46-47 (48 = back cover) |
| **Substantive pages (pp 5-45)** | **41** (chapters only 36) |
| Deficit to 100 | 59 pages |
| Manuscript words | 6,662 |

Existing text audit (reader-facing leftovers and claims):
- Appendix A and the References contained repo paths (`templates/...`, `ebooks/EB007/qa/...`, `ebooks/business_workbook_fixture_results...`, `research/COMPETITOR_SCAN.md`) and internal phrasing ("verified verbatim in this review", "NOT confirmed ... in this review"). All removed or rewritten.
- The shared builder printed "Publishing imprint: pending owner decision" and a tracking-sheet sentence in the front matter. The per-book copy `ebooks/EB007/build_eb007.py` (from the EB010 copy) removes both; the copyright line reads "Author: Sharayu Gaigole."
- Chapter 9 said promotional messages "usually / normally require consent". That is not true everywhere (see claims table, row 10). Rewritten as market- and channel-dependent, with one verified example and a not-advice statement.
- Cross-references to "EB006, Chapter 6", "EB001, Chapter 12", "EB003, Chapter 9" would break when those books are renumbered; changed to topic references.
- Chapter 3 described only the reorder point while the workbook and Appendix A use an order-up-to rule; a bridging paragraph now points to the new Chapter 12.
- Disclaimer now says the book is AI-assisted, not reviewed by a lawyer, accountant or other licensed professional, and is not advice (book.json, printed on the copyright page, in the About text and References).
- Not changed: Appendix B (generic case studies), the three diagrams, the workbook (tested 113/113).

## 2. Plan (as executed)

Principle: add only what a shop owner needs for the book's promise; one fictional running shop (Lantern Lane) plus three other fictional shops; no statistics, no vendor feature or price claims, no statute numbers; every number computed with asserts. New Part V "Playbooks" (Ch 11-19) and Part VI "Practice" (Ch 20-22), plus Appendix C. Existing chapters 1-10 keep their numbers; each got at most one "where to go next" sentence.

| New | Title | What it adds |
|---|---|---|
| 11 | Reading Your Sales Data | Flag columns, plain vs adjusted average (promotion and stock-out weeks), median vs mean, forecast error and bias test, seasonal index |
| 12 | Reorder Arithmetic, Worked Through | Safety stock by two methods (peak-week buffer, z-method), reorder point, order-up-to level, pack sizes and minimums, lead-time sensitivity, EOQ (computed) |
| 13 | ABC Classes, Count Frequency and Slow Stock | 20-SKU ABC ranking with a stated cut-off rule, count schedule, weeks of cover, slow-stock rule |
| 14 | Running a Count Day | Blind count procedure, 12-item valued count sheet, net vs gross variance, cause table, six-month trend |
| 15 | Supplier Scorecards and Receiving | Delivery log, on-time / in-full / OTIF, actual lead time, lateness buffer, receiving routine, shortage and damage claim |
| 16 | Pricing Arithmetic and Markdown Plans | Margin vs markup, tax-inclusive price, price points, volume needed to hold margin, ladder vs single cut |
| 17 | Product Data Lab and Barcode Check Digits | Messy 14-row export with 11 computed findings, GS1 check-digit method (verified), transposition blind spot (brute-force tested), labels and location codes |
| 18 | Returns Analysis and Channel Buffers | Return rate and reasons, graded value recovery, statutory return rights examples (verified, qualified), channel buffer arithmetic, oversell walk-through |
| 19 | Store Routines, Shift Handover and Weekly Measures | Routine calendar, opening and closing lists, filled handover note, weekly measures, tool-may / person-must table |
| 20 | AI Prompt Recipes for Store Work | Green/amber/red data classes, five-part prompt anatomy, 8 recipes (each with verify and limit), prompt test method with computed result |
| 21 | Three Fictional Stores | Three short cases with computed numbers |
| 22 | Exercises with Answer Keys | 18 exercises, every answer computed |
| App C | Plain Templates | 10 blank forms (no formulas) |
| Glossary | +16 terms, sorted | |

Not added: new diagrams (shared diagram tool), new workbook sheets (tested workbook left unchanged, per instruction; exercises and templates are plain tables).

## 3. New files and word counts (manuscript source)

| File | Before | After |
|---|---:|---:|
| ch01-ch10 (edited slightly) | 5,476 | 5,842 |
| ch11 Reading Your Sales Data | 0 | 1,746 |
| ch12 Reorder Arithmetic, Worked Through | 0 | 1,867 |
| ch13 ABC Classes, Count Frequency and Slow Stock | 0 | 1,666 |
| ch14 Running a Count Day | 0 | 1,490 |
| ch15 Supplier Scorecards and Receiving | 0 | 1,382 |
| ch16 Pricing Arithmetic and Markdown Plans | 0 | 1,620 |
| ch17 Product Data Lab and Barcode Check Digits | 0 | 1,754 |
| ch18 Returns Analysis and Channel Buffers | 0 | 1,453 |
| ch19 Store Routines, Handover and Weekly Measures | 0 | 1,293 |
| ch20 AI Prompt Recipes for Store Work | 0 | 1,989 |
| ch21 Three Fictional Stores | 0 | 796 |
| ch22 Exercises with Answer Keys | 0 | 1,598 |
| ap-C Plain Templates | 0 | 858 |
| ap-00, ap-A, ap-B | 1,023 | 1,025 (A edited) |
| references-glossary | 163 | 669 (rewritten References with 9 dated sources, +16 glossary terms) |
| **Total** | **6,662** | **27,048** |

New text about 20,400 words (19,512 in the 13 new files plus about 900 in edits, References and glossary). Prompts: 11 to 27 in the book (Prompt Library regenerated, 27, all labelled untested). Static prompt check 27/27 pass (rule-based wording check only; no live model).

Source of numbers: `ebooks/EB007/qa/eb007_expansion_calcs.py` (python3 -I) with `c1.py` to `c5.py`, `reg.py`; the chapters are rendered from `qa/src/*.md.tpl` so that each table and each computed figure in prose comes from the scripts. `--check` confirms all 36 generated tables appear verbatim in the manuscript (36 of 36). Numbers typed by hand in templates were reviewed by reading the generated text (see section 5, slips).

## 4. Page-count method and result

Method: `pdfinfo` page count, then `pdftotext -layout` per page, classified by heading. Excluded: front cover, TOC and front matter (pp 2-5; p 5 is shared between the copyright and the start of Chapter 1 and is excluded to be conservative), the References and Glossary (pp 150-153) and the back cover (p 154). Appendices are included in the main count and shown separately.

| Measure | Before | After |
|---|---:|---:|
| PDF pages (A5, 420 x 595.92 pt) | 48 | **154** |
| **Substantive pages incl. appendices (pp 6-149)** | **41** | **144** |
| Chapters 1-22 only (pp 6-140, excluding visual guides, A, B, C) | 36 | **135** |
| Excluding Appendix C blank templates (pp 146-149) as well | 41 | 140 |
| Blank pages | 0 | 0 |
| Pages with under 100 words in the body | 1 | 11 (chapter-end takeaway pages and the 3 template pages; the lowest body pages are 46 to 77 words) |
| Words in PDF text | 7,984 | 27,828 |

Requirement (at least 100): met on every count, with a margin of 35 to 44 pages. The margin is not padding: the new chapters are 800 to 2,000 words each with computed tables and worked examples. Some pages carry white space because the builder keeps a heading with its table or box (this guard is the EB010 one).

Typography: no CSS or build setting was changed. Body font 10.2 pt, A5 margins unchanged (the theme file is shared and untouched; the per-book builder appends only the EB010 layout guard to this book's build copy). Table column widths are set only through the dash counts of the separator row (`qa/eb007_table_tune.py`).

## 5. Verification

| Check | Result |
|---|---|
| Calculation scripts (`python3 -I qa/eb007_expansion_calcs.py`) | All assertions pass (about 120 asserts: averages, reorder arithmetic, ABC, counts, supplier measures, pricing, GTIN check digits incl. brute force 20,000 single-digit errors and 18,000 adjacent transpositions, returns, buffers, 18 exercise answers, case numbers) |
| `--check` | 36 of 36 tables verbatim in the manuscript, 0 missing, 0 unused |
| Slips caught during the work | Median of Item B assumed 16 (actual 15.5); wrong sum of Item B (224 vs 212); safety-stock values (2.78 vs 2.62, 4.23 vs 4.40) and peak buffer for tea towels (5 vs 9); EOQ costs (704.64 vs 529.28); supplier measures (my guessed 4 / 4 / 0 OTIF vs computed 5 / 3 / 0); exercise 11 net/gross/flagged items; exercise 14 percentage (96.0 vs 97.6); exercise 5 standard deviation; a text error where "60% margin needs 16.67" (correct: 40% margin gives 16.67, 60% gives 25.00), found by looking at the rendered page; "similar total effort" for 140 vs 80 counts (rewritten); "good" in a prompt (static check) |
| `python3 tools/business_workbook_tests.py /tmp/EB007_wbt.md` | 113/113 passed (workbook unchanged) |
| `python3 tools/static_prompt_check.py ebooks/EB007` | 27 of 27 pass (marked inputs, output-format, verification, safe-data line) |
| Release manifest | regenerated by the build; 10 files; `sha256sum -c` 10 OK, 0 failures |
| PDF | opens, 154 pages, A5; Sample_Preview.pdf rebuilt (chapters 1-2) |
| EPUB | mimetype `application/epub+zip` first; 37 XML/XHTML/OPF/NCX/SVG parts all well-formed (lxml). **EPUBCheck was NOT run (not available in this sandbox).** |
| DOCX | converts and opens in LibreOffice (26,801 words in text export). Pandoc cannot embed SVG in DOCX here (rsvg-convert missing): the three diagrams are absent from the DOCX, as in the earlier build |
| ZIP | testzip OK, 13 entries |
| Forbidden-leftover grep (final MD, Prompt Library, PDF text, sample, DOCX text, EPUB) for repo paths, `templates/`, `research/`, `qa/`, pending, blocked, tracking sheet, "this review", imprint, GST-compliant, COMPETITOR, undefined, REDACTED | No real hits. Only matches: "Depending" (contains "pending"), "new competitor" in Chapter 3, and the pandoc `:::` fences in the Markdown manuscript source (same as EB006 and EB010 manuscripts) |
| "reviewed" statements | Only the required disclaimer ("has not been reviewed by a lawyer, accountant or other licensed professional") and neutral uses (buffers reviewed, held orders reviewed) |
| Rendered pages inspected visually (PNG at 75 dpi, all viewed) | About 40 pages across the builds: PDF pages 6, 43-46, 52-54, 56-57, 60-63, 67-69, 71-73, 75-77, 82-86, 91-94, 99, 100-103, 107, 109, 111, 115-116, 120, 123, 127, 130-135, 142-145, 151 (page numbers shift by a page or two between builds). Problems found and fixed: 9-column ABC table (words broken) reduced to 7 columns; 9-column reorder table reduced to 7; long headers shortened; messy export table (status column removed, first column widened); SKU codes breaking at the hyphen (first-column width rule); blank template rows collapsing to a thin line (non-breaking space cells); literal backslashes in template cells (fixed with `&nbsp;`). Left as is: some tables split across a page with the header row repeated, half-empty pages where a heading, table and its box are kept together, and chapter-end pages of 46-98 words (takeaway and assignment boxes, the inherited design). A page-by-page review of all 154 pages at full size was NOT done |
| Fonts | No Devanagari font is installed; no Devanagari appears in the book |
| Importer tests | NOT run (per instruction; the lead runs them) |

## 6. Claims table

All business figures, names, shops and codes are invented and labelled so. "Opened" means fetched with WebFetch or found with WebSearch and the page read this session.

| # | Claim in the book | Source (opened 8 Dec 2026 unless stated) | Verdict |
|---|---|---|---|
| 1 | GTIN check digit: add alternate digits from the right, x3, add the rest, round up to a multiple of 10; worked example 501234567000 gives alternate sum 12, x3 = 36, others 21, total 57, check digit 3 | gs1uk.org/knowledge-hub/standards/what-is-a-check-digit (GS1 UK) opened; www.gs1.org page returned HTTP 403, so the GS1 UK page (a GS1 member organisation) is the cited source | Verified (GS1 UK); my script reproduces 3 and validates 5012345670003 |
| 2 | A check digit misses adjacent transpositions only when the digits differ by 5 (or are equal); single-digit changes are always caught | Own arithmetic: weights 3 and 1; brute-force tested on random codes | Verified by computation (not from a source; stated as arithmetic) |
| 3 | AVERAGE, AND, ROUNDUP (Appendix A), plus STDEV, IF, ABS etc. are on Google's function list | support.google.com/docs/table/25273 opened; all 15 names present | Verified (this closes register rows 2, 3, 8 of the 29 Nov register) |
| 4 | Reorder point = forecast usage in the lead time plus safety stock | en.wikipedia.org/wiki/Reorder_point opened (quote: "normally calculated as the forecast usage during the replenishment lead time plus safety stock") | Verified (general reference, not a standard) |
| 5 | Safety stock for constant lead time = z x std dev of demand x square root of lead time; z about 1.65 at a 95% service level | en.wikipedia.org/wiki/Safety_stock opened; also computed with `statistics.NormalDist` (inverse CDF of 0.95 = 1.645) | Verified; the book qualifies the bell-shaped assumption |
| 6 | "Peak-week buffer" (highest week minus average, times lead time) | Not in any source (the Wikipedia page does not mention it) | Labelled in the text as a rule of thumb of this book with no service level; not a sourced method |
| 7 | ABC classes: tight / less tight / simplest control; no fixed thresholds; percentages are examples | en.wikipedia.org/wiki/ABC_analysis opened ("There are no fixed thresholds for each class") | Verified; the book's 70/90 rule is declared as its own example |
| 8 | EOQ = sqrt(2DK/h), applies when demand is constant | en.wikipedia.org/wiki/Economic_order_quantity opened | Verified; inputs invented |
| 9 | US FTC: commercial email under CAN-SPAM uses an opt-out system; clear opt-out; honour within 10 business days; no prior-consent requirement stated | ftc.gov/business-guidance/resources/can-spam-act-compliance-guide-business opened | Verified for US commercial email only; the book says other channels and countries differ and states none |
| 10 | Earlier text "promotions usually/normally require consent" | Contradicted for US email by row 9 | Softened (market- and channel-dependent); EU or UK consent rules NOT stated (not fetched) |
| 11 | EU: most distance purchases can be cancelled within 14 days without justification, from delivery for goods; exceptions (made-to-order or personalised, unsealed media and others) | europa.eu/youreurope/citizens/consumers/shopping/returns/index_en.htm opened | Verified; given as an example, with "rules differ" |
| 12 | UK: customers can cancel up to 14 days after delivery; if not told of the right, up to 12 months | gov.uk/online-and-distance-selling-for-businesses opened | Verified; example only |
| 13 | Rules about "was/now" prices exist in some markets | EUR-Lex fetch for Directive 2019/2161 returned empty; Commission price-indication page returned 404 | NOT verified: stated only as "some markets have rules, check yours"; no rule, number or country named |
| 14 | Margin, markup, weeks of cover, on-time/in-full, mean absolute error, bias, seasonal index definitions | Conventions defined in the text and computed | Conventions, not rules |
| 15 | Count, receiving, handover, scorecard, buffer rules (e.g. blind count, count twice above a threshold, hold the invoice until accepted) | Procedural advice | Advice, not factual claims; no source claimed |
| 16 | The 10% tax rate, all prices, volumes, shop names, return and delivery data | Invented | Labelled invented; the tax chapter says it is not a rate of any country |
| 17 | Tax, accounting and legal items (tax-inclusive margins, supplier claims, return rights, consent) | None | Each carries a "check for your market / adviser" statement; the book is stated to be AI-assisted and not professionally reviewed |
| 18 | Vendor or tool features, prices, statistics, benchmarks | None stated | The data-class table says to read your own tool's terms; no tool terms are stated |

## 7. What I could not do

- **EPUBCheck** could not be run; XML well-formedness only. Run it before sale.
- **No live AI test** of any prompt (27 prompts, all labelled untested; static wording check only). The prompt-test method in Chapter 20 is described, not executed with a model.
- **No lawyer or accountant review.** Tax, accounting, consent, return-rights and data-protection passages are general and hedged; a specialist should read Chapters 9, 16 and 18 before any claim of professional review, which the book must not make.
- **EU/UK marketing-consent law, price-reduction ("was/now") rules and any data-protection statute** were not verified and are not stated.
- **Full-size page-by-page review** of all 154 pages was not made; about 40 pages were viewed (listed above).
- **Importer tests** not run (instruction).
- **Workbook unchanged**: no new worksheet sheets; Chapters 11-22 use plain tables. `templates/build_templates.py` is older than the packaged xlsx and was not run.
- **DOCX has no diagrams** (SVG not convertible here), as before.
- **V1 files** in `ebooks/EB007/final/` are stale and untouched.
- **Shared files** (`ebooks/PORTFOLIO.md`, STATUS, QUESTIONS Q18 text) not edited; Q18's stance (per-SKU inputs, order-up-to rule, synthetic examples, no universal values) is kept in Chapters 12 and Appendix A.
- Version tag "Version 2.0" in covers and footers is inherited and unchanged.
- Fictional "invented" outcomes in Chapter 21 and the hypothetical examples are illustrations, not results.
