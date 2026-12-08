# EB004 expansion report (2026-12-08)

Book: "AI Marketing Playbook" (author Sharayu Gaigole). Goal: from 50 PDF pages to at least 100 substantive rendered A5 pages with genuinely new content. This is an AI-written expansion. It is NOT a lawyer, marketer or other professional review and must not be described as one. No git write command was run. Only `digital-product-factory/ebooks/EB004/**` and this report were touched; `git diff tools/` is empty. The marketplace importer tests were not run (as instructed).

## 1. Audit (before)

| Item | Before |
|---|---|
| PDF pages (V2 Premium_Ebook.pdf from git HEAD, A5 420 x 595.9 pt) | 50 |
| Covers | 2 (pp. 1, 50) |
| TOC and front matter | pp. 2-4 |
| Chapters 1-10 | pp. 5-43 = 39 |
| Appendices (visual guides, A, B) | pp. 44-48 = 5 |
| References and Glossary | p. 49 |
| **Substantive (pp. 5-48, appendices included)** | **44** (chapters only 39) |
| Deficit to 100 | 56 (61 on the chapters-only count) |
| Words (manuscript) | 6,754 |

Existing-text problems found and fixed: two wrong chapter cross-references (ch 4 pointed to "Chapter 8" for measurement, ch 5 to "Chapter 7" for paid tests); Appendix A contained internal text (a `templates/` path, an `ebooks/business_workbook_fixture_results...` repo path, "verified/unverified on Google's function list", "in this review"); References pointed to `research/COMPETITOR_SCAN.md`; the shared builder front matter held the imprint placeholder and tracking-sheet sentence (removed in the per-book builder); the disclaimer lacked "AI-assisted, not reviewed by a lawyer or other licensed professional"; several unsupported general statements (below).

## 2. Plan (as executed)

Principle: add what a small-business owner needs and what the book's promise covers; one fictional running business (Fernbank Print Studio) so numbers tie across chapters; every number computed; no statistics or benchmarks; platform and legal statements limited to pages actually opened. Chapters 1-10 kept in place (no renumbering); new Part V "Playbooks" (11-19) and Part VI "Practice" (20-21).

| Ch | Title | Words | Content |
|---|---|---:|---|
| 11 | Audience Work That Changes Decisions | 1,399 | facts / inferences / assumptions; 20 questions counted; weighted audience score (41 vs 31 vs 31) and weight-sensitivity (tie at margin weight 8); interview script; objection map |
| 12 | The Content Calendar and Capacity Plan | 1,493 | per-step hour tables, 4.8 production hours after 20% reserve; four plans all over budget (7.75, 7.50, 9.25, 6.25); fits; alternating 4-week calendar; batching arithmetic; backlog rule |
| 13 | Funnel Arithmetic and the Cost of an Enquiry | 1,661 | workbook data extended: weekly step rates; **both** the average of weekly rates (5.02/5.50%, tested workbook) and pooled rate (5.03/5.51%) per reviewer decision Q22; step rates; cost, contribution (81), break-even (4 and 6 accepted quotes) |
| 14 | Experiments, Noise and Sample Size | 1,610 | A/A simulation (seeded), exact sample-size table with rule of thumb, affordability (cap buys 1.5% of needed volume), moving the test to a higher-rate step, Fisher exact on 6/30 vs 11/30 (p 0.25), power checked by simulation |
| 15 | The Email and Messaging Playbook | 1,860 | consent log, welcome sequence, click-based measures, list growth model, segments, 180-day clean-up, messaging routine; not-advice box |
| 16 | Search Pages, Social Posts and Briefs | 1,327 | question-page pattern, 8-field brief, titles/descriptions, six-part social post, weekly routine, AI-content policy |
| 17 | Testimonials, Endorsements and Disclosures | 1,536 | permission workflow and message, partner/affiliate brief, disclosure wording, A/B/C claim risk table; not-advice box |
| 18 | Approval Workflows and Risk Tiers | 1,523 | roles, tier lead times (2/4/9 days), approval log, register audit (32 of 35 = 91.4%), wrong-claim incident steps, data classes for AI tools |
| 19 | A Brand Voice Toolkit | 1,336 | filled voice card, before/after edits, tone by channel, counted drift review, replies, languages |
| 20 | A Worked 90-Day Cycle | 1,775 | full 12-week fictional cycle: rules first, weekly log, cadence by phase (93.8% in phases 2-3), reply test (unclear), keep decision, cost (840) and contribution (4,374), decision note |
| 21 | Exercises with Answer Keys | 1,350 | 11 exercises, all answers computed |
| App C | Ready-to-Copy Templates | 775 | 10 plain tables (brief, register row, consent log, test card, weekly log, capacity sheet, approval log, voice card, decision note, incident note) |
| Glossary / References | | 489 | 12 new terms; References now lists the six sources read |

