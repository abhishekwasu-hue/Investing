# EB010 expansion report: 49 pages to 144 pages (136 substantive)

Book: EB010, "AI Implementation Guide for Indian MSMEs" (author Sharayu Gaigole). Working tree only; nothing committed or pushed. Date of work: 3 Dec 2026.
This is an AI-assisted expansion. It is not lawyer-, accountant- or professionally reviewed, and the book must not be described as such.

## 1. Audit (before)

Method (same for before and after): substantive pages = PDF pages minus front cover, back cover, TOC pages, front matter (About this edition, colour key, testing status, copyright) and the References/Glossary pages. No blank pages were found (pdftotext: only the two cover pages have 0 words).

| | Before | After |
|---|---|---|
| PDF pages (pdfinfo, A5 420 x 595.9 pt) | 49 | 144 |
| Excluded: covers | 2 (p1, p49) | 2 (p1, p144) |
| Excluded: TOC | 1 (p2) | 2 (p2-3) |
| Excluded: front matter | 2 (p3-4) | 2 (p4-5) |
| Excluded: references + glossary | 2 (p47-48) | 2 (p142-143) |
| **Substantive pages** | **42** | **136** (pp 6-141) |
| Stricter count (also excluding the 2-page diagram-only appendix, pp 137-138) | 40 | 134 |
| Words in PDF text | 8,634 | 28,643 |
| Prompts in prompt library | 9 | 21 |

Deficit before: 100 - 42 = 58 pages. Result: 136 (strict 134), so the 100-page minimum is met with a margin of 34 pages. The extra margin is not padding: each new chapter is 970 to 1,600 words with tables, worked examples and computed numbers, and the pages are the existing design at 10.2 pt body text with unchanged margins (@page and body font untouched).

## 2. Plan and what was written

Plan: fit the book's promise (implementation in an Indian MSME) with working playbooks that an owner repeats weekly. Existing Parts I to IV are kept unchanged except one short "Where to go next" paragraph in Chapter 10 and one sentence in book.json "about". New Part V "Playbooks" (Chapters 11 to 21) and Part VI "Scenarios and Practice" (Chapters 22 to 24). Every chapter follows the existing conventions (objectives box, "Steps/When/Check" fields, copy-ready prompt boxes marked untested, "Practical example (hypothetical)" box, checklist, common mistakes, takeaways, assignment). Entries were added to chapter_extras.json for 11 to 24.

| Ch | Title | Words | Content |
|---|---|---|---|
| 11 | Where AI Helps and Where It Should Not | 1,485 | Four-question task scoring, written verdict rule, 12 scored tasks (verdicts computed by the rule: 6 pilot, 1 occasional, 5 keep with a person), three check levels |
| 12 | The WhatsApp Quotation-to-Payment Workflow | 1,557 | Nine status codes, steps, templates (English plus Roman-script Hindi draft), computed quote with discount, delivery, advance and balance |
| 13 | Customer Replies in English, Hindi and Marathi | 1,600 | Phrase bank, drafting prompt, number/grouping checks with a generated lakh/crore table, ten-message test with computed pass rate, voice-note caution |
| 14 | UPI Collection and Reconciliation, Worked Through | 1,488 | Ten invoices, eleven credits, classification, gateway fee, bank charge, refund of a duplicate, reconciliation that ties to the paisa |
| 15 | Credit Control and Vendor Follow-Up | 1,406 | Weekly routine, computed ageing table, concentration, reminder ladder, dispute log, payables by week |
| 16 | Document Intake and the Invoice-Data Checklist | 1,442 | Generic field checklist, before-tax plus tax equals total check on five invented documents, sampling example with computed rates and a written widening rule |
| 17 | A Tool Scorecard and Vendor Due Diligence | 1,435 | Weighted scorecard (computed), data-terms gate, weight-sensitivity flip, 18 vendor questions, red flags, decision note |
| 18 | Designing a Pilot | 1,381 | One-page pilot plan, baseline method, 15 plus 15 case worked numbers (means, medians, ranges, corrections per 100), limits of small samples, stop rules |
| 19 | The Rupee Cost and Benefit Worksheet | 1,157 | One-off and monthly costs, benefit, net, payback, half-volume test (turns negative), break-even; links to Chapter 18 numbers |
| 20 | Safe-Use Rules and an Incident One-Pager | 1,500 | Three-light rule, red list, redaction walkthrough, six-step incident plan, five incident scenarios, log template, drill |
| 21 | A Staff Training Plan and Shift Handover Notes | 1,349 | Four-week plan, competency check with a pass rule (computed scoring), role cards, filled handover note, training cost |
| 22 | Scenarios for a Shop and a Wholesaler | 1,112 | Two fictional businesses, each with six-week mini-rollout, measures, what stays human |
| 23 | Scenarios for a Manufacturer and a Service Business | 972 | Two more, plus rates-versus-counts lesson (7.0% versus 5.24%) |
| 24 | Exercises with Answer Keys | 1,522 | Ten exercises (quote, grouping and words, matching, ageing, scorecard, pilot statistics, cost-benefit, sampling, verdicts, judgement), all answers computed |

