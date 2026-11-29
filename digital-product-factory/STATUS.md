# Project status — 2026-11-28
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

