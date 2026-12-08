# EB003 expansion report: 99 pages to 156 pages (148 substantive)

Book: EB003, "100 Practical AI Workflows for Business" (author Sharayu Gaigole). Working tree only; nothing committed or pushed. Date of work: 8 Dec 2026.
This is an AI-assisted expansion. It is not lawyer-, accountant- or professionally reviewed, and the book must not be described as such (the book now says so in its disclaimer and "About this edition").

## 1. Audit (before)

Method (same before and after): substantive pages = PDF pages from the first chapter page to the last page before the page on which the References heading starts. Excluded: front cover, back cover, TOC, front matter (About this edition, colour key, testing status, copyright), the page holding the References heading, and the Glossary. No blank pages (pdftotext: only the two covers have 0 words). A stricter "chapters only" count also excludes all appendices.

| | Before | After |
|---|---|---|
| PDF pages (pdfinfo, A5 420 x 595.92 pt) | 99 | 156 |
| Covers | 2 | 2 |
| TOC and front matter | pp 2-4 | pp 2-4 (chapter 1 starts on p 5 in both) |
| Chapters (stricter count) | 88 (pp 5-92) | 138 (pp 5-142) |
| Appendices (visual guides, A tutorial, B case studies, and new C) | 5 (pp 93-97) | 11 (pp 143-153; p 153 shared with References heading, not counted) |
| **Substantive pages incl. appendices** | **93** (pp 5-97) | **148** (pp 5-152) |
| Words in PDF text | 17,607 | 29,042 |
| Prompts in prompt library | 101 | 105 (static check counts 100 then 104) |

Deficit before: 100 - 93 = 7 pages (12 on the chapters-only count). Result: 148 inclusive, 138 chapters only. The 100-page minimum is met on both counts with margin. Pages: body font 10.2 pt, page margins unchanged (shared theme.css untouched).

Workflow promise audit: the manuscript contains exactly 100 numbered workflows, numbered 1 to 100 without gaps, no duplicate title (checked by script; `gen_a.titles()` asserts 1..100 exactly once). The 100 are distinct tasks (read through the title list). The new chapters add no numbered workflow; "your own cards" in Chapter 17 are explicitly outside the numbered 100, so the title stays true.

## 2. Claims audit of existing text

Existing chapters 1 to 10 hold no statistics, prices, statute numbers or vendor-feature claims (grep for percentages, vendor names, laws). Findings:

| Existing item | Finding | Action |
|---|---|---|
| Subtitle "Tested Recipes for ..." (book.json, cover) | Misleading: no prompt has been run live | Changed to "Recipes for Admin, Sales, ..."; cover rebuilt (subtitle position adjusted so it clears the rule) |
| Disclaimer lacked "AI-assisted / not reviewed by a lawyer, accountant or licensed professional" | Required stance missing | Added to disclaimer, to "About this edition" and to Chapter 14 |
| References: "research/COMPETITOR_SCAN.md" (repo path) and "accessed 28 November" | Repo path in reader text is forbidden | References rewritten: three outside sources with read dates; no repo paths |
| Appendix A: OpenAI "won't train" quote | Re-verified (below) | Read date updated to "29 Nov and again 8 Dec 2026" |
| Front matter: "test-tracking sheet" and "Publishing imprint: pending owner decision" | Both come from the shared builder | Removed in the per-book builder `build_eb003.py`; imprint line is "Author: Sharayu Gaigole." |
| Appendix B and tutorial figures | Labelled hypothetical / invented, tutorial outputs "NOT RUN" | Unchanged |
| Workflow measures such as "24 hours", "30 days", reminder days 1/7/14 and 10% thresholds | Example settings inside prompts and measures, not claims about the world | Unchanged |

## 3. Plan and what was written

Plan, chosen by value: the book is a menu of 100 recipes with no guidance on which to start with, how to test, how to count the cost, how to keep data safe, how it fails, how to maintain it, how to adapt it or how to chain it. New Part V "Selecting, testing and running" (Chapters 11 to 16) and Part VI "Practice" (Chapters 17 to 19), plus Appendix C. Existing chapters 1 to 10 are unchanged. Every chapter uses the book's conventions (objectives, field lists, copy-ready prompt boxes marked untested, "Worked example" box, checklist, common mistakes, takeaways, assignment). Entries were added to chapter_extras.json.

