# EB008 expansion report (2026-12-08)

Book: "AI Productivity for Entrepreneurs" (author Sharayu Gaigole). Goal: from 44 PDF pages to at least 100 substantive rendered A5 pages with genuinely new content. This is an AI-written expansion. It is NOT reviewed by a licensed professional (legal, financial, health or otherwise) and must not be described as such. No git write command was run. Only `digital-product-factory/ebooks/EB008/**` and this report were touched. Shared `tools/` and `theme.css` are unchanged (`git diff tools/` empty).

## 1. Audit (before)

| Item | Before |
|---|---|
| PDF pages (V2 Premium_Ebook.pdf) | 44 |
| Covers / TOC / front matter | 2 / 1-2 / 2 |
| Chapters 1-10 + Appendices (visual guides, A, B) | about 38 pages; about 41 substantive |
| Manuscript words | 6,073 (PDF text 7,359) |
| Prompts | 9 |
| Deficit to 100 | about 59 pages |

Existing-text defects found and fixed (reader-facing): Appendix A contained repo paths ("file templates/EB008_time_audit.xlsx", "ebooks/business_workbook_fixture_results_2026-11-29.md") and a test-tracking narration; the References page pointed to "research/COMPETITOR_SCAN.md". All three rewritten. Unsupported generalisations softened: ch1 "Most entrepreneurs..." became "Many"; ch2 "It usually surprises people... often larger than expected" replaced by a neutral statement; ch5 "Each switch costs attention" became "Many people find..." with a pointer to Chapter 18 (test it on your own week); ch9 and ch10 now say the 30-day period and the 80% exit check are suggested values, not research findings. The shared builder's imprint placeholder and tracking-sheet sentence are gone (per-book copy). The disclaimer now says: written with AI assistance, not legal, financial, health or other professional advice, not reviewed by a licensed professional.

## 2. Plan and what was written

New Part V "Working Systems" (chapters 11-20) and Part VI "Practice" (chapters 21-22), plus Appendix C. Existing chapters keep their numbers, so no cross-reference renumbering. All new chapters use the existing conventions (objectives, prompt boxes marked untested, "Hypothetical example", checklist, common mistakes, takeaways, assignment), one fictional name per example, and no statistics or vendor claims.

| Ch | Title | Words | Content |
|---|---|---:|---|
| 11 | Weekly Planning with a Capacity Budget | 1,165 | Capacity budget (40 h scheduled, 20.8 h plannable), estimate ratio from own record (20.5/15 = 1.37), commit/defer fit, raw-estimate trap (6.6 h or 31.7% overcommitment) |
| 12 | Prioritisation Frameworks with Worked Scoring | 1,407 | V/U/R/E scoring, 9 tasks under two weight sets (5 of 9 change rank; top 3 differ by one), misuse cases, not-doing list |
| 13 | Meetings, Agendas, Minutes and Follow-Up | 1,257 | Meeting-or-message test, agenda, minutes with raw-notes-to-actions example, person-hours per decision (41.0 h, 14 decisions, 2.9 avg), recording caution |
| 14 | Inbox, Email and Document Triage | 1,240 | Queue arithmetic (55 arrive, 40 handled, backlog 75; five scenarios), reply templates, document triage table, naming pattern, safe summaries |
| 15 | The Decision Journal | 1,117 | Entry fields, pre-mortem, decision vs outcome grid, calibration of 20 entries (75% hit rate, 90% band 3 of 4, score 0.187 vs 0.250 reference), small-sample warning |
| 16 | Research and Reading with Verification Habits | 1,363 | Question/use/stopping rule, source ladder, claim log, base/period/count questions with computed percentage examples, AI limits, reading-queue arithmetic (286 pages, 14.3 h to 9.0 h) |
| 17 | Delegation and Handover Templates | 1,327 | Seven-line brief, four authority levels, cost of delegating (net -19 then +26 per run; break-even 28.71), procedure template, handover note, coverage 14/18 = 77.8% |
| 18 | Focus-Time Budgeting | 1,105 | Appendix A week to target minutes and blocks (2,670 min; 15 blocks), switch tally (62 to 42, -32.3%), caution on causation and wellbeing |
| 19 | Review Rituals and a Scorecard | 1,095 | 10-minute shutdown and 45-minute weekly review (minutes asserted to sum), quarterly questions, four-measure scorecard over four months, measure-as-goal trap, rest |
| 20 | Prompt Recipes and Safe-Data Rules | 1,991 | Green/amber/red data classes, five-part anatomy, 10 recipes each with Verify and Limit, test method, computed test record |
| 21 | Four Fictional Founders, Worked Through | 1,198 | Audit saving 3.98 h/week; meeting time -30%; claim log 9/14 confirmed; a failed first attempt (52% then 85% triage) |
| 22 | Exercises with Answer Keys | 1,896 | 20 exercises, all answers computed (includes data-class and AI-summary judgement exercises) |
| App C | Plain Templates | 405 | 11 blank tables (capacity, scoring, agenda/minutes, inbox, decision journal, claim log, brief, handover, reviews, scorecard, prompt test record) |
| Glossary | +9 terms, re-sorted | | |

