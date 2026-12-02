# Project status — 2026-11-28

# CURRENT STATUS — 29 Nov 2026, checkpoint 3 (supersedes all older entries below)

Older entries in this file are a dated history. Where they conflict with this section, this section and the files it names are correct.

- Manufacturing (EB002–EB010): PDF, EPUB, DOCX, Markdown, covers, sample, prompt library, workbook PDF, ZIP and manifest exist for all nine; EPUBCheck 0 errors / 0 warnings; ZIP and manifest hashes pass (tools/write_release_manifest.py; ebooks/business_v2_validation_2026-11-29.md). EB001 V2.1 is in ebooks/EB001/v2/final.
- Page counts (flow layout, 29 Nov checkpoint 4): EB001 116 (V2.1 PDF, not yet re-laid out); EB002 56; EB003 99; EB004 50; EB005 48; EB006 49; EB007 48; EB008 44; EB009 47; EB010 48. Body text 10.2 pt on all nine.
- Layout: chapters flow under their headings (reviewer decision Q17). Sparse short pages removed from the business books except end-matter tails (Q24). Full page-by-page human review NOT completed (Q28).
- Question register: QUESTIONS.md (Q1–Q29, statuses per protocol). Reviewer decisions are not owner approvals.
- Calculations: 105/105 fixture checks pass (tools/business_workbook_tests.py; ebooks/business_workbook_fixture_results_2026-11-29.md). Workbook rules: EB002 floor on two rates; EB004 both-input guard; EB005 Priority median excludes blanks; EB007 order-up-to policy (no minimum order quantity); EB009 per-row validity (blank INCOMPLETE, negative or non-whole INVALID).
- Fact-check: claim-level registers generated (ebooks/EBxxx/qa/FACT_CHECK_REGISTER_2026-11-29.md). INCOMPLETE: claims not yet verified against sources.
- Pricing: ebooks/PRICING_RESEARCH_2026-11-29.md (rounds 1 and 2; fetched vs snippet separated). USD working bands only; INR PENDING for all ten.
- Handoff tests: tools/handoff/test_results.md (21 PASS rows, 0 FAIL rows at this checkpoint). Live model tests: NOT run (no credential).
- External approvals (separate): EB006 finance specialist (BLOCKED); EB010 legal and tax specialist (BLOCKED). Owner decisions: EB007 order cycle and safety stock; prices; layout approach for chapter starts.
- Publication: NOT READY for any book. No publication, no spend, no children's books.
- Matrices: ebooks/DELIVERABLE_MATRIX_2026-11-29.md (tools/deliverable_matrix.py); ebooks/FINAL_ACCEPTANCE_MATRIX_2026-11-29.md (tools/acceptance_matrix.py).

---

- Phase 0 baseline complete; MASTER_PLAN.md retained as historical baseline.
- User-approved scope change: focus on ebooks only; initiate all ten titles and use trial sales. This supersedes three-product limit and mandatory pre-production interviews for ebook portfolio. Other digital products deferred.
- Prior ebook research archived: research/EBOOK_MARKET_RESEARCH.md (fc84ab5258ffc2fa449a1b185377cda44693e1b6); numerical claims require primary-source verification.
- Ten-title portfolio initiated: ebooks/PORTFOLIO.md (5355096c9d8c7c6ceba39db76bbca1c4a3e19841); research queued, no manuscripts complete.
- Next action: EB001 primary-source and competitor research, then outline; open remaining nine research tracks.
- India and global pricing independent; final prices pending. No fabricated data or unsupported factual recommendations.
- No sales, ads, payment setup or new spend. Commercial permissions and budget approval required before launch.
- Repository Investing/main/digital-product-factory; update status after each task.