Total new text: 19,406 words in 14 files.

## 3. Files touched (only ebooks/EB010/** and this report)

- New: `ebooks/EB010/manuscript/ch11-*.md` to `ch24-*.md` (14 files).
- New generator and checks (kept for reproducibility): `ebooks/EB010/qa/expansion_src/` (`h.py` helpers, `gen_a.py` to `gen_e.py` chapter generators with assertions on every computed number, `pilotdata.py`, `gen.py` runner, `prompt_library.py`). The chapters are generated from these scripts so that every table number is computed with Decimal arithmetic and asserted. To regenerate: `cd ebooks/EB010/qa/expansion_src && python3 gen.py`.
- Edited: `chapter_extras.json` (entries 11 to 24, parts V and VI), `book.json` (one sentence in "about"), `manuscript/ch10-the-90-day-rollout.md` (a "Where to go next" paragraph), `build_eb010.py` (PART_CLASS entries for V and VI that reuse the existing emerald and orange colours; a small layout guard appended to this book's copy of the theme, see below), `v2/qa/QA_V2_REPORT.md` (measured-results rows updated).
- Rebuilt: everything under `v2/final/` (PDF, sample, EPUB, DOCX, MD, covers, zip), `v2/_build/`, the prompt library (EB010 only, with the local `prompt_library.py`, because `tools/business_extras.py` loops over all books), and `RELEASE_MANIFEST.sha256`.
- Shared tools were not edited. `tools/render.js`, `tools/publishing_template/theme.css` and `tools/build_business_book.py` are unchanged. The layout guard lives in `build_eb010.py` and is appended to `v2/_build/theme.css` only: keep intro lines with their list or table, keep chapter heading, tag and objectives together, make tables of up to six rows unbreakable, make the chapter tag a block. Body font stays 10.2 pt, page margins stay 18/16/20/16 mm.
- Not rebuilt: `v2/final/EB010_V2_Workbook_Print.pdf` and the workbook (untouched; no workbook change was made).

## 4. Verification

| Check | Result |
|---|---|
| `pdfinfo` | 144 pages, A5 |
| Substantive pages | 136 (strict 134); before 42 |
| Rendered pages looked at (pdftoppm, PNG contact sheets at 80 dpi, plus close checks) | about 60 pages across chapters 11 to 24 and the appendices (contact sheets plus close views); layout problems found and fixed: equal-width table columns (fixed by computed column widths), a seven-column table (merged to five), an eight-column log (merged to five), stranded "Steps:" labels, chapter heading separated from its objectives box, a chapter title split over two pages, single orphan table rows. Final scan: no stranded headings or labels, no page below 100 words except three pages at 87 to 98 words that end a chapter with its takeaway and assignment boxes |
| Fonts and non-Latin text | No Devanagari font is installed. Hindi and Marathi samples are written in Roman script only, so no glyph issue arises; no Devanagari appears in the book |
| `python3 tools/business_workbook_tests.py /tmp/eb010_wbt2.md` | 113/113 passed (workbook unchanged) |
| Importer tests (`tests/test_real_books.py tests/test_factory_adapter.py`, `FACTORY_EBOOKS_DIR` set, PostgreSQL started with `pg_ctlcluster`) | 10 passed (run twice, last after the final rebuild) |
| `sha256sum -c RELEASE_MANIFEST.sha256` | all 10 entries OK |
| Zip integrity | `testzip` None; 13 entries |
| EPUB | Well-formedness only: zip OK, all XML/XHTML/OPF/NCX/SVG entries parse (38 entries, 0 errors). **EPUBCheck could not be run in this sandbox** (no jar available; running a downloaded jar was refused earlier); EPUB validity against the standard is therefore not confirmed |
| DOCX | Built by pandoc; opens as a zip; not opened in Word. Diagrams in DOCX still show the old pandoc warning (rsvg-convert missing), same as before the expansion |
| Text scan of final MD for `GST-compliant`, `DPDP-aligned`, `blocked`, `pending owner`, repo paths (`/home/`, `digital-marketplace`, `ebooks/EB`) | None. The only hit for "reviewed by a lawyer" is the existing disclaimer sentence "It has not been reviewed by a lawyer, accountant or other licensed professional" (required stance). No `:::` or "undefined" in the PDF text |
| Static prompt check | Not re-run. The earlier check covered 9 prompts; the book now has 21 prompts, all marked untested. No prompt has been run against a live AI tool |

### Calculations tested

Every figure in a worked example or answer key is computed in `qa/expansion_src/*.py` with Decimal arithmetic and checked with `assert`. Hand checks on key results: quote total 26,038.25 (11,600.00 + 14,625.00 = 26,225.00; 3% discount 786.75; plus delivery 600.00), advance 10,415.30 plus balance 15,622.95 = 26,038.25; reconciliation: bank closing 1,06,822.00 against books 1,02,100.00, difference 4,722.00 = 5,000.00 + 9,800.00 - 9,800.00 - 160.00 - 118.00; ageing total 1,40,600.00, overdue 1,08,600.00 (77.2%); scorecard totals 375, 350, 385 and (cost-heavy weights) 360, 395, 385; pilot means 15.1 and 9.5 minutes (totals 226 and 142 over 15 quotes), saving 5.6 minutes, 22.4 hours a month at 240 quotes; cost-benefit net 1,402.00 a month, payback 3.21 months, half-volume net -278.00, break-even 13.05 hours; sampling 6 errors in 192 fields (3.1%), 5 of 24 documents (20.8%); exercise answers 17,639.20 / 5,291.76 / 12,347.44, ageing 21,100 / 28,900 / 20,000 / 10,000, pilot 19.0 to 13.0 minutes, net 890.00 and break-even 15.55 hours. One planning mistake caught and corrected during the work: my first guess for the scorecard totals was wrong (computed values replaced it) and an exercise answer claimed a 25% volume drop was the break-even (the computed break-even is a 22.3% fall in hours saved).

## 5. Claims table (anything factual)

| Claim in new text | Status |
|---|---|
| Indian digit grouping (1,00,000 = one lakh = 100,000; crore = 1,00,00,000) and the words column | Arithmetic and convention; generated and asserted by script; no source claimed |
| All rupee amounts, tax percentages (5, 12, 18), gateway fee 2.00%, hourly values, discount 3% and 2%, advance 30% and 40%, delivery charges, bank charge | Invented example inputs, labelled invented or example in the text; none is a statement about any real rate, fee, tax or product. The 18% already appears as an example input in the existing Appendix A |
| Statute sections, tax rates, thresholds, due dates, scheme names or benefits, statistics | None stated. No WebFetch was needed or made; nothing was newly verified. Chapters 15, 16 and 20 explicitly say not to take interest, payment-period, tax or breach-notice rules from the book and to ask an accountant or lawyer |
| DPDP: Chapter 20 refers to Chapter 7 and says what notices are owed "depends on your facts", for a lawyer | Safe wording; no dates, no section numbers. The existing verified Chapter 7 text is unchanged |
| Named software or vendor features | None. WhatsApp is mentioned only as ordinary chat use; the text says to check what your own account offers on the day and read its data terms |
| Roman-script Hindi and Marathi sample phrases (Chapters 12, 13 and 15 templates) | UNVERIFIED. Written by an AI-assisted process; not read by a native speaker. The text says so and requires a reader's approval before use. Regional-language review is an open item |
| "A screenshot is not proof of payment", "move to received only on a bank-record match" | Procedural advice, not a factual claim about any law or system |
| Fictional businesses ("Sample ..." names), outcomes in worked examples | Labelled fictional/hypothetical. Outcomes are narrative illustrations of a method, not results. Scenario figures are labelled planning inputs |
| 2% gateway fee, card settlement net of fee | Invented illustration of the bookkeeping method, not a provider rate |

## 6. What could not be done or is still open

- EPUBCheck was not run (see above). DOCX and EPUB were not opened in Word or a reader.
- No live AI test of any of the 21 prompts. All are marked untested in the book.
- Hindi and Marathi phrases need native review; no Devanagari is used because no Devanagari font is installed here.
- No lawyer or accountant review. The book remains "general educational guidance prepared with AI assistance, not professionally reviewed".
- The static prompt check (`v2/qa/static_prompt_check.md`) was not re-run for the 12 new prompts; the workbook tests do not cover the new in-book tables (no workbook was changed, per instruction).
- A page-by-page look at every one of the 144 pages at full size was not made; contact sheets of all new-content pages plus close views of the table-heavy pages were reviewed. Several chapter-end pages (takeaways and assignment boxes) are only partly filled, which is the inherited design, not added spacing.
- Existing chapters 1 to 10 were not re-audited for new claims in this pass (they carry the earlier AI-review fixes).