Manuscript total 6,073 to 23,286 words (+17,200). Prompts 9 to 29 (Prompt Library regenerated with the per-book copy of the extras script).

## 3. Files

New: `ebooks/EB008/manuscript/ch11-*.md` to `ch22-*.md`, `ap-C-templates.md`; `build_eb008.py` and `build_extras_eb008.py` (per-book copies, based on the EB010 and EB006 copies; no imprint placeholder, no tracking-sheet sentence, PART_CLASS for V and VI, the EB010 layout guard appended to this book's `v2/_build/theme.css` only); `qa/eb008_expansion_calcs.py` plus `qa/gen/h.py` and `qa/gen/ch11.py`-`ch22.py` (the chapters are generated from these; every number is Decimal arithmetic with `assert`; regenerate with `python3 -I qa/eb008_expansion_calcs.py` from `ebooks/EB008`).
Edited: `book.json`, `chapter_extras.json` (entries 11-22, parts V and VI), `manuscript/ch01,02,05,09,10`, `ap-A-tutorial.md`, `references-glossary.md`, `v2/qa/QA_V2_REPORT.md` (measured rows), `v2/qa/static_prompt_check.md` (regenerated).
Rebuilt: everything in `v2/final/` (PDF, sample, EPUB, DOCX, MD, covers, zip, workbook print PDF, prompt library), `RELEASE_MANIFEST.sha256`. Workbook and `templates/` unchanged.

## 4. Page-count method and result

Method: `pdfinfo` pages, then `pdftotext -layout` per page. Excluded: both covers (p1, p134), TOC (pp. 2-3), front matter (pp. 4-5), References and Glossary (p131 heading onward). Strict count = chapters only (pp. 6-121, ends before the visual-guides appendix); inclusive count adds appendices.

| Measure | Before | After |
|---|---:|---:|
| PDF pages (A5, 420 x 595.92 pt) | 44 | **134** |
| **Substantive, chapters only (pp. 6-121)** | about 33 | **116** |
| Substantive incl. appendices (pp. 6-130, p131 shared with References) | about 41 | **125** |
| Chapter pages with fewer than 100 words | | 5 of 116 (chapter-end box pages, 71 to 98 words) |

Requirement (at least 100): met, 116 on the strict count (111 of those pages hold 100 or more words). Without Appendix C (about 5.5 pages of blank forms) the figure is still 116. Typography unchanged: `git diff tools/` empty, theme.css body 10.2 pt, A5 margins unchanged; the layout guard only keeps lead-ins with their tables/lists. Growth comes from content, not spacing. Honest caveat: several pages show white space at the foot where a table is kept whole on the next page (for example the opening page of ch12); this is the inherited design plus the guard, and I did not remove it.

## 5. Verification

| Check | Result |
|---|---|
| `qa/eb008_expansion_calcs.py` (python3 -I) | all assertions pass (capacity budget, ratio 1.37, fit, scores, meeting hours, queue scenarios, calibration, reading queue, delegation net and break-even, budget minutes, switch tallies, scorecard rates, test record, 20 answers) |
| Arithmetic slips caught by the asserts during the work | ch12 hand value 4.0 vs my first guess 5.2; ch12 data first gave no rank change (data changed so the sensitivity text is true and generated from results); ch13 first data gave a tie for the "worst" meeting (data changed); ch15 score 0.1865 rounds to 0.187 not 0.176; ch21 3.975 h = 3.98 not 3.97 |
| Prose slips caught by reading | ch11 invented "21.6 h" figure removed; ch13 "level with the catch-up" error; ch16 "-5%... 4 in 80" nonsense replaced with 40 to 38 / 5% of 4,000; ch18 "0 minute" sentence; ch15 over-claim about why pre-mortems work removed |
| `python3 tools/business_workbook_tests.py /tmp/EB008_wbt.md` | 113/113 passed (workbook unchanged) |
| `python3 tools/static_prompt_check.py ebooks/EB008` | 29 prompts, 29 pass, 0 review (rule-based wording check only; no live model). Three recipe prompts first failed (word "better", missing verification words) and were reworded |
| Release manifest | `sha256sum -c RELEASE_MANIFEST.sha256`: 10 of 10 OK |
| ZIP | testzip None, 13 entries |
| EPUB | mimetype `application/epub+zip` first; 37 XML/XHTML/OPF/NCX/SVG parts all well-formed. **EPUBCheck not run (not available in this sandbox).** The earlier QA report line "EPUBCheck 5.4.0 0 errors" refers to the 44-page edition and was replaced |
| DOCX | opens as a zip and converts to text (24,103 words). Pandoc cannot embed the three SVG diagrams (rsvg-convert missing), as before; diagrams are absent from the DOCX only |
| Forbidden-leftover grep (final MD, prompt library, PDF text, DOCX text): repo paths, "pending owner", "blocked", tracking sheet, compliance claims, `[REDACTED]`, `undefined`, stray `:::` in PDF | none. Only benign hits: "this publication" in the copyright line, "before publication" in an existing chapter-8 checklist, and the sentence "the book has not been reviewed by a lawyer" (the required disclaimer, negated) |
| Rendered pages viewed (PNG contact sheets at 60 dpi plus two at 90 dpi) | 29 pages: 11, 45-52, 61-63, 64, 69, 71, 75, 77, 83, 85, 91, 94, 99, 103, 107, 111, 114, 116, 118-119, 125-126, 128, 130. Layout looked correct: tables fit A5 width, no broken words, prompt boxes legible, chapter headings kept with objectives. Not viewed at full size: the remaining pages |
| Importer tests | NOT run, per instruction |

## 6. Claims table

Default for new content was: no statistics, research findings, vendor features or prices. Business figures are invented and labelled. Sources opened this session (access date 2026-12-08):

| # | Claim | Where | Source | Verdict |
|---|---|---|---|---|
| 1 | Generative AI can produce "confidently stated but erroneous or false content (known colloquially as hallucinations or fabrications)", called confabulation, a recognised risk | ch16, glossary, References | NIST AI 600-1, July 2024, https://doi.org/10.6028/NIST.AI.600-1 (PDF downloaded; text read; definition item 2 in the risk list). The NIST landing page alone did not contain the word, so the PDF was used | VERIFIED |
| 2 | SUM, IF, SUMPRODUCT, ROUND, AVERAGE, MEDIAN, COUNTIF, ABS, MAX, MIN are Google Sheets functions | App A functions line, References | https://support.google.com/docs/table/25273 (fetched; all ten listed with descriptions). This also closes the old register's "SUM not confirmed" gap | VERIFIED (Excel and Sheets still not run on the worksheet) |
| 3 | Switching tasks slows work ("many people find") | ch5, ch18 | No source opened. Wording is "many people find" and the reader is told to test it on their own tally. No finding or number is asserted | QUALIFIED, not verified |
| 4 | Time audits show a gap between believed and logged time | ch2 | Old claim removed; new wording says only your log can tell | REMOVED/QUALIFIED |
| 5 | 80% triage mark, 30-day skill period, 20% buffer, 45-minute review, 10-minute shutdown, 90-minute blocks, "five runs" test | ch9, 10, 11, 18, 19, 20 | Method choices, each labelled suggested or a starting value; no research cited | CONVENTION, labelled |
| 6 | Pre-mortem, decision journal, calibration score (mean of squared difference between stated chance and outcome; 0.250 for always 50%) | ch15 | Definition and arithmetic checked by script (0.1865 and 0.25). No claim about effectiveness is made; the earlier "works because..." sentence was removed | ARITHMETIC verified; no efficacy claim |
| 7 | Recording and data-protection rules vary; ask a qualified professional; read the tool's current terms | ch13, 14, 20 | No jurisdiction or statute stated, no vendor setting claimed | DEFERRED, safe wording |
| 8 | Retention periods depend on the record and the place | ch14 | No period stated | DEFERRED |
| 9 | Employment/contractor rules differ by place | ch17 | No rule stated | DEFERRED |
| 10 | Percent change, percentage points, relative vs absolute | ch16, 22 | Arithmetic, asserted | VERIFIED by calculation |
| 11 | Founders, businesses and all outcomes in ch11-22 | all | Invented, each labelled fictional or hypothetical | FICTIONAL |

Existing hypothetical examples in ch1-10 (for example the florist's 83 items, Elif's 67 items) were left; they are labelled hypothetical. The old FACT_CHECK_REGISTER_2026-11-29.md (incomplete) was not edited; its UNVERIFIED rows 11, 13-17 now correspond to hypothetical figures or labelled suggestions.

## 7. What I could not do

- EPUBCheck could not be run (no jar). XML well-formedness only. DOCX not opened in Word. Diagrams missing from DOCX (rsvg-convert).
- No live AI test of any of the 29 prompts; all marked untested; static wording check only.
- Only two primary sources were opened (NIST AI 600-1, Google Sheets function list). The task-switching and attention research was deliberately not cited rather than half-verified.
- No professional review. Chapters 13 (recording), 14 (retention, summaries), 17 (delegating to people), 18 and 19 (wellbeing wording) touch legal or wellbeing topics; they defer to professionals and say the book is AI-assisted and unreviewed. A human reader should still check that tone.
- Not every page was viewed at full size (29 viewed). Workbook, tested worksheet and Appendix A calculations untouched. No new diagrams (shared tool; tables used). The three existing SVG diagrams are unchanged.
- Importer/marketplace tests were not run (instructed). `ebooks/PORTFOLIO.md` and shared status files were not edited; its EB008 row still says 44 pp and needs the lead's update to 134 pp (116 strict substantive).
- Chapter-end pages are partly filled (inherited design). If a tighter book is wanted, Chapter 21 and Appendix C are the least essential; neither is padding.