## 2026-11-28 — EB001 research checkpoint (session ccr-0b0b0dcc-uue4vt)
- Done: primary-source verification attempt for archived statistics. Results in ebooks/EB001/research/SOURCE_REGISTER.md (15 rows, each with status).
- Verified only at secondary-source level: OECD 61%/76%/16.5%; CII–ISB 65.8% (n=2,919) and 21% ERP/custom software; Bookipi category shares (n=2,121); FRBSF "nearly 40%".
- Conflict open: Bookipi spend-increase split (48% vs 68.9% reading) — original report not retrieved.
- Not verified / do not cite: JPMorgan Chase Institute, LinkedIn–Zoho, OECD LinkedIn post (52% vs 17.5%).
- Created: ebooks/EB001/{research,manuscript,design,templates,qa,final}/ and manuscript/OUTLINE.md (15 chapters, provisional refinements).
- NOT done for EB001: competitor scan (Kindle, Gumroad, Play Books, Etsy; INR and USD separately), AI tool feature/pricing verification, chapter manuscript, tested prompts, PDF/EPUB/DOCX/Markdown, covers, bonus PDFs, QA reports, ZIP. No output is marked passed.
- EB002–EB010: research tracks not started in this checkpoint.
- Next action: open the primary sources in SOURCE_REGISTER.md open tasks 1–4, then the EB001 competitor scan.

## 2026-11-28 — EB001 build checkpoint (session ccr-0b0b0dcc-uue4vt)
- EB001 manuscript (15 chapters), references, glossary, prompt pack, XLSX worksheets, PDF/EPUB/DOCX/Markdown, covers and ZIP built. See ebooks/EB001/STATUS.md and ebooks/EB001/qa/QA_REPORT.md.
- NOT approved for publication: human editorial QA, price decision (no verified INR Kindle price), live prompt testing and vendor re-verification pending.
- OECD and CII–ISB figures excluded because the primary pages returned HTTP 403.
- EB002–EB010: not started in this checkpoint.

## EB002 build checkpoint (28 Nov 2026)
- EB002 manuscript (12 chapters, ~7,000 words), worksheets, bonus prompts, PDF/EPUB/DOCX/Markdown, covers and ZIP built with tools/build_book.py. QA: ebooks/EB002/qa/QA_REPORT.md. Not approved for sale.
- Next: EB003 using the same tool.

## EB003 build checkpoint (28 Nov 2026)
- EB003: 100 workflows across 10 chapters, 100 prompts (untested), budget worksheet (formulas verified), PDF 77 pp, EPUB, DOCX, bonus prompt PDF, sample, covers, ZIP. QA: ebooks/EB003/qa/QA_REPORT.md. Not approved for sale.
- Next: EB004 with the same tool.

## EB004 build checkpoint (28 Nov 2026)
- EB004 (AI Marketing Playbook): 10 chapters, measurement worksheet (formulas verified), build outputs and QA report. Not approved for sale.
- Next: EB005.

## EB005 build checkpoint (28 Nov 2026)
- EB005: 10 chapters, service tracker worksheet (array-formula defect found and fixed), build outputs and QA report. Not approved for sale.
- Next: EB006 (finance; accuracy-critical).

## EB006 build checkpoint (28 Nov 2026)
- EB006: 10 chapters (bookkeeping support, no tax advice), worksheet (reconciliation, aging, cash; hand-checked), build outputs, QA report. Requires accountant review before publication. Not approved for sale.
- Pending owner-facing request logged from reviewer handoff (prompts/AUTOMATED_REVIEW_AND_CLAUDE_HANDOFF.md): EB001 V2 upgrade and manuscript consistency fixes; to be scheduled after EB010.
- Next: EB007.

## Ten-book manufacturing checkpoint (28 Nov 2026)
- EB001–EB010 built with PDF (premium, sample, bonus prompts), EPUB, DOCX, Markdown, covers, worksheets (XLSX, formulas recalculated in LibreOffice), ZIP and SHA-256 manifest. Status per book in ebooks/PORTFOLIO.md; per-book QA in ebooks/EBxxx/qa/QA_REPORT.md.
- Automated checks run on all ten PDFs: no 'undefined' text; orphan headings fixed (EB001 now 0). EPUB structure checked on all ten (mimetype, nav, container).
- Defects found and fixed during the run: workbook array formula (EB005), fractional order quantity (EB007), missing references file (EB006, QA rewritten after rebuild), stranded prompt labels (EB001, EB002).
- Not done: human editorial review; live tests of prompts and automations; epubcheck and reader tests; phone review of covers; visual inspection of every page (only sampled pages were viewed); selling prices (pending research).
- Nothing published or sold.
- Open owner questions: QUESTIONS.md (Q1–Q12).

