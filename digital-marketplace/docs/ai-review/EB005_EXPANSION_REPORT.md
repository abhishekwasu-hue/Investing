# EB005 expansion report (2026-12-08)

Book: "AI-Powered Sales & Customer Service" (author Sharayu Gaigole). Goal: from 48 PDF pages to at least 100 substantive rendered A5 pages with genuinely new content. This is an AI-written expansion. It is NOT a lawyer, accountant or other licensed-professional review and must not be described as one. No git write command was run. Only `digital-product-factory/ebooks/EB005/**` and this report were touched. `tools/` is unchanged (`git diff -- tools` empty); `ebooks/PORTFOLIO.md` was NOT touched (its EB005 row still says 48 pp; the lead should update it).

## 1. Audit (before)

| Item | Before |
|---|---|
| PDF pages (V2 Premium_Ebook.pdf as built 2026-11-28/29) | 48 |
| Covers | 2 (pp. 1, 48) |
| TOC and front matter | pp. 2-4 |
| Chapters 1-10 | pp. 5-41 = 37 |
| Appendices (visual guides pp. 42-43, A 43-45, B 45-46) | about 5 |
| References and Glossary | pp. 46-47 |
| Substantive pages incl. appendices (pp. 5-45) | 41 (chapters only: 37) |
| Deficit to 100 | 59 (63 chapters only) |
| Words (manuscript; table pipes not counted) | 6,548 |

Existing-text defects found and fixed (reader-facing): repo paths in the references ("research/COMPETITOR_SCAN.md") and Appendix A ("templates/...", "ebooks/business_workbook_fixture_results_...md"); QA jargon in Appendix A ("Functions used and their verification", "in this review", "Actual tested output"); imprint placeholder and test-tracking-sheet text in the shared builder's front matter; unsupported generalisations ("Most lost sales ... are not lost on price", "Most lost information is lost at handoffs", "Customers judge service by two things", "in many markets it must tell customers", "Poor routing causes the common failures", "the time goes to leads that will never buy"). The existing FACT_CHECK_REGISTER (29 Nov) was "INCOMPLETE; no general claim checked against a source"; see section 6.

## 2. Plan (as executed)

Principle: add only what a 2-10 person sales/service team needs, keep the book's voice and box patterns, no renumbering of chapters 1-10 (new material is Parts V-VII, chapters 11-23, plus targeted expansions of chapters 1-4, 8, 10 inserted before each chapter's example box). One fictional running business (Kestrel Signs) plus other labelled-fictional examples. No statistics, vendor features, prices or statute numbers added. Every number comes from a script with asserts.

| New or expanded | What it adds |
|---|---|
| Ch 11 Follow-Up Cadence | Four-touch quote cadence with working-day dates computed, enquiry cadence by score band, nurture list rules, reply-handling table, weekly time arithmetic, prompt |
| Ch 12 Response Times and Workload | Clock rules, 14-case log with working-hours arithmetic (calendar-hours trap computed), mean vs median, nearest-rank 80th percentile, share within standard, capacity/load and backlog arithmetic |
| Ch 13 Objection Library | Counting 45 objections, cumulative shares, objection types, five-part response worked through, library format, source check prompt |
| Ch 14 Quotes, Pricing and Margin Hygiene | Ten-point quote check, complete quote with discount/tax/deposit, rounding difference, margin vs markup, cost of a 5% discount (13.1% of margin), approval limits, win rates with small-sample caution |
| Ch 15 Ticket Triage, Priority and Escalation | Urgency x impact grid (rule asserted), 12 tickets triaged, escalation ladder with working-hours due times, clock pause worked (26 - 19 = 7 h), duplicates/reopened/linked, prompt |
| Ch 16 Tone and De-escalation | Four-part reply, four before/after rewrites with computed words per sentence, phrases to retire, complaint steps, goodwill budget arithmetic, AI limits, prompt |
| Ch 17 Knowledge Base | Gap analysis from a 60-ticket log (coverage 51.7% to 85.0%), article template with escalate-when, example article, risk-based review calendar with calendar-month dates, 20-question test with launch rule |
| Ch 18 Quality Sampling and Calibration | Sample-size rule table, scored 10-conversation sample with a promise gate, item counts, AI vs human on 5+5 (no conclusion), agreement and Cohen's kappa (0.66), error-cause table, coaching note |
| Ch 19 Measuring the Pipeline | Funnel conversions, loss reasons, lead-source table (50.00 / 200.00 / 450.00 per win), cycle-time median, stale-item rule, weighted pipeline as a range with the largest deal named |
| Ch 20 Customer Data, Consent and Records | Data inventory, green/amber/red classes, redaction routine with a pattern-check demonstration (finds email and long numbers, not the name), call recording questions (no rule stated), retention and request schedules with computed dates (all periods invented), incident steps, vendor questions; AI-assisted / not-legal-advice disclaimer |
| Ch 21 Launching and Monitoring an Assistant | One-page specification, handover triggers, customer text is data, 40-question test that fails the launch rule (3 fails), four-week monitoring table (week 3 reading), failure modes, pause procedure |
| Ch 22 Three Scenarios | Kestrel Signs, Halden Home Services, Mossbank Plants; each with decisions, a computed measure and an honest caveat that several things changed at once |
| Ch 23 Exercises with Answer Keys | 17 exercises, all numerical answers computed and asserted |
| App C | Nine plain-table templates (lead record, call note, quote checklist, ticket log, handoff, weekly review, KB article, calibration, assistant spec) |
| Expansions | Ch1 flow mapping and record-field spec; Ch2 20-enquiry rule test and round-robin worked; Ch3 six leads scored; Ch4 question bank and filled call note; Ch8 disclosure and sample wording with Article 50 example, disclaimer; Ch10 chapter map and weekly rhythm; one-line cross-references in 5-7 and 9 |
| Glossary | 15 new terms; references rewritten with the pages actually read and dates |
| Not added | New diagrams (shared diagram tool); changes to the tested workbook; worksheet versions of the exercises |

