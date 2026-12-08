# EB009 expansion report (8 Dec 2026)

Book: EB009 "AI Business Automation Without Coding" (author Sharayu Gaigole). Goal: from 47 PDF pages to at least 100 substantive rendered A5 pages with genuinely new content. This is an AI-assisted expansion. It is NOT a security-specialist, lawyer or other professional review and the book must not be described as one. Working tree only; nothing committed or pushed. Only `digital-product-factory/ebooks/EB009/**` and this report were touched. Shared `tools/` untouched (per-book builder copy `ebooks/EB009/build_eb009.py`). Marketplace importer tests were not run (per instruction).

## 1. Audit (before)

| Item | Before |
|---|---|
| PDF pages (A5 420 x 595.9 pt) | 47 |
| Covers | 2 |
| TOC and front matter | pp. 2-5 (about 4 pages) |
| Substantive (about 47 - 2 - 4 - 2 references/glossary) | about 39 (chapters 1-10: pp. 6-43 = 38) |
| Manuscript words | 6,596 |
| Prompts | 9 |
| Deficit to 100 | about 61 pages |

Audit of existing text: chapters 1-10, Appendix A/B contain procedural advice and hypothetical examples, no statistics and no platform feature claims. Reader-facing leftovers found and fixed: references text pointed at an internal research file path; Appendix A mentioned a template file path and an internal results file path, and said "no automation exists in this environment" (reworded to "none was built for this book"); Appendix A and the QA notes said Google's MAX and SUM were unconfirmed (now confirmed, see claims table). Honest stance kept: no live automation or AI prompt was run; prompts remain labelled "untested in this environment".

## 2. Plan and what was written

One fictional thread (invented small businesses, Rs figures) with every number computed by script. Existing chapters 1-10 kept; one "Where to go next" paragraph added to chapter 10. New Part V "design tools" (11-14), Part VI "operate and control" (15-20), Part VII "practice" (21-22), plus Appendix C templates. Entries added to `chapter_extras.json`; `book.json` about and disclaimer extended (AI-assisted, not professionally reviewed, not advice).

| File | Words | Content (all figures computed and asserted) |
|---|---:|---|
| ch11 Choosing What to Automate | 1,520 | five-score method plus gate, 10 processes scored (3 Build now, 4 Later, 1 Fix first, 2 Keep with a person), worked row checks, rule-fragility discussion |
| ch12 Mapping the Process | 1,278 | as-is and to-be step tables, touch 25 vs wait 1,055 min, cycle 1,080, reply time 358 vs 308, 72 h/month before checking |
| ch13 Trigger and Action Patterns | 1,688 | pattern table, polling-delay arithmetic, key and duplicate path (12 arrivals, 8 rows, 4 duplicates), first-match-wins routing of 6 enquiries, batching |
| ch14 Validation Rules in Practice | 1,315 | rule catalogue, 12 records validated by code (3 accepted, 9 rejected, 10 rule hits), 6 invoices cross-field check |
| ch15 Errors, Retries and Alerts | 1,542 | error kinds table, backoff schedule (25 min capped, 31 uncapped, jitter 20-30), alert threshold from 20 days of counts, heartbeat, incident timeline (3 h 25 min, 37 = 33 + 4) |
| ch16 Writing and Running a Test Plan | 1,649 | 16-case plan, 13/3 first run, defect log, 40-example AI-step count table (30 correct, 4 review, 6 confident wrong), zero-failure upper bounds (13.9%, 9.5%, 5.8%, 3.0%) |
| ch17 Permissions, Secrets and Data Hygiene | 1,343 | AI-assisted not-security-advice notice, least privilege, connection register with computed idle days (182, 108, 82), never-put-where table, leaver steps |
| ch18 Rollback, Kill Switches and Logs | 1,333 | five stop methods, rollback drill mean 9.7 min, 11 runs in a 3 h 40 min bad-version window, change log and run log that add up |
| ch19 Monitoring and the Weekly Review | 1,449 | weekly numbers and limits, 4-week logs (23.3% / 3.3% in week 3), aggregate 12.2% vs 8.4% without week 3, oldest-exception ages, 20-minute routine, two-week rule |
| ch20 Cost, Time Saved and Payback | 1,367 | cost at 20/40/60/120 runs a day (Rs 1,500 to 8,348), net Rs 10,650, payback 0.34 month, break-even 85 runs and 1.16 min, sensitivity (Rs -350 at 1 min) |
| ch21 Four Worked Designs | 1,371 | four condensed design cards, portfolio units 5,360 and Rs 4,188, 2,740 manual minutes |
| ch22 Exercises with Answer Keys | 1,261 | 12 exercises (10 numeric, 2 judgement), all answers computed |
| ap-C Templates | 527 | design card and incident forms, column lists for plan, logs, register, weekly line |
| References and glossary | +about 200 | five sources with access date, 10 new terms |
| **New total** | **about 17,650** (manuscript 6,596 to 24,540 words incl. edits) | |