## EB001 V2.0 Premium Multicolour Edition (28 Nov 2026)
- Built: ebooks/EB001/v2/final/ — Premium PDF (90 pp), Sample (15 pp), EPUB, DOCX (56 pp when rendered), Markdown, front and back covers, AI Prompt Library PDF (11 pp), Business Workbook PDF (8 pp), 90-Day Planner PDF (4 pp), Editable Business Toolkit XLSX (12 sheets), Research, Fact-Check and QA reports, Complete Product Package ZIP with SHA-256 manifest.
- Tests passed: EPUBCheck 5.4.0 — 0 errors, 0 warnings (EPUB 3.4); DOCX opens; no "undefined" text; no orphaned headings; ZIP testzip OK; all 12 SVGs well-formed; toolkit formulas recalculated (LibreOffice) and checked by hand.
- Defects fixed: chapter tag printed on copyright page; chapter 15 figure anchor; planner progress cell referring to itself; five unsupported generalisations reworded; baseline duration aligned; ROI ratio separated from net benefit; privacy prompt wording.
- NOT tested: AI prompts (no working model endpoint: the Hugging Face router returned 401 "Invalid username or password" — see Q13); phone and tablet readability; cover on a phone; full-size review of every page (all 90 pages reviewed at contact-sheet resolution).
- Not done: rewrite of the core text chapter by chapter (structure, boxes, objectives, takeaways, assignments and figures were added); genuine screenshots (no software access; none fabricated).
- Vendor settings verified on official pages (see Research Report): ChatGPT, Claude (consumer), Gemini (partly), Microsoft 365 Copilot; Google Sheets IF and COUNTIF verbatim.
- Not approved for sale or publication. No author name or imprint printed (owner decision).
- Next: owner decisions in QUESTIONS.md (Q13–Q16). Gold-standard template extracted to tools/publishing_template/. Other nine books not yet moved to this standard, per instruction.
- Handoff runner: tools/handoff/run_handoff_cycle.sh (tested: lock, fetch, state; idempotent on a run with no new reviews; new-review detection path not yet exercised with a real reviewer file).