book.json: "about" extended and an "About this edition" paragraph added (AI-written, not professionally reviewed, figures invented); disclaimer and back-cover fine print now say the same. chapter_extras.json: entries 11-23 and Parts V, VI, VII.

## 3. Files and word counts (manuscript source, table pipes not counted)

| File | Before | After | Change |
|---|---:|---:|---:|
| ch01 | 522 | 823 | +301 |
| ch02 | 517 | 931 | +414 |
| ch03 | 510 | 804 | +294 |
| ch04 | 692 | 1,006 | +314 |
| ch05 | 508 | 507 | -1 |
| ch06 | 503 | 517 | +14 |
| ch07 | 563 | 587 | +24 |
| ch08 | 542 | 935 | +393 |
| ch09 | 672 | 682 | +10 |
| ch10 | 594 | 808 | +214 |
| ch11 NEW | 0 | 1,410 | +1,410 |
| ch12 NEW | 0 | 1,435 | +1,435 |
| ch13 NEW | 0 | 1,373 | +1,373 |
| ch14 NEW | 0 | 1,305 | +1,305 |
| ch15 NEW | 0 | 1,431 | +1,431 |
| ch16 NEW | 0 | 1,484 | +1,484 |
| ch17 NEW | 0 | 1,442 | +1,442 |
| ch18 NEW | 0 | 1,208 | +1,208 |
| ch19 NEW | 0 | 1,262 | +1,262 |
| ch20 NEW | 0 | 1,549 | +1,549 |
| ch21 NEW | 0 | 1,426 | +1,426 |
| ch22 NEW | 0 | 993 | +993 |
| ch23 NEW | 0 | 1,511 | +1,511 |
| ap-A (wording fixes) | 516 | 566 | +50 |
| ap-C NEW (templates) | 0 | 375 | +375 |
| references and glossary | 169 | 581 | +412 |
| ap-00, ap-B | 240 | 240 | 0 |
| **Total** | **6,548** | **27,191** | **+20,643** |

Generators (kept for reproducibility): `ebooks/EB005/qa/expansion_src/` (`h.py` helpers, `gen_a.py` to `gen_e.py` with assertions on every computed number, `orig/` holds the 12 original files that are edited by inserts, `gen.py` runner; `python3 gen.py --write` regenerates all new and edited chapters from the originals). Prompts: 9 to 21 (Prompt Library regenerated, all labelled untested).