Edited existing: ch 2, 4, 5, 6, 7, 8, 9, 10 (cross-reference fixes, "going deeper" pointers, softened claims, ch 10 "Where to go next"); Appendix A (internal text removed, honest limits, both rates cross-referenced); `book.json` (about, disclaimer with AI-assisted/not-reviewed/not-advice wording); `chapter_extras.json` (entries 11-21, parts V and VI).

Word totals: manuscript 6,754 to about 25,000 (new chapters, appendix and glossary about 18,100 words).

## 3. Files (only ebooks/EB004/**)

- New builders (per-book copies, shared tools untouched): `build_eb004.py` (copy of EB010's builder: no imprint placeholder and no tracking-sheet sentence; front matter says "Author: Sharayu Gaigole." only; layout guard appended to this book's theme copy only; body font 10.2pt and margins unchanged), `build_extras_eb004.py` (workbook print PDF and prompt library).
- New computation and generation: `qa/expansion_src/calcs.py` (all numbers with asserts), `gen.py` (renders `tpl/*.md` with `{{key}}` placeholders from the script; `--check` verifies manuscript equals template plus computed values), `qa/eb004_table_tune.py` (column widths).
- New manuscript: `ch11`-`ch21`, `ap-C-templates.md`. Templates for ch 11-21 are in `qa/expansion_src/tpl/`; the manuscript chapters 11-21 are generated, so edit the templates and re-run `gen.py`.
- Rebuilt: everything in `v2/final/`, `v2/_build/`, `RELEASE_MANIFEST.sha256`, `v2/qa/QA_V2_REPORT.md`, `v2/qa/static_prompt_check.md`. Old Ap A/B/C unchanged except as listed.

## 4. Page-count method and result

Method: `pdfinfo` pages; `pdftotext -layout` per page. Excluded: both covers, TOC and front matter (pp. 2-5; p. 5 carries the copyright text and only the heading of chapter 1, so chapter 1 is counted from p. 6), the References heading page (p. 136, shared with the end of Appendix C) and the Glossary. No page is blank (only the two covers have under 5 words); shortest body pages 74 to 96 words (chapter-end boxes).

| Measure | Before | After |
|---|---:|---:|
| PDF pages | 50 | **139** |
| Chapters (all, pp. 6-125) | 39 | **120** |
| Appendices (visual guides, A, B, C: pp. 126-135) | 5 | 10 |
| **Substantive incl. appendices (pp. 6-135)** | **44** | **130** |
| Strict: chapters only | 39 | **120** |

Requirement (at least 100) met on both counts. Appendix C is about 5 pages of mostly blank forms; excluding it and the visual guides, the book is still 120 chapter pages plus 3 pages of Appendices A and B. Typography: no CSS or build setting for body text changed (10.2pt, A5 margins as in the shared theme); growth comes from content, not spacing. The layout guard (keep intro lines with their table, no heading orphans) only prevents breaks.

## 5. Verification