| File | Words | Content |
|---|---:|---|
| ch11-choosing-and-sequencing | 1,055 | Four numbers per workflow, written rule (hours a month, risk = error cost + data tier, waves), ten real workflows from the book scored (computed verdicts: 3 Wave 1, 4 Wave 2, 1 Wave 3, 2 Not now), one-at-a-time sequencing |
| ch12-testing-a-workflow | 1,262 | 20-case test set (10/4/3/3), pass rule and critical failures, worked run of workflow 2 (17/20, 2 critical, not ready), clean-run bound computed (13.9% at 20, 7.2% at 40, 4.9% at 60), comparing two prompt versions with a 2x2 table, test record, a prompt |
| ch13-time-saved-and-cost | 863 | Timing with check included, three workflows with five runs each (2.71 h a month), value, net 20.70 CU, payback 4.35 months, half-volume net 0.35 CU, break-even 1.33 h, one-third volume -6.43 CU |
| ch14-data-hygiene | 1,121 | Three data tiers, never-paste list, tool data-setting check, redaction walkthrough with placeholder table and a regex residual check (hits 1/2/1 before, 0/0/0 after), outputs, account hygiene, a prompt |
| ch15-failure-modes | 1,114 | Ten failure modes with exposed workflow numbers (validated against 1..100) and catches, hidden-instruction (prompt injection) case, planted-error test of the checker (2 of 3 = 66.7%), failure log |
| ch16-running-and-maintaining | 1,008 | Workflow register, drift rule with worked numbers (19 to 16 of 20), review calendar, cost of monthly checks (120 min = 2 h), handover, retirement, change log, a prompt |
| ch17-adapting-and-writing-cards | 1,153 | Ten-field full card, five-part prompt anatomy, weak versus stronger prompt, three adaptations (cleaning service, small shop, consultancy), five-question screen, a prompt |
| ch18-chaining-workflows | 1,054 | Handoff rule, three chains with checks at each arrow (11-12-14-16; 32-55-33-34-39; 48-43-44-79), chain arithmetic (65.6% unchecked, 92.2% with checks, 81.5% with weak checks) |
| ch19-exercises-with-answer-keys | 1,155 | 14 exercises and a computed answer key |
| ap-C-workflow-finder-and-data-tiers | 1,088 | All 100 workflows with a suggested data tier (29 tier 1, 40 tier 2, 31 tier 3) |
| references-glossary | 365 (was 108) | Rewritten references, 7 new glossary terms |

Total new text: about 10,900 words in 10 new files, plus the rewritten references. Appendix C is a reference table (about 5 pages); it is excluded in the chapters-only count.

## 4. Files touched (only ebooks/EB003/** and this report)