Generators with asserts: `ebooks/EB009/qa/expansion_src/` (`gen_a.py` to `gen_d.py`, `h.py`, `gen.py`, `prompt_library.py`). Regenerate: `cd ebooks/EB009/qa/expansion_src && python3 -I gen.py`. Rebuild: `python3 ebooks/EB009/build_eb009.py ebooks/EB009 all` from the factory root.

## 3. Page-count method and result

Method: `pdfinfo` pages, then per-page `pdftotext` and heading classification. Excluded: covers (p1, p134), TOC (pp2-3), front matter (pp4-5), References and Glossary (pp131 lower half to 133), blank pages (none; only covers have 0 words), companion files.

| Measure | Before | After |
|---|---:|---:|
| PDF pages | 47 | **134** |
| Chapters 1-22 only (pp. 6-123) | 38 | **118** |
| Plus appendices A, B, C (about 7 pages, diagram appendix excluded) | | about 125 |
| Words in PDF text | 7,924 | 25,786 |

Requirement of at least 100: met on the strict chapters-only count (118, margin 18). Typography unchanged: per-book theme copy only appends a layout guard (keep lead-ins with tables, keep heading with objectives, short tables unbreakable); body 10.2 pt and margins untouched. Pages under 100 words: only chapter-end "common mistakes" pages (67-92 words, inherited design) and the closing-note page.

## 4. Verification

| Check | Result |
|---|---|
| Calculation scripts (`python3 -I gen.py`, asserts on every table number and spot check) | All pass. Mistakes caught by asserts: accepted count 4 vs actual 3 (and rejected 9, rule hits 10); alert-day counts (18 and 9, not 17 and 8); mean daily exceptions 3.9 not 4.0; INV-5 total altered so a mismatch exists; "Build now" count 5 at threshold 30 (line moved to 33 to meet my own "two or three at once" rule) |
| `python3 tools/business_workbook_tests.py /tmp/EB009_wbt.md` | 113/113 (workbook unchanged) |
| `python3 tools/static_prompt_check.py ebooks/EB009` | 20 prompts, 20 pass, 0 review (rule-based wording check only, no live model) |
| `sha256sum -c RELEASE_MANIFEST.sha256` (v2/final) | 10 of 10 OK |
| ZIP | testzip None, 13 entries |
| EPUB | zip valid, mimetype first, 37 XML parts all well-formed. **EPUBCheck not run (not available in this sandbox).** |
| DOCX | built by pandoc; not opened in Word. Diagrams missing in DOCX (rsvg-convert absent), as before |
| Forbidden leftovers (PDF text, final MD, prompt library, DOCX): `pending`, `blocked`, repo paths, `research/`, `templates/`, tracking sheet, "compliant", "aligned", "undefined", ":::" in PDF | none. Imprint line is "Author: Sharayu Gaigole." only. The ":::" in the shipped Manuscript.md are standard fenced-div markers, same as other books |
| Rendered pages viewed (pdftoppm 90 dpi, contact sheets) | about 30 pages: 44-47 (ch11), 52, 57-61, 66-67, 73, 78-79, 85-86, 91, 93-95, 99-100, 105-106, 111, 115, 119-120, 128-131. Problems found and fixed: broken words in narrow columns (connection register, change log, run log, weekly tables, Appendix C 7-13 column blank grids) fixed by dropping/merging columns and replacing blank grids with column lists. Left as is: some half-empty pages before unbreakable tables (e.g. p52, p85, p94) |
| Fonts | no Devanagari used; none installed |