| Check | Result |
|---|---|
| `python3 -I qa/expansion_src/calcs.py` | all assertions pass (workbook figures F12/F13/F14 reproduced: 5.02, 5.50, 0.48; pooled 5.03, 5.51, 0.47; sample-size table vs exact normal quantiles; simulations seeded; Fisher exact by combinatorics; 11 exercise answers) |
| `gen.py --check` | 11 of 11 chapters equal template plus computed values; no unresolved placeholders; every computed table is used |
| Arithmetic slips caught by the asserts during writing | quotes weeks 5-8 are 40 not 39 (stage rates 40.8% and 45.0%); sd of weekly rates 0.30 not 0.34; plan C hours 9.25; sample size 95 not 189 at 40%+50%; 31,231 not 31,230; first-draft reply-test counts changed because accepted-per-enquiry (18.4%) did not match the 30% first assumed; Exercise 7 list 532/564/596 (draft had 533/565/597); Exercise 4 wording; the phrase "lowest week in the second half above highest in the first" replaced an unclear first draft |
| Workbook tests `python3 tools/business_workbook_tests.py /tmp/EB004_wbt.md` | **113/113 passed** (workbook unchanged) |
| `python3 tools/static_prompt_check.py ebooks/EB004` | **18/18 pass** (rule-based only; no live model) |
| Release manifest | regenerated by the zip step; `sha256sum -c` 10 of 10 OK; zip testzip OK, 13 entries, prompt library inside equals the final one |
| PDF | 139 pages, A5; Sample_Preview.pdf 10 pages |
| EPUB | zip valid, mimetype first, 36 XML parts well-formed. **EPUBCheck could not run in this sandbox** |
| DOCX | converts in LibreOffice (text export about 25,200 words). Diagrams absent from DOCX only (rsvg-convert missing), as in earlier builds |
| Forbidden-leftover grep (final MD, prompt library, PDF text, DOCX text) | no repo paths, "pending owner", "blocked", tracking sheet, "compliant", `[REDACTED]`, "undefined", placeholders. (`:::` fence markup exists in the .md manuscript file by design, as in EB006/EB010) |
| Rendered pages viewed (PNG, 80 dpi, 3-up montages) | PDF pp. 3 (TOC), 46, 49, 53, 62, 68, 75, 76, 85, 92, 99, 107, 114, 122, 124, 131, 135 (17 pages). Problems found and fixed: "Week" header wrapped in the 12-week table (renamed "Wk"); one inaccurate sentence in ch 14 reworded. No overflow or cut-off text seen. Tables split across pages in a few places (Appendix C10) |
| Phone layout | not separately reviewed (A5 PDF only) |

## 6. Claims table

Sources opened with WebFetch on **2026-12-08**. Verdict key: VERIFIED = source read and wording matches; QUALIFIED = softened or worded as the owner's or reader's choice; COMPUTED = reproduced by the script; NOT USED = checked, not placed in the book.