- New: `manuscript/ch11-*.md` to `ch19-*.md`, `manuscript/ap-C-*.md`.
- New generators and checks: `qa/expansion_src/` (`h.py`, `gen_a.py`, `gen_b.py`, `gen_c.py`, `gen.py`). The chapters are generated from these scripts so every computed number is asserted. Regenerate: `cd ebooks/EB003/qa/expansion_src && python3 -I gen.py`. `gen.py` also re-renders every pipe table with content-based column widths.
- New builders: `build_eb003.py` (copy of the EB010 builder; no tracking-sheet sentence, no imprint placeholder; PART_CLASS entries V and VI reusing existing colours; a layout guard appended to this book's copy of the theme only, plus `.example{break-inside:auto}` so large worked-example boxes may split instead of leaving gaps), `build_extras_eb003.py` (workbook print PDF and prompt library, EB003 only).
- Edited: `book.json` (subtitle, about, cover bullets, disclaimer, cover subtitle position), `chapter_extras.json` (chapters 11 to 19, parts V and VI), `manuscript/references-glossary.md`, `manuscript/ap-A-tutorial.md` (read date), `v2/qa/QA_V2_REPORT.md` (measured rows).
- Rebuilt: everything under `v2/final/` (PDF, sample, EPUB, DOCX, MD, covers, prompt library, workbook print PDF, zip) and `RELEASE_MANIFEST.sha256`.
- Not touched: `tools/`, `templates/` (workbook unchanged), shared theme. `git status` outside ebooks/EB003 shows only other agents' books.
- Not updated (outside my scope): `ebooks/PORTFOLIO.md` still describes EB003 as "Tested workflow recipes ... 99 pp"; the lead should correct the row.

## 5. Verification

| Check | Result |
|---|---|
| `pdfinfo` | 156 pages, A5 |
| Substantive pages | 148 inclusive (pp 5-152), 138 chapters only (pp 5-142); before 93 and 88 |
| Calculations | All figures in new chapters computed in `qa/expansion_src` with Decimal and `assert`s; script passes. Corrected during work: one assertion value (one-third-volume net is -6.43 CU, not -7.10, from my hand estimate) and one prose claim in Chapter 13 (a with-AI run of 31 minutes equals, not exceeds, the manual mean) |
| Rendered pages viewed (pdftoppm PNG) | Contact sheets of pp 91-156 (all new content) at 50 dpi, plus 80 dpi close views of pp 94, 99, 104, 109, 114, 115 and the front cover. Problems found and fixed: a nine-column table squeezed unreadable (reduced to six columns); equal-width hand-written tables (re-rendered with content-based widths); large gaps from unbreakable worked-example boxes (box allowed to split); cover subtitle overlapping the rule. Remaining, accepted: the Chapter 15 catalogue table breaks after its first row on one page (header repeats on the next); chapter-end pages with takeaway boxes are partly filled (inherited design); I did not view every one of the 156 pages at full size |
| `tools/business_workbook_tests.py` | 113/113 passed (workbook unchanged). One run failed with a LibreOffice recalculation error on another book's file while parallel jobs ran; the immediate rerun passed |
| `tools/static_prompt_check.py ebooks/EB003` | 104 of 104 pass, 0 review (rule-based wording check, not a live test); 4 new prompts (Chapters 12, 14, 16, 17), all marked untested |
| `sha256sum -c RELEASE_MANIFEST.sha256` | 10 of 10 OK (rebuilt after the last change) |
| Zip | testzip OK, 13 entries |
| EPUB | zip valid, mimetype first, 34 XML/XHTML/OPF/NCX/SVG parts parse with 0 errors. **EPUBCheck could not be run in this sandbox**; validity against the standard is not confirmed |
| DOCX | valid zip, text extracted (27,243 words); not opened in Word; diagrams absent from the DOCX (pandoc cannot embed SVG without rsvg-convert), as before |
| Forbidden-leftover grep (PDF text, final MD, prompt library, DOCX text): GST-compliant, DPDP, compliant, blocked, pending owner, repo paths, research/, templates/, tracking sheet, undefined, `:::`, [REDACTED] | None found in reader-facing text. Matches for "competitor" are existing workflow wording; `:::` appears only in the editable Markdown source (Pandoc divs, existing convention) and not in PDF text |
| "Tested" in reader text | Only "tested/re-tested" as ordinary verbs; no claim that recipes are tested |
| Importer tests | Not run (instruction) |

## 6. Claims table

Sources were opened with WebFetch on 8 Dec 2026.

| Claim | Where | Source | Verdict | Date |
|---|---|---|---|---|
| "OpenAI won't train on your workspace's data" (ChatGPT Business) | Appendix A, Chapter 14, References | help.openai.com/en/articles/8792828-chatgpt-business-overview | VERIFIED as a quote. The page also says Business adheres to the Business Terms and the privacy policies on the Enterprise Privacy page. The book says the sentence covers training only and tells readers to read their own plan's page | 8 Dec 2026 (also 29 Nov) |
| Prompt injection is listed by OWASP as LLM01:2025 and "occurs when user prompts alter the LLM's behavior or output in unintended ways" | Chapter 15, References | genai.owasp.org/llmrisk/llm01-prompt-injection/ | VERIFIED (title "LLM01:2025 Prompt Injection", definition sentence). The book paraphrases the definition | 8 Dec 2026 |
| Reorder point = normal consumption during lead time + safety stock | Chapter 19 exercise 9 | en.wikipedia.org/wiki/Reorder_point | VERIFIED (formula quoted by the page). Wikipedia is a secondary source; accepted for a textbook formula | 8 Dec 2026 |
| Failure-rate bound after n clean runs: solve (1 - p) to the power n = 0.05 (13.9% at 20, 9.5% at 30, 7.2% at 40, 4.9% at 60); rule of three 3/n | Chapters 12, 19 | Arithmetic, asserted in script | CALCULATED. Assumes independent cases; the text says a clean run lowers worry and does not prove zero errors | 8 Dec 2026 |
| Chain arithmetic (0.9 to the 4th = 65.6%; 92.2% with checks; 0.92 to the 5th = 65.9%) | Chapters 18, 19 | Arithmetic; the rates are invented and labelled so | CALCULATED, inputs invented | 8 Dec 2026 |
| All CU amounts, hourly value 15 and 18 CU, tool cost 20 and 45 CU, minutes, runs, case counts, pass results, invented messages (names, email, phone, account, address) | Chapters 11 to 19 | None | INVENTED examples, labelled invented or hypothetical; no statement about any real price, tool or result | |
| Data-tier labels for the 100 workflows (Appendix C) | Appendix C | Author's judgement | OPINION, labelled as a suggested starting classification, not a legal classification, not lawyer-reviewed | |
| Statistics, statute numbers, tax rates, prices, vendor feature claims other than the three rows above | New text | None stated | NONE ADDED | |
| "Hindi/Marathi" or regional text | | None | NONE; no Devanagari | |

## 7. What could not be done or is open

- EPUBCheck not run; DOCX and EPUB not opened in Word or a reader.
- No live test of any prompt (105 in the library). All are marked untested. The new test chapters give the reader the method.
- Not every page was viewed at full size (contact sheets plus close views, see section 5).
- No lawyer, accountant or other licensed review. Data-tier labels and the privacy chapter are general guidance only.
- The data-protection chapter states no statute or duty on purpose; the OpenAI data-setting sentence describes training only.
- Existing chapters 1 to 10 were re-read for claims but not rewritten; their prompts are unchanged.
- `ebooks/PORTFOLIO.md` row for EB003 not updated (shared file, outside scope).
