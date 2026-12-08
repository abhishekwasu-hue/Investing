# EB002 expansion report (2026-12-08)

Book: "The One-Person AI Company" (author Sharayu Gaigole). Goal: from 56 PDF pages to at least 100 substantive rendered A5 pages with genuinely new content. This is an AI-written expansion. It is NOT a lawyer, accountant, tax adviser or other professional review, and must not be described as one. No git write command was run. Only `digital-product-factory/ebooks/EB002/**` and this report were touched; shared `tools/` and `theme.css` are unchanged. The marketplace importer tests were not run (per instruction).

## 1. Audit (before)

| Item | Before |
|---|---|
| PDF pages (V2 Premium_Ebook.pdf, A5 420 x 595.92 pt) | 56 |
| Covers | 2 (pp. 1, 56) |
| TOC and front matter | pp. 2-4 |
| Chapters 1-12 | pp. 5-49 (45 pages) |
| Appendices (visual guides, A tutorial, B case studies) | pp. 50-53 (4 pages) |
| References and Glossary | pp. 54-55 |
| **Substantive pages (pp. 5-53, appendices included)** | **49** (chapters only: 45) |
| Deficit to 100 | 51 (55 on the chapters-only count) |
| Words (manuscript, excluding OUTLINE.md) | about 7,820 |

Existing-text audit findings (all fixed in the sources, see section 6): a repo path and register reference in the reader-facing References ("ebooks/EB002/research/SOURCE_REGISTER.md"); a repo path in Appendix A ("templates/EB002_worksheets.xlsx") and a repo results path ("ebooks/business_workbook_fixture_results_..."); a wrong cross-reference in Chapter 3 ("see Chapter 4 for prompt structure"); unsourced numbers stated as fact ("usually 30-40%" admin share in Chapter 2; "fifteen minutes plus checking" in Chapter 1; "twenty deliveries" removal rule in Chapter 6; "most owners keep" in Chapter 10); "decision fatigue" stated as a psychological fact (Chapter 9); "tends to repeat its errors" (Chapter 3); book IDs (EB001, EB005, EB006) used as names in reader text; the shared builder's imprint placeholder and test-tracking-sheet sentence.

## 2. Plan (as executed)

Principle: add only what a solo operator needs and what fits the book's promise (the owner as decision-maker and quality gate); keep voice and box patterns; all examples fictional and labelled; every number computed; no statistics, tax rates, statute numbers, prices or vendor-feature claims. Existing Parts I-III kept; new Part IV "Playbooks" (Chapters 13-18) and Part V "Practice and Cases" (Chapters 19-22), plus Appendices C and D.

| New or expanded | What it adds |
|---|---|
| Ch 13 NEW Why Reserve Hours Matter | Queue-model illustration (wait factor by booked share), reserve hours table, Little's law with a work-in-progress cap worked both ways, how to set a cap, prompt |
| Ch 14 NEW Pricing in Depth | Floor rate to quote in six steps: package hours, build-up, unbilled-hours table with the tipping point (19.6 h), discount test, fixed vs hourly, price of an extra round, prompt |
| Ch 15 NEW The Time Ledger | Six-category ledger (four weeks computed), delivery time by part (mean vs median), personal estimate multiplier (median 1.25), AI drafting vs checking time, prompt |
| Ch 16 NEW Intake, Briefs and Scope Change | Ten-field brief, written confirmation, inside/goodwill/change classification, scope log (8.5 h, 316 unbilled), change-order pricing, scripts, prompt |
| Ch 17 NEW Job Cards, Prompt Recipes, Testing | Open/redacted/closed data classes, five-part prompt anatomy, four filled job cards, ten-case role test (8/10; 25.9% bound if 10/10), prompt versioning, ten recipes (all with inputs, format, verification, safe-data line) |
| Ch 18 NEW How Much to Check | What a clean run proves (exact bound vs rule of three table), check-cost comparison in hours under two input sets (checking nothing is cheapest in one, checking all in the other), fixed-interval sampling with random start, prompt |
| Ch 19 NEW Cash, Buffers and Uneven Income | Twelve-month cash table (lumpy income), months of cover, late-payment test, one payment split into pools (15% explicitly an arithmetic example, not a rate), client concentration (44.4%), steady pay, prompt |
| Ch 20 NEW Client Lifecycle Playbooks | Six-step onboarding, telling clients how you use AI (no legal claim), five-step offboarding, difficult-situations table, refund arithmetic (explicitly not a legal rule), prompt |
| Ch 21 NEW Four Solo Businesses | Four fictional cases (translator, productised consultant, hybrid designer, template seller): capacity, required rate, plannable hours, risk, check, decision; product break-even table |
| Ch 22 NEW Contractors, Tools, Exit Plans | Cost per hour saved (28.24 vs 44.71 against floor 39.53), weighted scorecard and a weight change that flips the winner, subscription audit, exit plan, prompt |
| App C NEW | 20 numeric exercises plus 3 judgement exercises, full answer key (computed) |
| App D NEW | 10 blank plain-table templates (weekly plan, ledger, costing, scope log, job card, role test, check cost, client file, subscription audit, continuity sheet) |
| Existing chapters 1-12, App A, References, Glossary | Claim audits (section 6), cross-references, Chapter 1 week-measurement table and roadmap, 11 new glossary terms, reader-facing paths removed |
| Not added | New diagrams (shared diagram tool); worksheet exercises in the tested workbook (unchanged, 113/113); exercises are plain tables |