New builders: `ebooks/EB005/build_eb005.py` (copy of the EB010 builder: imprint line is only "Author: Sharayu Gaigole."; no tracking-sheet sentence; the layout guard appended to this book's copy of the theme only; PART_CLASS extended with VII) and `ebooks/EB005/build_extras_eb005.py` (workbook print and prompt library).

## 4. Page-count method and result

Method: `pdfinfo`, then `pdftotext` per page, classified by headings. Excluded: both covers, TOC and front matter ("About this edition", colour key, testing status, copyright), References, Glossary. Reported three ways.

| Measure | Before | After |
|---|---:|---:|
| PDF pages (A5, 420 x 595.92 pt) | 48 | **165** |
| Covers | 2 | 2 (pp. 1, 165) |
| TOC and front matter | pp. 2-4 | pp. 2-5 |
| **Chapters 1-23 (strict count, appendices excluded)** | **37** | **146** (pp. 6-151) |
| Visual guides, Appendix A, Appendix B | about 5 | about 6 (pp. 152-157, unchanged apart from Appendix A wording) |
| Appendix C templates (mostly blank forms, not counted) | 0 | about 5 (pp. 157-161) |
| References and Glossary | 2 | about 4 (pp. 161-164) |
| Chapter pages with at least 100 words (drops 5 short chapter-end pages: 64 to 99 words) | n/a | 141 |
| Substantive incl. Appendices A and B | 41 | about 152 |

Requirement (at least 100): met on the strict count (146) and on the conservative count (141), with Appendix C and all appendices ignored. No blank page except the two covers. The pre-existing chapters 1-10 now take pp. 6-53 (48 pages, up from 37) because of the expansions; Chapters 11-23 take pp. 54-151 (98 pages). Even the 98 pages of wholly new chapters nearly reach 100 on their own. Typography unchanged: no change to `theme.css`, body 10.2 pt, A5 margins; the build only appends a small layout guard to this book's copy of the theme (keep lead-in lines with their table/list, keep tables of up to six rows unbroken). That guard leaves some pages with white space at the bottom (a table kept whole moves to the next page); I judged this acceptable and did not shrink spacing.

Honest note: 146 is well above 100 mostly because the new chapters average about 1,350 words, with tables and boxes; if a shorter book is preferred, the least essential candidates are Chapter 22 (scenarios), Appendix C, Chapter 16's goodwill-budget section and parts of Chapter 19. None is padding.

## 5. Verification

| Check | Result |
|---|---|
| Generation scripts (python3, Decimal and datetime, asserts on every computed figure) | all assertions pass. The asserts caught my own wrong guesses during drafting: top-three objection share (I guessed 82.2%, computed 68.9%), scorecard totals (85 vs 88; AI-assisted and human both 44, not 42/43), round-robin counts (Asha 4, Ben 5, Chen 3, not 4/4/4), P1-P4 ticket counts, a "reduction in words" claim that was false for the refund reply (text rewritten), and the backlog days (0.5 of a day, not 2.5). |
| Hand spot checks | quote: 1,235.70 + 220.00 = 1,455.70; discount 72.785 shown 72.79; net with delivery 1,407.91; tax 168.9492 shown 168.95; total 1,576.86; deposit 473.06 + balance 1,103.80. Margin 555.70 / 1,480.70 = 37.5%; with discount 482.91 / 1,407.91 = 34.3%. Working hours Fri 15:30 to Tue 11:00 = 1.5 + 8 + 2 = 11.5. Kappa: observed 0.85, chance 0.5625, kappa 0.66. |
| `python3 tools/business_workbook_tests.py /tmp/EB005_wbt.md` | 113/113 passed (workbook unchanged). One earlier run failed with a LibreOffice recalculation error (rc=1, "failed to launch javaldx") while other agents were running soffice; the rerun passed. |
| `python3 tools/static_prompt_check.py ebooks/EB005` | 21/21 pass (rule-based wording check only; no live model). Two new prompts first failed the safe-data rule and were reworded. |
| Release manifest | regenerated (10 files); `sha256sum -c` 0 failures |
| PDF | opens, 165 pages, A5. Sample_Preview rebuilt from chapters 1-2. |
| EPUB | zip valid, mimetype first, 38 XML/XHTML/OPF/NCX/SVG parts all well-formed (python minidom). **EPUBCheck could not be run in this sandbox.** |
| DOCX | built by pandoc and converts to text; the three SVG diagrams are absent from the DOCX only (rsvg-convert missing), as before |
| ZIP | testzip OK, 13 entries |
| Forbidden-leftover grep (final MD, Prompt Library, PDF text, DOCX text): repo paths, templates/, research/, pending owner, blocked, tracking sheet, undefined, REDACTED, compliant, fixture_results, "in this review" | no hits. Only "reviewed by a lawyer ..." appears, always in the form "has not been reviewed" (required). `:::` fence markers appear only in the Manuscript.md deliverable (same as earlier builds). |
| Rendered pages viewed (PNG 80 dpi, 4-up contact sheets) | about 35 pages: PDF pages 2, 4, 5, 6, 12, 17, 54, 62, 63, 64, 66, 70, 73, 74, 78, 79, 80, 81, 86, 88, 94, 95, 101, 112, 117, 118, 120, 126, 127, 128, 137, 139, 141, 142, 145, 146, 150, 152, 154, 156, 157. Problems found and fixed: table headers breaking mid-word ("Cas e", "Acknowledge" split, "Urgenc y", "Loa d", "100 %") fixed by a column-width helper that reserves width for the longest header word and shorter headers; before/after replies merged into one paragraph in Chapter 16 (now bullets); "By item:" lead-in stranded from its table in Chapter 18 (restructured); "Media n" in the scenario table (explicit separator widths). Left as is: some pages end with white space where a kept-together table moves on; a few tables split across pages with the header repeated. Final render after the last wording edits was not re-viewed page by page; page count (165) did not change. |
| Devanagari | none in the book; no font needed |

## 6. Claims table (factual statements, new and existing)

Sources opened with WebFetch/WebSearch on 2026-12-08 are marked. Everything else is method, arithmetic or labelled fictional.

| # | Claim (where) | Source / basis | Verdict | Date |
|---|---|---|---|---|
| 1 | IF, COUNT, COUNTIF, MEDIAN, SUMPRODUCT (and ARRAYFORMULA, SUMIF, ROUND) appear on Google's Sheets function list (App A) | support.google.com/docs/table/25273 (fetched; descriptions read) | Verified, listing only. Behaviour of the array formula in Sheets not tested, and the book says so | 2026-12-08 |
| 2 | Older Excel needs Ctrl+Shift+Enter for array formulas; Microsoft 365 accepts Enter (App A) | support.microsoft.com "Guidelines and examples of array formulas" (fetched) | Verified, with "check your version" | 2026-12-08 |
| 3 | EU AI Act Art. 50(1): AI systems meant to interact directly with people must be designed so the people are informed, unless obvious from the circumstances (Ch 8) | artificialintelligenceact.eu/article/50 (fetched; unofficial reproduction). EUR-Lex fetch returned no content | Qualified in the book as an example from an unofficial reproduction, check the official text. Application dates NOT stated in the book (search results disagree on one law-firm alert and on Art. 50(2)); not verified against the Official Journal | 2026-12-08 |
| 4 | California bot-disclosure law (not in the book) | leginfo returned HTTP 403; search results secondary only | Not cited; no US state rule is stated | 2026-12-08 |
| 5 | "Some places may require an assistant to say it is automated" (Ch 8, 20, 21) | Claim 3 | Softened from "in many markets it must" | 2026-12-08 |
| 6 | Existing generalisations (ch 2, 3, 4, 5, 6) | No source | Softened to "can", "often", "some" | 2026-12-08 |
| 7 | Median is less distorted than the mean by a few long cases (ch 6, 12) | Arithmetic, computed on the 10 Standard cases (mean 14.47, median 8.04; without the longest 8.66 / 7.83) | Verified by computation | 2026-12-08 |
| 8 | Nearest-rank percentile, margin vs markup, Cohen's kappa formula, DSO-style load and capacity arithmetic | Definitions and arithmetic, recomputed in scripts | Verified by computation; kappa given as a formula, no interpretation scale asserted | 2026-12-08 |
| 9 | Customer recording, consent, retention periods and data-subject response periods (ch 20) | None stated; all periods and dates are labelled invented placeholders; book says not legal advice and not reviewed by a lawyer | Deferred to a qualified adviser | n/a |
| 10 | "Check the vendor's own terms" for what an AI tool does with pasted text (ch 20) | No vendor named or claimed | Method only | n/a |
| 11 | Hypothetical examples, scenarios, counts, 5/10/30 day cadences, tier hours, discount limits, goodwill budget, time per touch | Fictional, labelled; time per touch stated as an assumption to be replaced by the reader's own timing | Fictional, no outcome claimed as real | n/a |
| 12 | Quoted prompt behaviour ("AI check can miss", customer text may contain instructions) | Cautionary statements, no accuracy rate claimed | Hedged | n/a |

## 7. What I could not do

- **EPUBCheck** could not be run; XML well-formedness only. Run it before sale.
- **No lawyer, accountant or other licensed-professional review.** Chapters 8 and 20 touch disclosure, recording, consent, retention and data requests; they say they are AI-assisted and not reviewed by a lawyer, defer every rule to an adviser, and state no statute, period or rate as fact. A qualified reviewer should read them before any claim of professional review (which the book must not make).
- **Primary-source gaps.** EU AI Act Article 50 was read only on an unofficial reproduction; EUR-Lex returned nothing. The application date was left out because secondary sources conflict. California's statute could not be opened and is not cited.
- **No live AI test** of any prompt (21 prompts, all labelled untested; static wording check only).
- **Workbook unchanged**: the exercises and templates are plain tables, not tested worksheets.
- **No new diagrams** (shared diagram tool); the three existing SVGs kept.
- **Not re-viewed page by page after the last wording edits**; the final check was by text scans, page count and hashes.
- **Importer tests** were not run (as instructed). `ebooks/PORTFOLIO.md`, STATUS and QUESTIONS files and shared tools were not touched.
- `ebooks/EB005/final/` (V1 files) is stale and was not touched; it must not be sold.
- Marketplace listing text, price and release authorisation remain owner decisions.