| # | Claim (where) | Source | Verdict |
|---|---|---|---|
| 1 | A good title is "unique to the page, clear and concise, and accurately describes the contents of the page"; a good meta description is "short, unique to one particular page, and includes the most relevant points of the page"; Google doesn't use the keywords meta tag; "no secrets here that'll automatically rank your site first"; changes "might take effect in a few hours, others could take several months" (ch 5, 16) | https://developers.google.com/search/docs/fundamentals/seo-starter-guide | VERIFIED |
| 2 | Content "created primarily for people, and not to manipulate search engine rankings"; using generative AI "to produce large amounts of text without manual oversight or curation represents little to no effort"; automation to manipulate rankings falls under spam policies; disclose AI use where readers might wonder (ch 16) | https://developers.google.com/search/docs/fundamentals/creating-helpful-content | VERIFIED (page text only; the spam-policy section itself not opened, so only the page's own statement is relayed) |
| 3 | WhatsApp: opt-in permission "confirming that they wish to receive subsequent messages"; business responsible for the opt-in method; must respect opt-out requests on or off WhatsApp (ch 15) | https://whatsappbusiness.com/policy/ (redirect from business.whatsapp.com/policy) | VERIFIED; text tells readers to read the current page |
| 4 | Apple Mail Privacy Protection: remote content is downloaded in the background "regardless of whether you engage with the email", so open counts can be unreliable (ch 5, 15) | https://www.apple.com/legal/privacy/data/en/mail-privacy-protection/ (the support.apple.com guide pages returned only a table of contents) | VERIFIED for the quoted statement; the inference "a tool can record an open the person never made" is worded as "can" |
| 5 | FTC: disclose any financial, employment, personal or family relationship with a brand, or anything of value received; make disclosures easy to "see and understand", "hard to miss" (ch 17) | https://www.ftc.gov/business-guidance/resources/disclosures-101-social-media-influencers (the phrase "clear and conspicuous" is not on the page and is not used) | VERIFIED; labelled as one country's rule |
| 6 | FTC: "an endorsement must reflect the honest opinion of the endorser"; "your company is ultimately responsible for what others do on your behalf" (ch 17) | https://www.ftc.gov/business-guidance/resources/ftcs-endorsement-guides-what-people-are-asking (first 100,000 of 108,537 characters read) | VERIFIED |
| 7 | India CCPA 2022 misleading-advertisement/endorsement guidelines (not in the book) | web search only; material-connection text not found | NOT USED (unverified) |
| 8 | Old ch 5: "A small, engaged list is worth more than a large list" | none | QUALIFIED (rewritten as ease of managing and reading results) |
| 9 | Old ch 5: "Measure opens and clicks" | claim 4 | QUALIFIED (clicks and replies; opens treated as hint) |
| 10 | Old ch 5: "Search visibility grows slowly and rewards pages that answer specific questions well" | claim 1 | QUALIFIED (usually takes time; Google's time range quoted) |
| 11 | Old ch 5: "A realistic cadence is one core piece a week..." | none | QUALIFIED (examples only; check with capacity plan) |
| 12 | Old ch 10: exit check "80% of the planned cadence" | none | QUALIFIED (a suggested threshold; set your own) |
| 13 | Sample-size formula n = (1.96+0.84)^2 (p1(1-p1)+p2(1-p2))/(p1-p2)^2 and rule n = 16 p(1-p)/d^2 (ch 14) | standard textbook approximations; not checked against a published page | COMPUTED: exact normal quantiles in the script; power confirmed by simulation (477 of 600 seeded runs, 79.5%); rule of thumb within 10% for all nine table rows |
| 14 | A/A simulation (57.5% of runs show a 20% relative gap; 5.3% significant) and Fisher exact p = 0.25 (ch 14, 20) | script | COMPUTED (seeded, reproducible) |
| 15 | Break-even, contribution, cost per enquiry, list growth, capacity hours, tier lead times, audit coverage, exercise answers | script | COMPUTED with asserts |
| 16 | All business figures, hourly value (15), contribution inputs (180, 45%), costs, list sizes, time estimates, tier days | invented for illustration | FICTIONAL; labelled in text as invented and not benchmarks |
| 17 | Consent log fields, welcome sequence, wrong-claim steps, data classes, testimonial workflow | process design, no fact asserted about any law | PROCESS GUIDANCE with not-advice and AI-assisted disclaimers in ch 6, 15, 17, book front matter |
| 18 | OpenAI "won't train on your workspace's data" (register note) | not in the book | NOT USED; the book makes no vendor data-use claim (ch 18 tells readers to read each vendor's terms and record the date) |

Statistics and platform pricing: none stated. Statute numbers: none stated.

## 7. What I could not do, and caveats

- **EPUBCheck** could not be run; XML well-formedness only. Run it before sale.
- **No lawyer, marketer or advertising-standards review.** Chapters 15, 17 and 18 touch consent, endorsements and disclosure and carry a not-advice and AI-assisted notice; they state no law. Sources 5 and 6 are US guidance and are labelled as one country's rules. India-specific rules (the owner's INR market) were not verified (row 7). A qualified person should read chapters 15, 17 and 18 before any claim of professional review (which the book must not make).
- **No live AI test** of any prompt (18 prompts, all labelled untested; static wording check only).
- **Source depth.** Rows 1-6 are quotations from pages read via WebFetch (a summarising fetch tool); policies change. The Google spam-policy section and Apple support-guide pages were not opened directly.
- **Workbook unchanged** (tests 113/113). Q22: per the reviewer decision ("show both weekly mean and weighted aggregate, labelled") the book shows both in ch 13 and Appendix A; the workbook still computes only the average of weekly rates and was not changed.
- **No new diagrams** (diagram tool shared); tables used. DOCX lacks the 3 existing diagrams.
- **Phone layout** was not checked separately; 17 A5 pages were viewed, not every page.
- **PORTFOLIO.md and the factory STATUS/QUESTIONS files** (outside `ebooks/EB004/`) were not edited. The PORTFOLIO row for EB004 still says "50 pp"; the lead should update it to 139 pages (130 substantive; 120 chapters-only).
- Book is now well above 100 pages. Least essential if a shorter book is wanted: Appendix C (forms), ch 21 exercises, parts of ch 16. None is padding.