## 3. Files and word counts (manuscript source, including table text)

| File | Before | After |
|---|---:|---:|
| ch01 | 603 | 853 |
| ch02-ch12 (light edits, claim fixes, cross-references) | 5,720 | 5,757 |
| ch13 NEW | 0 | 1,272 |
| ch14 NEW | 0 | 1,188 |
| ch15 NEW | 0 | 1,125 |
| ch16 NEW | 0 | 1,102 |
| ch17 NEW | 0 | 1,797 |
| ch18 NEW | 0 | 1,198 |
| ch19 NEW | 0 | 1,246 |
| ch20 NEW | 0 | 929 |
| ch21 NEW | 0 | 1,075 |
| ch22 NEW | 0 | 1,197 |
| ap-C NEW | 0 | 1,022 |
| ap-D NEW | 0 | 631 |
| references-glossary | 194 | 523 |
| ap-00, ap-A, ap-B | 799 | 818 |
| **Total (without OUTLINE.md)** | **~7,820** | **22,075** |

New text is about 14,800 words in 12 new files, plus about 700 words of additions to existing files. Prompts: 8 in the book before; 27 now (Prompt Library regenerated, all labelled untested). Source of truth for rendered files: `ebooks/EB002/qa/src/*.md` (templates with `{{T:..}}`/`{{N:..}}` placeholders) rendered into `manuscript/` by `qa/eb002_expansion_calcs.py --render`.

## 4. Page-count method and result

Method: `pdfinfo` page count; `pdftotext -layout` per page; each page classified by its headings. Excluded: both covers, TOC (pp. 2-3), front matter (p. 4 and p. 5, which holds the copyright block above the start of Chapter 1 and is conservatively not counted), the References heading page (p. 130, shared with the end of Appendix D) and the Glossary. Appendices C and D are counted as substantive in the inclusive figure; the chapters-only figure excludes all appendices.

| Measure | Before | After |
|---|---:|---:|
| PDF pages | 56 | **134** |
| Chapters (all body chapters) | pp. 5-49 = 45 | pp. 6-117 = **112** (Chapter 1 starts on p. 5, not counted) |
| Appendices (visual guides p.118, A p.119, B p.121, C pp.122-125, D pp.126-130 shared with the References heading) | 4 | 12 (pp. 118-129) |
| **Substantive incl. appendices** | **49** | **124** (pp. 6-129) |
| **Substantive, chapters only (no appendices)** | **45** | **112** |
| Excluding the blank-form Appendix D and the exercises (chapters + visual guides + A + B) | 49 | 114 |

Requirement (at least 100): met on every count, strictest 112 pages. No blank pages (only the two covers have 0 words); the shortest body pages hold 73-93 words (chapter-end boxes and the template forms of Appendix D). Typography unchanged: `theme.css` untouched (body 10.2 pt, margins unchanged). The per-book builder appends only the EB010-style keep-with-next rules (intro line stays with its table or list), as already done for EB010.

## 5. Verification