## 5. Claims table (sources opened 8 Dec 2026 with WebFetch)

| Claim in book | Source URL | Verdict |
|---|---|---|
| HTTP 429 means too many requests in a given time; a Retry-After header may indicate how long to wait | https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/429 | Verified (quoted) |
| Idempotent: effect of one request equals the effect of several identical requests | https://developer.mozilla.org/en-US/docs/Glossary/Idempotent | Verified (quoted; book attributes it to HTTP methods) |
| Retries are "selfish", can worsen overload; limit attempts, exponential backoff with cap, jitter; side-effect APIs not safe to retry unless idempotent | https://aws.amazon.com/builders-library/timeouts-retries-and-backoff-with-jitter/ (redirects to builder.aws.com copy, read there) | Verified, paraphrased/quoted |
| Least privilege "Enforce the principle of least privilege across all secrets infrastructure"; do not hard-code secrets; rotation triggered immediately on suspected compromise | https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html | Verified for the quoted sentences. The hard-coding point is stated generally in the book; the page's exact words concern container ENV/ARG, so the book says only that secrets should not be hard-coded where they can leak. The rotation quote is from the section on automated rotation and the book says so |
| Google Sheets function list contains IF, MAX, SUM, COUNT, MIN, INT, OR, COUNTIF | https://support.google.com/docs/table/25273 | Verified; closes the earlier "MAX and SUM unconfirmed" gap (Appendix A updated) |
| Delay of a checking trigger is 0 to N minutes, mean N/2 | none needed | Arithmetic about an interval; text says to read the tool's real interval |
| Zero errors in n cases allows a true error rate up to 1 - 0.05^(1/n) at 95% | none needed | Computed; stated with independence and representativeness caveats; "3/n" given as the common approximation |
| No tool, plan, price, limit, retry setting, data practice or screen is claimed | | Plan figures (Rs 1,500, 2,000 units, Rs 0.80) are labelled invented; text tells the reader to read the vendor page and date it |
| Fictional businesses, outcomes, incidents, drill times, test results | | Labelled invented or hypothetical; none is a result of a live test |
| Security and data-protection stance | | Chapter 17 opens with an AI-assisted, not professionally reviewed, not advice notice; no prompt asks for unredacted data; all new prompts open with a safe-data line |

## 6. What could not be done or remains open

- EPUBCheck not run; DOCX/EPUB not opened in a reader.
- No live test of any automation tool or AI prompt (20 prompts, all labelled untested; static wording check only). The test plans in chapters 16, 21 and 22 are illustrations, not records of runs.
- No security, legal or data-protection professional reviewed Chapter 17; the book says so. Breach-notification and data-protection duties are not stated.
- OWASP is a developer-oriented guide; its use for small-business wording is an adaptation, hedged in the text.
- Existing tutorial and V1 chapters were not re-audited beyond the fixes listed; the FACT_CHECK_REGISTER of 29 Nov was not rewritten (this report is the 8 Dec claims record).
- Not done: page-by-page view of all 134 pages (about 30 viewed); new diagrams (shared tool); workbook changes (none; tests unchanged); `ebooks/PORTFOLIO.md` row (shared, not edited; it still says 47 pp and should now say 134).
- `V2_Workbook_Print.pdf` and workbook untouched.