## V2.1 and handoff checkpoint (28 Nov 2026)
- EB001 V2.1: targeted prose and decision frameworks in chapters 2, 8, 9, 10, 11, 12; chapter 10 rewritten; five unsupported generalisations removed; baseline wording aligned; per-chapter review record in ebooks/EB001/v2/qa/chapter_review_v21.md.
- Design: practical-assignment boxes now travel with takeaways (no isolated boxes found); chapter 5 table narrowed. Phone (375 px) and tablet (768 px) SIMULATED viewport tests in Chromium: no horizontal overflow. Not a physical device test.
- Prompts: STATIC rule-based check (not live model tests): 42 prompts, 42 pass after adding privacy, verification and output-shape clauses to 21 prompts. Results: ebooks/EB001/v2/qa/static_prompt_check.md. No model endpoint is available; all prompts remain untested.
- QA rerun: EPUBCheck 0 errors/0 warnings; DOCX renders (59 pages); PDFs free of "undefined" text and orphaned labels; toolkit formulas recalculated; ZIP testzip OK; manifest includes the ZIP and matches all hashes.
- Handoff runner: lifecycle pending → processed (requires correction commits on the remote branch) → completed (requires VERIFIED evidence); lock, failure recovery, checkpoint persistence and corrupt-state refusal tested in isolation (14/14, tools/handoff/test_results.md). NOT tested: a real Claude Code invocation.
- SERIES 02 (children's education): title check found close existing titles for 8 of 10 titles and a series-name collision; production standard written; no children's books produced (gates G1–G6 unmet).
- Not done: business template applied to EB002–EB010; EB011 manufacturing; EB012–EB020; core prose rewrite of every chapter; live prompt tests.
- Publication: pending owner approval. No author name or imprint printed.

## 29 Nov 2026 checkpoint: independent review completed; business V2 template applied
- Independent review of EB001 V2.1 (reviews/2026-11-29_EB001_V21_INDEPENDENT_REVIEW.md): processed and completed via tools/handoff. Evidence: reviews/evidence/2026-11-29_EB001_V21_INDEPENDENT_REVIEW.evidence.txt. Corrections commit ca725ea.
- Handoff runner: revision-aware; 20 isolated tests pass (tools/handoff/test_results.md). Not tested: a real Claude Code invocation.
- Business V2 template applied to EB002–EB010 (tools/build_business_book.py; per-book chapter_extras.json). Validation: ebooks/business_v2_validation_2026-11-29.md. Each book has a QA_V2_REPORT.md. All nine: EPUBCheck 0 errors/0 warnings; ZIP OK; manifests OK; no orphaned labels; no 'undefined' text.
- Not done: per-book content review; page-by-page visual review at readable size for EB002–EB010; live prompt tests; EB011–EB020 manufacturing (children's gates G1–G6 unmet); prices; publication approval (pending owner). No author name or imprint printed.

## 29 Nov 2026 milestone: business books with appendices rebuilt
- Added per book: ap-00-visual-guides.md (three original diagrams), ap-A-tutorial.md (ten headings; only checked functions and settings), ap-B-case-studies.md (two cases, each labelled hypothetical).
- Diagrams: all 27 SVGs present; EB003 workflow diagram rendered and text sits inside the boxes. Known cosmetic point: the step 3 to step 4 connector runs diagonally across the row.
- Tooling: librsvg2-bin installed in the build environment (rsvg-convert). Without it the DOCX/EPUB build dropped SVG images with warnings; with it, zero warnings.
- Validation (ebooks/business_v2_validation_2026-11-29.md): EPUBCheck 0 errors/0 warnings for all nine; no 'undefined' text; 0 orphaned headings; 0 stray ':::'; ZIP testzip OK; release manifest hashes match. Per-book QA_V2_REPORT.md rewritten.
- Page counts after appendices: EB002 62, EB003 96, EB004 56, EB005 54, EB006 56, EB007 54, EB008 53, EB009 41, EB010 53.
- Not done: subject-specialist content review; visual page review at readable size; live prompt tests (no credential, none requested); tutorials not executed in this environment; case studies are hypothetical; EB011–EB020 not started. No publication or sale. No author name or imprint.

## 29 Nov 2026 checkpoint: correction of the business tutorial review (commit 38d68a8)
- Review: ebooks/reviews/2026-11-29_BUSINESS_V2_TUTORIAL_REVIEW.md. Addressed: all nine Appendix A tutorials rewritten against the packaged worksheet cells, with synthetic inputs and expected values; each marks what was run and what was not.
- Workbooks corrected (guards only, no new architecture): EB002 zero-hours rate; EB004 per-week and complete-data averages; EB005 denominator and blank-hours status; EB006 blocked 'Reconciled' on incomplete input; EB007 quantity at equality (minimum one unit, a choice pending owner decision); EB008 zero-total shares; EB009 zero-run rates; EB010 incomplete-input cost.
- Fixture tests: 72/72 checks pass (LibreOffice recalculation, expected values computed in Python): ebooks/business_workbook_fixture_results_2026-11-29.md; harness tools/business_workbook_tests.py.
- Vendor claims corrected: OpenAI page says only "OpenAI won't train on your workspace's data" (no setting named, no 'by default'). Anthropic Model Improvement help page returned 404; no retention period stated anywhere now. Google Sheets: IF, COUNTIF, ARRAYFORMULA, ABS verified verbatim; others unverified and labelled.
- EB001 relabelled Version 2.1 in the front matter and rebuilt; EB001 EPUBCheck 0/0; package testzip OK.
- Open items: EB005 page count fell 54 to 36 with no content loss found; cause not determined. EB006 finance-specialist gate pending. Owner decision: minimum one unit at reorder-point equality. Excel and Google Sheets not tested directly.
- Not done: page-by-page visual review at readable size for all books; India and global pricing research; live prompt tests; children's series (suspended per owner priority).

## 29 Nov 2026 checkpoint: final quality gates (EB002–EB010); not publication-ready
- Reviewer follow-up 629d699 (BUSINESS_FIXTURE_FOLLOWUP): findings 1–6 fixed in source workbooks and tutorials; fixtures 89/89 pass (tools/business_workbook_tests.py, LibreOffice recalculation; fail-closed). EB004, EB005 and EB009 guards and row checks added.
- EB005 page-count anomaly: CAUSE FOUND. Inline code and long formulas had no wrapping rule, so Chromium shrank the whole PDF (body text 6.8 pt). Fix in shared theme (publishing_template/theme.css). EB009 had the same defect (8.5 pt) from a long path token. All nine now 10.2 pt; EB005 back to 55 pages.
- Geometry check: no text beyond margins on any page of the nine PDFs.
- Visual review: contact-sheet sampling only. Layout defects recorded: sparse chapter-end pages (FAIL, per book in FINAL_ACCEPTANCE_MATRIX). Full page-by-page human review NOT done (BLOCKED).
- Pricing: independent pass per book. Fetched rows only are evidence; Amazon.in and Flipkart largely unreadable (429/503). INR BLOCKED for most books. See ebooks/PRICING_RESEARCH_2026-11-29.md.
- Specialist packages (not professional review): ebooks/EB006/qa/SPECIALIST_REVIEW_PACKAGE, ebooks/EB010/qa/SPECIALIST_REVIEW_PACKAGE. EB007 reorder-point options: ebooks/EB007/qa/REORDER_POINT_POLICY_OPTIONS. Owner decision still required.
- Deliverables: workbook PDFs and prompt libraries generated; manifests regenerated. Fact-check reports MISSING for all business books. See ebooks/DELIVERABLE_MATRIX_2026-11-29.md.
- Final acceptance: ebooks/FINAL_ACCEPTANCE_MATRIX_2026-11-29.md. No book is commercially ready. No publication, no spend, no children's books.

## 1 Dec 2026 owner decisions (price and author)
- Set of 10 books: list ₹2,000; ₹499 after discount (INR). Author: Sharayu Gaigole, printed as author attribution in all ten front matters. Imprint not given. USD price not given. Recorded in ebooks/COMMERCIAL_TERMS_2026-12-01.md and QUESTIONS.md (Q2, Q4, Q11, Q14).
- These decisions do NOT authorise publication or sale. All ten books remain NOT READY pending external approvals (EB006 finance, EB010 legal/tax), fact-check verification, page-by-page visual review, and owner publication authorisation.
- Rebuilt all ten; EPUBCheck 0/0; manifests pass.

## 1 Dec 2026 checkpoint: 100-page audit and model check
- Substantive page audit: ebooks/PAGE_AUDIT_2026-12-01.md. The 100-page minimum is NOT met for any book (EB001 90; EB003 92; others 32–47 substantive pages).
- Model: the owner switched the session to the requested Opus model (session record). Recorded as Q30.
- Owner decisions preserved: author Sharayu Gaigole; list ₹2,000; discounted ₹499 for the ten-book set; publication not authorised.
- Not done: new substantive content for the 100-page minimum, title research, claim-level verification, page-by-page visual review.

## 1 Dec 2026 milestone: first two books past the 100-page gate
- EB003: new Chapter 11 "Workflow Chains" (ten end-to-end chains built from the book's own numbered recipes, chain card, control set, worked hypothetical example, new diagram). 112 rendered pages; 107 substantive (strict 105). PASS.
- EB001: new Appendix C "Leading Your Team and Handling AI Errors" (roles, introduction sequence, one-hour training plan, skill check, incident levels and six-step response, incident log, monthly review). 126 rendered pages; 116 substantive (strict 97). PASS on the owner definition.
- EPUBCheck 0/0 for both; ZIPs test clean; manifests refreshed. Page audit: tools/page_audit.py.
- Remaining: EB002 and EB004–EB010 need roughly 50–62 more substantive pages each.

## 1 Dec 2026 milestone: EB002 passes the 100-page gate
- EB002: twelve chapters deepened and four chapters added (13 Finding and keeping clients alone; 14 Contracts, risk and protection — questions for a lawyer, not legal advice; 15 Building assets; 16 Setting up in ninety days). 104 rendered pages; 100 substantive (strict 93). Gate met with no margin.
- Worked arithmetic recomputed: 26/26 PASS. EPUBCheck 0/0; ZIP clean; manifest refreshed; workbook fixtures 113/113.
- Gate status: EB001, EB002, EB003 PASS; EB004–EB010 FAIL (short by 54–60).

## 1 Dec 2026 milestone: EB004 passes the 100-page gate
- EB004: chapters 1–10 deepened with worked tools; six chapters added (local and word of mouth; promotions and margin; budget and annual plan; website as a sales tool; retention; freelancers and agencies); Appendix B rewritten with five fuller hypothetical cases. 105 rendered pages; 100 substantive (strict 88).
- Arithmetic 17/17 recomputed; one rounding error found and corrected before commit. EPUBCheck 0/0; ZIP clean; manifest refreshed.
- Gate status: EB001–EB004 PASS; EB005–EB010 FAIL.

## 1 Dec 2026 milestone: EB005 passes the 100-page gate
- EB005: chapters 1–10 deepened with worked tools; seven chapters added; Appendix B rewritten. 105 rendered pages; 100 substantive (strict 99). Arithmetic 17/17. EPUBCheck 0/0; ZIP clean.
- Gate status: EB001–EB005 PASS; EB006–EB010 FAIL.

## 1 Dec 2026 milestone: EB006 passes the 100-page gate
- EB006: chapters 1–10 deepened; eight chapters added (budgets; margin and break-even; fraud red flags; year-end; software; payroll records; stock and cost records; finance calendar); Appendix B rewritten. 106 rendered pages; 100 substantive (strict 92). Arithmetic 21/21. EPUBCheck 0/0; ZIP clean.
- The finance specialist package now lists the new passages and calculations for qualified review. The external gate remains open.
- Gate status: EB001–EB006 PASS; EB007–EB010 FAIL.

## 1 Dec 2026 milestone: EB007 passes the 100-page gate
- EB007: chapter 3 corrected to match the order-up-to policy used by the workbook and tutorial (a real inconsistency found during expansion). Chapters 1–10 deepened; ten chapters added; Appendix B rewritten. 106 rendered pages; 101 substantive (strict 91). Arithmetic 31/31; fixtures 113/113. EPUBCheck 0/0; ZIP clean.
- Gate status: EB001–EB007 PASS; EB008–EB010 FAIL.

## 1 Dec 2026 checkpoint: review 0fd2782 corrections, classifier and layout fixes
- Reviewer corrections implemented in EB001 (Appendix C risk wording, contents spill, packaged QA, fact report), EB002 (legal forms; unsupported rankings removed), EB003 (quote-to-cash steps), EB004 (discount assumptions and guards), EB005 (cohort ratio, exception line), EB006 (contribution-margin break-even).
- Page classifier corrected; it had counted glossary pages after a mid-page references heading. Short pages adjudicated visually and bound to PDF hashes.
- Chapter openings kept together; no stranded headings in EB002–EB007.
- Page gate (owner definition, after adjudication): EB001 114, EB002 101, EB003 108, EB004 101, EB005 100, EB006 101, EB007 102 — PASS. EB008 39, EB009 42, EB010 42 — FAIL.
- Still open: full readable review of every page (Q37); claim verification; EB008–EB010 expansion; specialist and owner gates.

## 2 Dec 2026 checkpoint: review 4bfd397 corrections
- EB001 Appendix C consistency and restart rule; QA heading and hashes. EB007 price floor rounded up (19.24), absolute variance threshold with fixtures (harness 118/118), sell-through on units available, contribution relabelled with guards. QA reports regenerated for current metadata.
- Page gate (confirmed only, fails closed): EB001 114, EB002 101, EB003 108, EB004 101, EB005 100, EB006 101, EB007 103 PASS; EB008 33, EB009 36, EB010 39 FAIL.


## 2 Dec 2026 milestone: EB008 passes the 100-page gate
- EB008: chapters 1–10 deepened; twelve chapters added (messages, meetings, planning, decisions, delegating to people, tool stack, sustainable pace, admin and money, projects, data protection with AI tools, routines, clients and scope); Appendix B rewritten with five cases. 108 rendered pages; 103 confirmed substantive (strict 97). Arithmetic 41/41. EPUBCheck 0/0; ZIP and manifest OK; fixtures 118/118.
- Gate status (confirmed, fails closed): EB001–EB008 PASS; EB009 36, EB010 39 FAIL.

## 2 Dec 2026 milestone: EB009 passes the 100-page gate
- EB009: chapters 1–10 deepened with worked tools; twelve chapters added (platform choice, spreadsheets, forms, messages, documents, reports, approvals, privacy, reliability, documentation, measuring value, outside help); Appendix B rewritten with five cases. 112 rendered pages; 107 confirmed substantive (strict 95). Arithmetic 53/53. EPUBCheck 0/0; ZIP and manifest OK; fixtures 118/118.
- Gate status (confirmed, fails closed): EB001–EB009 PASS; EB010 39 FAIL.

## 2 Dec 2026 milestone: EB010 passes the 100-page gate — all ten books pass
- EB010: chapters 1–10 deepened; twelve chapters added (customer records, suppliers, stock and dispatch, collections, complaints, responsible marketing, payment safety, cyber security, the accountant, measuring in rupees, second process and location, AI use policy); Appendix B rewritten. 116 rendered pages; 110 confirmed substantive (strict 97). Arithmetic 62/62. EPUBCheck 0/0; ZIP and manifest OK; fixtures 118/118. Specialist package extended (items 8–22); sources I10–I14 recorded.
- Gate status (confirmed, fails closed): EB001 114, EB002 101, EB003 108, EB004 101, EB005 100, EB006 101, EB007 103, EB008 103, EB009 107, EB010 110 — all PASS.
- Still open: Q37 readable review of every page; claim verification registers; Q32 title research; specialist gates (EB006 finance, EB010 legal/tax); imprint, USD price and publication (owner).

## 2 Dec 2026: AI specialist reviews implemented (owner decision Q-SPEC-OWNER)
- EB006 finance: 29 findings implemented; 109 pages, 103 confirmed. EB010 tax (19) and legal (24) findings implemented except the rights-holder name (owner); 119 pages, 112 confirmed. Reviews in reviews/2026-12-02_AI_SPECIALIST_REVIEW_*.md, labelled as AI reviews, not licensed professional reviews.
- Gate: all ten books PASS. Open: Q37 readable review of every page; claim registers; Q32 titles; imprint, rights holder, USD price and publication (owner).

## 2 Dec 2026 milestone: Q37 complete — every page reviewed, every claim classified, all ten books pass
- AI page-and-claim review of every page of EB001–EB010 (owner decision: AI review is the expert review); about 240 fixes; shared builder fixed (contents page, EPUB chapters, internal wording).
- Final rebuild: all ten books PASS the 100-page gate (lowest EB005 at 101); EPUBCheck 0/0; ZIP and manifests OK; fixtures 118/118; claim registers COMPLETE.
- Title research done (ebooks/TITLE_RESEARCH_2026-12-02.md); decision with the owner.
- Remaining: owner decisions (titles, imprint and rights holder, USD price, publication); live prompt, device and Kindle tests blocked in this environment.

## 2 Dec 2026: owner decisions implemented and final rebuild
- Owner decisions: the recommended titles were adopted for all ten books; Copyright © 2026 Sharayu Gaigole (published by the author); USD price for the set $29.99 list / $9.99 offer; publication authorised. Upload needs the owner's store accounts and has not been done.
- Covers: subtitles no longer overlap the rule, and the author's name is printed on every front cover.
- Final gate (confirmed substantive pages): EB001 114, EB002 102, EB003 107, EB004 101, EB005 102, EB006 103, EB007 103, EB008 103, EB009 108, EB010 113, all PASS. EPUBCheck 0/0; ZIPs and manifests OK; claim registers COMPLETE.