| Check | Result |
|---|---|
| `python3 -I ebooks/EB002/qa/eb002_expansion_calcs.py`: every figure computed with asserts (floor 39.5257, package hours 17, tipping point 19.6 h, creep table, discount table, queue factors, Little's law cases, estimate ratios (median 1.25), ledger totals (134.0), scope log, exact bounds 1-0.05^(1/n), check-cost tables, 12-month cash (closing 10,500), late-payment test (8,000 vs 3,500), concentration, scenarios, product break-even, contractor sums, scorecard totals (380/350/355; 390/410/320 after weight change), subscription audit, 20 exercise answers, prose-embedded figures) | All assertions pass |
| `--check`: each of 28 generated tables appears verbatim in the manuscript | 28 of 28, 0 missing |
| Slips caught by the script during the work | ledger week-1 total (33.5 not 30.0) and shares; check-cost total at 100% checked (29.0 not 27.4); product break-even at 12 net (416 not 415); exercise 13 total (22.5 not 22.0); fixed-vs-hourly tipping point wrongly written as 18.5 h in prose (corrected to 19.6 h); an example with invented effective rates replaced by computed ones; "do it yourself" row showed 6.00 hours saved (now 0.00) |
| Workbook tests `python3 tools/business_workbook_tests.py /tmp/EB002_wbt.md` | 113/113 passed (workbook unchanged) |
| `python3 tools/static_prompt_check.py ebooks/EB002` | 27/27 pass (three ch17 prompts first failed the verification-wording rule and were fixed). Rule-based wording check only; no live model |
| Release manifest regenerated by the build; `sha256sum -c` | 10 files, 0 failures |
| PDF | opens, 134 pages, A5; Sample_Preview.pdf rebuilt from chapters 1-2 |
| EPUB | zip valid, `mimetype` first (`application/epub+zip`), 38 XML parts all well-formed (lxml). **EPUBCheck not run (not available in this sandbox).** |
| DOCX | converts and opens in LibreOffice (text export about 23,000 words). Pandoc cannot embed SVG here (no rsvg-convert): the three diagrams are absent from the DOCX/EPUB build, as in the earlier build |
| ZIP | testzip OK, 13 entries |
| Forbidden-leftover grep (final MD, Prompt Library, PDF text, DOCX text): repo paths, `ebooks/`, `research/`, "pending owner", "blocked", "reviewed by an accountant", "GST-compliant", DPDP, "compliant", "tracking sheet", undefined, TODO, [REDACTED], book IDs | No hits after fixing "EB001" in book.json. One intentional hit: `worksheets/EB002_worksheets.xlsx` (the path inside the buyer's download package) |
| Rendered pages inspected visually (PNG at 70 dpi, viewed) | PDF pages 2, 3, 5, 20, 54, 56, 63, 67, 72, 78, 83, 89, 96, 103, 106, 107, 112, 114, 122, 124, 126, 130. Problem found and fixed: broken words in the 7-column scenario table headers (Chapter 21); headers shortened and a key line added, re-checked by text. Left as is: some tables split across pages with the header repeated; Appendix D forms are mostly blank by design |
| Stranded-heading heuristic (last line of page equals a heading) | None found in the body |

## 6. Claims table

Sources opened this session (WebFetch/WebSearch, accessed 2026-12-08). "Computed" means verified by `eb002_expansion_calcs.py`.

| # | Claim (where) | Source / basis | Verdict | Date |
|---|---|---|---|---|
| 1 | Little's law: average number in a stable system = arrival rate x average time in the system; holds regardless of arrival/service distributions and order, if the system is stationary/ergodic (Ch 13) | https://en.wikipedia.org/wiki/Little%27s_law (secondary source; Little 1961 original not opened) | Verified (secondary) | 2026-12-08 |
| 2 | Single-server queue: utilisation rho = lambda/mu; mean wait in queue = rho/(mu - lambda), i.e. service time x rho/(1 - rho); assumes Poisson arrivals, exponential service, one server, rho < 1 (Ch 13) | https://en.wikipedia.org/wiki/M/M/1_queue (secondary). Book states the assumptions and that real work does not follow them | Verified (secondary), qualified | 2026-12-08 |
| 3 | Rule of three: if no event occurs in n trials the 95% upper bound is about 3/n; exact bound solves (1 - p)^n = 0.05; good for n > 30 (Ch 17, 18) | https://en.wikipedia.org/wiki/Rule_of_three_(statistics) (secondary). Table shows both exact and approximate values; book states independence/random-sample conditions | Verified (secondary), qualified | 2026-12-08 |
| 4 | IF is in the Google Sheets function list (App A); SUMIF, ROUND, MAX, MIN, COUNT, MEDIAN, AVERAGE, SUM, ABS also listed | https://support.google.com/docs/table/25273 | Verified. Excel not checked; text tells the reader to confirm in their own version | 2026-12-08 |
| 5 | Existing: "decision fatigue" (Ch 9) | Search of the literature: a 23-24 lab preregistered replication of ego depletion found a pooled effect near zero (d = 0.04, 95% CI -0.07 to 0.15): Hagger et al. 2016, Perspectives on Psychological Science 11(4); see https://pmc.ncbi.nlm.nih.gov/articles/PMC4987495 (search result summary only, article not fetched) | Claim removed: heading changed to "Reduce the number of decisions", text says it is a calendar observation, not a psychology claim | 2026-12-08 |
| 6 | Existing: admin and planning "usually 30-40%" (Ch 2) | No source | Removed; reader told to measure their own share (Ch 15) | 2026-12-08 |
| 7 | Existing: "fifteen minutes plus checking" (Ch 1) | No source | Rewritten without numbers | 2026-12-08 |
| 8 | Existing: remove a checklist question after twenty clean deliveries (Ch 6) | Rule of three (claim 3): 20 clean checks allow a true rate up to 13.9% | Qualified; text now points to Ch 18 | 2026-12-08 |
| 9 | Existing: "tends to repeat its errors" (Ch 3); "most owners keep" records (Ch 10) | No source | Softened to "may" and "commonly" | 2026-12-08 |
| 10 | Existing: 70% planned share / 30% reserve (Ch 4, App A) | Convention; Ch 13 shows the shape of the problem and says the correct figure comes from the owner's own records | Qualified as a working rule, not a law | 2026-12-08 |
| 11 | Existing: ChatGPT/Anthropic data-use statements (register only, not in book) | Not in book; no vendor data claim anywhere | Absent by design; book says to check vendor terms and record the date | n/a |
| 12 | Existing: adoption statistics of solo businesses | Source register: vendor surveys read or seen but excluded | Absent by design (grep: no statistics) | n/a |
| 13 | Every number in worked examples (all of Ch 13-22, App C) | Computed in the script with asserts | Verified by arithmetic | 2026-12-08 |
| 14 | Contract, refund, AI-disclosure, confidentiality, classification of contractors, tax set-asides (Ch 19, 20, 22) | Deliberately no statute, rate or rule stated; every such passage defers to a qualified professional; the 15% obligations share and the refund method are labelled arithmetic examples, not rates or legal rules | Deferred, not claimed | n/a |
| 15 | Fictional people, businesses, ledger data, error counts, test pass rates (all new chapters) | Labelled fictional/hypothetical; none is a claim about real firms | Fictional | n/a |

Plain conventions used without a source and labelled as conventions: reserve share, goodwill budget of one hour, rounding change prices up to the next 5, three-class data rule, ten-case role test, weight scorecards, months-of-cover target (left to the reader).

## 7. What I could not do, and caveats

- **EPUBCheck** could not be run here; XML well-formedness only. Run EPUBCheck before sale.
- **No professional review.** The new chapters that touch money, contracts, refunds, contractors and AI disclosure (14, 19, 20, 22) should still be read by a qualified professional before any claim of review, which the book must not make. The book states it is AI-assisted and unreviewed.
- **Sources are secondary.** Little's law, the queue formula and the rule of three were verified on Wikipedia pages (opened and read), not on the original papers or a textbook. The ego-depletion replication was checked by search summary only. The existing chapters' conventions (reserve share, three levels of checking) remain unsourced conventions, now labelled as such.
- **No live AI test** of any prompt (27 prompts, all labelled untested; static wording check only).
- **No new diagrams.** The three SVGs are unchanged and are absent from the DOCX/EPUB build (no rsvg-convert), as before.
- **Workbook unchanged**; exercises and templates are plain tables (Appendices C and D). Appendix A text was edited (paths removed, IF note) but its tested figures were not.
- **Appendix D** is about 5 pages of mostly blank forms; even excluding it and Appendix C the book has 114 substantive pages.
- **Queue and check-cost tables are illustrations** with stated assumptions; the check-cost example deliberately shows that "check nothing" is cheapest under one set of fictional inputs. A reader could misread this as advice to skip checks; the chapter says otherwise and gives the second case, but it is worth an editor's eye.
- **Imprint** now reads "Author: Sharayu Gaigole." only; the front matter has a new authorship paragraph. Store listing text, price and release authorisation were not changed. The shared files PORTFOLIO.md, STATUS and QUESTIONS were not touched (PORTFOLIO still shows "56 pp" for EB002; the lead should update it to 134).
- **Old V1 copy** in `ebooks/EB002/final/` was not touched and is stale.
- `OUTLINE.md` in the manuscript folder is internal and is not built into the book.

## 8. Files changed (all under `digital-product-factory/ebooks/EB002/`)

New: `build_eb002.py` and `build_extras_eb002.py` (per-book builder copies), `qa/eb002_expansion_calcs.py`, `qa/eb002_table_tune.py`, `qa/src/*.md` (28 sources), `manuscript/ch13..ch22-*.md`, `manuscript/ap-C-*.md`, `manuscript/ap-D-*.md`, `qa/render/*.png` (inspection renders). Changed: `manuscript/ch01-ch12`, `ap-A`, `references-glossary.md`, `chapter_extras.json` (chapters 13-22, parts IV-V), `book.json` (one sentence), all of `v2/final/*` (rebuilt) and `RELEASE_MANIFEST.sha256`. Stage with `git add -A ebooks/EB002`.
