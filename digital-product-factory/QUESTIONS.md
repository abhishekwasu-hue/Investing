# Question and decision register — EB001–EB010 (updated 29 Nov 2026, checkpoint 4)

Protocol (prompts/AUTOMATED_REVIEW_AND_CLAUDE_HANDOFF.md): every question, uncertainty, proposed decision and blocker is recorded here before each checkpoint is pushed. Statuses: OPEN (no decision yet, default in force), REVIEWER_DECIDED (ChatGPT decision recorded; not owner approval), IMPLEMENTED (correction committed; verification pending), VERIFIED (evidence checked), EXTERNAL_BLOCKED (needs a qualified external person), OWNER_REQUIRED (genuine owner matter: expenditure, credentials, legal rights, final prices, publication).

A REVIEWER_DECIDED or IMPLEMENTED status is never owner approval. OWNER_DECIDED records an owner instruction on that item only; it is not publication authorisation.

| ID | Book | Question / uncertainty | Default in force | Status | Blocking scope | Evidence / commit |
|---|---|---|---|---|---|---|
| Q1 | EB001 | Human editor before publication? | Yes, required. | EXTERNAL_BLOCKED | Publication | — |
| Q2 | EB001–EB010 | Selling price. | OWNER_DECIDED for INR: list ₹2,000; ₹499 after discount, for the set of 10 (1 Dec 2026). USD not set. | OWNER_DECIDED (INR); USD OPEN (owner) | USD price; publication | ebooks/COMMERCIAL_TERMS_2026-12-01.md |
| Q3 | All | Run AI prompts on a live account and send results? | Not run; prompts marked untested. Needs a credential (see Q13). | OWNER_REQUIRED | Live-test claims | — |
| Q4 | All | Author name and publishing imprint? | Author: Sharayu Gaigole (owner, 1 Dec 2026). Imprint not given. | OWNER_DECIDED (author); imprint OWNER_REQUIRED | Imprint; publication | ebooks/COMMERCIAL_TERMS_2026-12-01.md |
| Q5 | All | Diagrams required in every book? | Answered by owner: where educationally useful. | VERIFIED (owner instruction) | — | — |
| Q6 | All | EPUB validation before release? | EPUBCheck 5.4.0: 0 errors / 0 warnings on all ten. Kindle Previewer not available. | IMPLEMENTED (Kindle Previewer pending) | Kindle claim | business_v2_validation_2026-11-29.md |
| Q7 | EB010 | Indian survey sources unreadable (HTTP 403). | Use only readable sources; re-attempt. | OPEN | EB010 statistics | — |
| Q8 | EB010 | Cite self-reported Bookipi figures (2,121 owners, Oct 2025) as is? | Yes, with caveats in the book. | OPEN (reviewer editorial decision) | EB010 claims | — |
| Q9 | EB001 | Premium handbook V2 built? | Done: EB001 V2.1 built. | VERIFIED | — | ebooks/EB001/v2/final |
| Q10 | EB010 | DPDP Act commencement dates and small-business exemption. | Dates and exemption excluded; owner/lawyer to check the Gazette. | EXTERNAL_BLOCKED | EB010 legal | — |
| Q11 | All | Selling prices for all ten books. | OWNER_DECIDED: the set of 10 is the sale unit (₹2,000 list; ₹499 after discount). No per-book price. | OWNER_DECIDED | USD price | ebooks/COMMERCIAL_TERMS_2026-12-01.md |
| Q12 | All | Human editorial review of all ten; accountant (EB006); lawyer/tax (EB010). | Scheduled after manufacturing. | EXTERNAL_BLOCKED (EB006 finance; EB010 legal/tax); editorial OPEN | Publication | SPECIALIST_REVIEW_PACKAGE files |
| Q13 | All | Model credential for prompt testing (the Hugging Face router returned 401 earlier). | No credential requested; prompts untested. | OWNER_REQUIRED (credential; possible cost) | Live tests | — |
| Q14 | All | Author name and imprint (duplicate of Q4). | Author printed: Sharayu Gaigole. Imprint pending. | OWNER_REQUIRED (imprint only) | Imprint | — |
| Q15 | All | Depth of text rewrite for V2. | Structural upgrade only. | OPEN (reviewer decision) | Editorial depth | — |
| Q16 | All | Phone and tablet visual check; genuine tool screenshots. | Not possible here; simulated viewport only. | OWNER_REQUIRED (device) | Device claims | — |
| Q17 | EB002–EB010 | Chapter starts and sparse pages (reviewer decision: prefer new pages where justified, allow flow with clear heading if it removes stranded boxes/whitespace). | Flow applied to the nine business books; chapter headings and part tags kept. | IMPLEMENTED (verification of all pages pending) | Layout gate | theme.css h1 break; EB005 contact sheet check (29 Nov); re-measured: EB002 56, EB003 99, EB004 50, EB005 48, EB006 49, EB007 48, EB008 44, EB009 47, EB010 48 pages |
| Q18 | EB007 | Order cycle and safety stock; validation of nonnegative values and zero demand; policy source; no universal values. | Per-SKU inputs (column U cycle, column V input check); order-up-to rule; examples labelled synthetic. | IMPLEMENTED | Owner must still set real values | tools/business_workbook_tests.py: 113/113; qa/REORDER_POLICY_RESEARCH |
| Q19 | All | INR/USD pricing: continue fetched research, propose bands, leave unsupported INR pending. | USD bands from fetched rows; INR pending for all ten. | IMPLEMENTED (research); final price OWNER_REQUIRED | Publication | PRICING_RESEARCH_2026-11-29.md |
| Q20 | EB006, EB010 | Specialist approvals. | Packages prepared; qualified review not obtained. | EXTERNAL_BLOCKED | Publication | EB006/qa, EB010/qa packages |
| Q21 | All | Fact-check (verify register against sources or remove unsupported claims) and page-by-page visual QA at readable size. | Registers generated (INCOMPLETE); EB001 V2.0 fact file marked superseded; contact-sheet sampling only. | OPEN (partially implemented) | Fact-check gate; visual gate | ebooks/EBxxx/qa/FACT_CHECK_REGISTER_2026-11-29.md |
| Q22 | EB004 | Enquiry rate: average of weekly rates (current) or total enquiries divided by total visits? | Average of weekly rates, as implemented and tested. | OPEN (reviewer decision) | EB004 definition | workbook F12–F14 |
| Q23 | EB002–EB010 | Google Sheets support for AVERAGE, ROUNDUP, MEDIAN, SUMIF, COUNT, COUNTA, MAX, ROUND, MIN, SUM not confirmed on the function page read here (its later part was not readable). | Tutorials label these unverified and test in LibreOffice only. | OPEN (verification of Google's function page) | Tool claims | ebooks/business_workbook_fixture_results_2026-11-29.md |
| Q24 | EB002, EB003, EB006 | Short final end-matter pages (glossary tail, last definition). | Accepted as end matter; not padded. | OPEN (reviewer decision) | Layout polish | FINAL_ACCEPTANCE_MATRIX |
| Q25 | EB007 | Add an economic order quantity option (needs ordering and holding cost inputs)? | Not implemented; documented as an alternative. | OPEN (reviewer decision) | EB007 scope | qa/REORDER_POLICY_RESEARCH |
| Q26 | EB010 | Anthropic 'Model Improvement' page returned 404; statements about retention removed. | No vendor retention claim in any book. | IMPLEMENTED | Privacy claim | ebooks/EB001 and EB010 tutorials |
| Q27 | All | Which claims to verify against sources first in the fact-check pass (about 180 claim-bearing sentences)? | Verify vendor, legal and numeric claims first; remove what cannot be sourced. | OPEN (reviewer decision) | Fact-check gate | FACT_CHECK_REGISTER files |
| Q28 | All | Is contact-sheet sampling enough for the visual gate, or is a full page-by-page render required before readiness? | Full page-by-page render not done; sampling only. | OPEN (reviewer decision) | Visual gate | — |
| Q29 | EB001–EB010 | Producer proposal: keep the wrap fix and flow layout as the standard for business books. | Applied to all business books pending reviewer decision. | OPEN (producer proposal, awaiting reviewer decision) | Layout | theme.css |

## Reviewer decisions — checkpoint 4 (4f474740)
| ID | Decision (not owner approval) | Status |
|---|---|---|
| Q7/Q8 | Verify original survey and scope; remove unsupported statistics if unavailable. | REVIEWER_DECIDED |
| Q15 | Prioritize substantive chapter improvements where gaps are evidenced; no blanket rewrite or padding. | REVIEWER_DECIDED |
| Q22 | Show both weekly mean and weighted aggregate, labelled and fixture-tested. | REVIEWER_DECIDED |
| Q23 | Verify official Google Sheets function references; distinguish documentation from execution. | REVIEWER_DECIDED |
| Q24 | Accept natural end matter only after readable-page inspection; no padding. | REVIEWER_DECIDED |
| Q25 | No EOQ expansion; source and validate existing policy. | REVIEWER_DECIDED |
| Q27 | Prioritize legal, financial, numerical and vendor claims; all remaining claims still require disposition. | REVIEWER_DECIDED |
| Q28 | Full readable page review required; contact sheets insufficient. | REVIEWER_DECIDED |
| Q29 | Keep wrap fix and business flow layout subject to actual page QA. | REVIEWER_DECIDED |

Evidence and implementation instructions: reviews/2026-11-29_CHECKPOINT4_EVIDENCE_HANDOFF_4f474740.md.
| Q30 | All | Opus model for deep review and corrections (OWNER_100_PAGE_OPUS_REVIEW.md). | The owner switched the session to the requested Opus model on 1 Dec 2026; work from that point runs on it. The exact identifier is reported in the session record, not in repository files, per environment policy. No paid upgrade used. | VERIFIED (session record) | Review evidence | ebooks/PAGE_AUDIT_2026-12-01.md |
| Q31 | All | 100 substantive rendered A5 pages per book (owner definition: excludes covers, blank pages, contents, references; strict count also reported). | Expand with researched, useful content only. Status 1 Dec 2026: EB001 PASS (116; strict 97, Appendix C added); EB003 PASS (107; strict 105, Chapter 11 added); EB002 and EB004–EB010 FAIL (38–50). | OPEN (in progress) | Manufacturing gate | ebooks/PAGE_AUDIT_2026-12-01.md; tools/page_audit.py |
| Q32 | All | Titles and subtitles (research requested). | Not yet researched; current titles kept. | OPEN | Publication metadata | — |
| Q33 | All | Is the owner's page definition the gate, or must the strict measure (pages with ≥120 words) also reach 100? | Owner definition is the gate; strict count reported alongside. | OPEN (reviewer decision) | Page gate | tools/page_audit.py |
| Q34 | EB001 | Contents list spills one entry ('Glossary') onto its own page 3. | Minor layout defect; fix when EB001 is next re-laid out. | OPEN | Layout polish | EB001 PDF page 3 |


## Reviewer decision — 1 Dec 2026 (069bce5)
| Q31 | EB001 first, EB003 second, then EB002 and EB004–EB010; use readable-page ledger, not word threshold alone. | REVIEWER_DECIDED | reviews/2026-12-01_PAGE_AUDIT_REVIEW_069bce5.md |
| Q30 | Exact model remains unverified; trusted runtime evidence required, no silent substitution. | OPEN | same review |
| Q32 | Dated India/global competitor-title evidence and differentiated proposals required. | REVIEWER_DECIDED | same review |

## Producer implementation — 1 Dec 2026 (after review 069bce5)
| ID | Implementation and evidence | Status |
|---|---|---|
| Q30 | Runtime evidence: the harness confirmed the owner's model-switch command for this session on 1 Dec 2026; work since then runs on the requested Opus model. The exact identifier is kept in the session record, not in repository files (environment policy). Reviewer cannot inspect the session record directly. | IMPLEMENTED (runtime evidence in session record) |
| Q31 | Order followed: EB001 then EB003 (both now PASS on the owner definition). Page ledger per book with PDF hash, A5 size, content type, inclusion reason and chapter anchor: tools/page_ledger.py, ebooks/EBxxx/qa/PAGE_LEDGER_2026-12-01.md. Audit uses the same classifier: tools/page_audit.py. Visual-review column pending. | IMPLEMENTED (ledger); visual review OPEN |
| Q32 | Title research not yet started. | OPEN |
| PORTFOLIO | Updated with author, INR set pricing, EB001 V2.1; USD and imprint pending; publication not authorised. | IMPLEMENTED |
| Q31-EB002 | EB002 | 100-page gate for EB002. | Twelve chapters deepened with worked tools (self-assessment, canvas, sensitivity table, five job cards, sample week, full offer specification, error-log analysis, pricing methods, onboarding sequence, workload check, continuity runbook, weighted comparison, annual review); four new chapters (13 clients, 14 contracts and risk, 15 assets, 16 ninety-day setup). 104 rendered; 100 substantive (strict 93). Worked arithmetic 26/26 recomputed: ebooks/EB002/qa/WORKED_ARITHMETIC_CHECK_2026-12-01.md. | IMPLEMENTED (gate met at the minimum; margin zero) |
| Q31-EB004 | EB004 | 100-page gate for EB004. | Chapters 1–10 deepened (audit, one-page system, filled audience card, interview guide, offer versions, positioning table, proof inventory, month plan, content brief, channel scoring, welcome sequence, filled claims register, claims needing care, AI-generated content governance, worked funnel from the workbook, measure definition, monthly report, filled test card, voice card, filled 90-day plan); six new chapters (11 local and word of mouth; 12 promotions and margin; 13 budget and annual plan; 14 website; 15 retention; 16 freelancers and agencies); Appendix B rewritten with five fuller cases. 105 rendered; 100 substantive (strict 88). Arithmetic 17/17 (one rounding error found and corrected: 0.89% to 0.88%). | IMPLEMENTED (gate met at the minimum) |
| Q35 | EB004 | Whitespace before the filled 90-day plan table (page 58): heading and intro sit at the page bottom, table starts on the next page. | Accept for now; revisit in the full visual pass. | OPEN | Layout polish | EB004 page ledger |
| Q31-EB005 | EB005 | 100-page gate for EB005. | Chapters 1–10 deepened (responsibility table, system mapping, routing table and test, three scored enquiries, qualification review against outcomes, timed discovery call, objection answers, proposal outline, worked pipeline, review agenda, tracker-based service measures, acknowledgements, service hours and response clock, knowledge-base article, assistant job statements, assistant test plan, scored conversation, sampling rule, 60-day plan with hours); seven new chapters (11 quotes and pricing; 12 complaints; 13 onboarding and account care; 14 weekly dashboard; 15 training; 16 phone, email and messaging; 17 selling to existing customers responsibly); Appendix B rewritten with five fuller cases. 105 rendered; 100 substantive (strict 99). Arithmetic 17/17. | IMPLEMENTED |
| Q31-EB006 | EB006 | 100-page gate for EB006. | Chapters 1–10 deepened (starter chart of accounts, document map, confidence-level review, feature evaluation, AI-use policy, intake routine, duplicate rules, field-by-field extraction review, worked reconciliation and non-zero investigation, cash and card accounts, aging from the workbook, collection stages, invoice checklist, payment run, bank-detail control, expense policy, close calendar, owner's sign-off, cash view and forward look, commentary example, monthly pack, accountant questions and annual meeting, separation of duties, audit trail, data minimisation); eight new chapters (11 budgets and variance; 12 margin and break-even; 13 fraud red flags; 14 year-end; 15 software; 16 payroll records; 17 stock and cost records; 18 finance calendar); Appendix B rewritten. 106 rendered; 100 substantive (strict 92). Arithmetic 21/21. Specialist package extended with the new passages. | IMPLEMENTED (finance specialist gate remains EXTERNAL_BLOCKED) |
| Q31-EB007 | EB007 | 100-page gate for EB007. | Chapter 3 corrected to the order-up-to policy (it still described the old 'quantity you agree' step; worked quantity now 16). Chapters 1–10 deepened (routine map and scoring, data standard and clean-up, description rule, input check and order cycle, average check, draft order check, receiving log, worked variance, shrinkage causes, cycle schedule, margin floor, clearance and price record, buffer, mismatch check, oversell handling, grading, return reasons, consent record, service templates, automation register, thirty-day review); ten new chapters (11 suppliers and lead times; 12 seasonal and promotional demand; 13 till and daily close; 14 ABC and slow movers; 15 retail measures; 16 marketplaces; 17 merchandising; 18 staff routines; 19 planning the year; 20 range reviews); Appendix B rewritten. 106 rendered; 101 substantive (strict 91). Arithmetic 31/31; workbook fixtures 113/113. | IMPLEMENTED |

## Producer implementation — 1 Dec 2026, after review 0fd2782 (EXPANSION_REVIEW_b405e887)
| ID | Implementation and evidence | Status |
|---|---|---|
| Q33 | Reviewer decision applied: owner definition is the gate; the 120-word count is diagnostic only. Classifier revised: anchors move only on chapter/appendix heading lines (cross-references no longer move them); everything before the first chapter heading is front matter; back matter that starts mid-page now excludes every later page (this corrected an over-count: glossary pages had been counted); 45–119-word pages need visual adjudication. Short pages for EB001–EB007 adjudicated on rendered sheets and recorded per PDF SHA-256 (ebooks/SHORT_PAGE_ADJUDICATION_2026-12-01.json); decisions lapse if a PDF changes. Result: EB001 114, EB002 101, EB003 108, EB004 101, EB005 100, EB006 101, EB007 102; one EB001 page excluded on review. | IMPLEMENTED |
| Q34 | EB001 contents spacing tightened; page 3 now starts 'About this edition' (no isolated contents entry). | IMPLEMENTED |
| Q35 | Chapter openings (heading, part tag, objectives) and the visual-guides heading with its first diagram are now kept together. tools/stranded_headings.py: none in EB002–EB007. | IMPLEMENTED |
| R-0fd2782-EB001 | Appendix C solo-check wording now says a delay is optional for low-risk work only and requires another person's check or deferral for payments, legal documents, personal data or significant commitments; unsupported generalisation reworded. Packaged QA report updated (page count 125 after the contents fix; three appendices; author printed). Release-facing fact report replaced with a V2.1 status report (INCOMPLETE). | IMPLEMENTED |
| R-0fd2782-EB002 | Chapter 14 now distinguishes sole proprietorship from incorporated single-owner entities, personal guarantees and jurisdiction; 'most disputes' and 'most common financial risk' rankings removed. | IMPLEMENTED |
| R-0fd2782-EB003 | Chain 2 now separates steps before acceptance (15, 46) from steps after acceptance (84, 42) and the hand-offs at each point. | IMPLEMENTED |
| R-0fd2782-EB004 | Chapter 12 states the constant-unit-cost and no-extra-cost assumptions, adds promotion costs, and guards discount ≥ margin and zero/negative margins. | IMPLEMENTED |
| R-0fd2782-EB005 | Lead-to-call defined as a cohort measure (cannot exceed 100%; N/A on zero denominator); rolling totals distinguished from averages of rolling figures; the stale-items line is now a recorded exception. No workbook exists for the dashboard, so no fixture was added. | IMPLEMENTED (fixture not applicable) |
| R-0fd2782-EB006 | Break-even rewritten on contribution margin with its assumptions, the condition under which it equals gross margin, and the non-positive contribution guard. Specialist package already lists chapter 12 for qualified review. | IMPLEMENTED |
| Q36 | Keeping chapter openings together leaves white space at the end of the previous chapter on some pages (e.g. EB002 pages 10, 21, 33). Accept as the trade-off against stranded headings, or reduce box spacing? | Accepted for now | OPEN (reviewer decision) |
| Q37 | Readable-size review of every page (not only short pages) is not complete for any book. | Short pages adjudicated; full review pending | OPEN |


## Reviewer decisions — 2 Dec 2026 (4f96c936)
| Q36 | Keep coherent chapter opening blocks; accept natural whitespace only after readable-page review. No padding or smaller type. | REVIEWER_DECIDED | reviews/2026-12-02_CORRECTION_REVIEW_4f96c936.md |
| Q37 | Full readable-page review remains mandatory and open. | OPEN | same review |
| Q33 | Report confirmed and provisional counts separately; fail closed below 100 confirmed. | REVIEWER_DECIDED | same review |

## Producer implementation — 2 Dec 2026, after review 4bfd397 (CORRECTION_REVIEW_4f96c936)
| ID | Implementation and evidence | Status |
|---|---|---|
| R-4f96-EB001 | Appendix C roles table reconciled with the prose: self-check allowed only for routine low-risk replies from approved answers with redacted data and a monthly sample reviewed by another person; payments, legal documents, personal data and significant commitments need another person or deferral. Incident restart now requires a written fix, synthetic regression cases and owner approval. QA report heading dated and bound to the PDF SHA-256. | IMPLEMENTED |
| R-4f96-EB007-price | Minimum price now rounds up to the next price step: 19.24 (19.23 gave 34.997%); guards for margin ≥100% and zero cost. Arithmetic record corrected. | IMPLEMENTED |
| R-4f96-EB007-variance | Prompt and text use the absolute variance; fixtures added: −62.50 and +62.50 flagged at 50; exactly 62.50 not flagged. Harness 118/118. 'Most common' ranking removed. | IMPLEMENTED |
| R-4f96-EB007-sellthrough | Sell-through uses units available (opening + received), N/A at zero; worked examples 60% and 75%; count-variance rate uses absolute values on the same scope and costs; chapter 20 aligned. | IMPLEMENTED |
| R-4f96-EB007-marketplace | 'Profit per unit' relabelled contribution before other costs; own-channel payment fees, packaging, shipping and returns listed; fee basis recorded; guard 1 − fee rate − target ≤ 0; universal platform-penalty claim replaced by 'check each platform's terms'. Floor 25.60 verified (contribution 8.96 = 35%). | IMPLEMENTED |
| R-4f96-QA | QA generator regenerated for all nine business books: current edition, author printed, owner INR bundle terms, PDF SHA-256 and test dates. Fact inventory regex uses word boundaries. | IMPLEMENTED |
| Q33 | Audit reports confirmed and provisional pages separately and fails closed below 100 confirmed. tools/record_adjudication.py records adjudications against the current PDF hash. EB001 and EB007 re-adjudicated after rebuild. | IMPLEMENTED |
| Q36 | Coherent chapter openings kept; whitespace accepted only after readable review (open under Q37). | IMPLEMENTED (pending Q37) |


## Producer implementation — 2 Dec 2026, EB008 expansion (100-page gate)
| ID | Implementation and evidence | Status |
|---|---|---|
| EB008-expand | Chapters 1–10 deepened with worked tools (diagnosis table and worked triage; workbook audit and audit comparison; capture routes; worked priority example; focus planning and interruption log; filled delegation card and time saving; reference note and decision log; writing session; 90-day learning plan; worked monthly review). Twelve chapters added (11 messages, 12 meetings, 13 weekly and quarterly planning, 14 decisions, 15 delegating to people, 16 tool stack and data hygiene, 17 sustainable pace, 18 admin and money routines, 19 projects, 20 protecting data with AI tools, 21 routines, 22 clients and scope). Appendix B rewritten with five fuller hypothetical cases. No vendor or product claims; health, legal, tax and data-protection points are directed to qualified advisers. | IMPLEMENTED |
| EB008-arith | 41/41 worked figures recomputed (ebooks/EB008/qa/WORKED_ARITHMETIC_CHECK_2026-12-01.md). One slip corrected before commit: chapter 5 said 20 planned blocks in one month at four a week; now five weeks. | IMPLEMENTED |
| EB008-gate | 108 rendered pages; 103 confirmed substantive (strict 97); six short chapter-end box pages visually adjudicated against the current PDF hash; no stranded headings; EPUBCheck 0/0; ZIP and manifest OK; fixtures 118/118. | IMPLEMENTED |
| Q37 | Readable-page review of EB008 still to be done with the other books. | OPEN |
| Q-EB008-pronouns | Hypothetical cases use invented characters only; no real persons described. Proposed default: keep. | PROPOSED (reviewer may override) |

## Producer implementation — 2 Dec 2026, EB009 expansion (100-page gate)
| ID | Implementation and evidence | Status |
|---|---|---|
| EB009-expand | Chapters 1–10 deepened with worked tools (candidate scoring and baseline; full enquiry data map and sample record; filled design card; build log and trigger note; AI test table by label and written validation rules; filled matrix with evidence; log summary from the workbook's synthetic log and thresholds; cost at two volumes and cost against value; change log and restore test; filled portfolio register). Twelve chapters added (11 choosing a platform, 12 spreadsheets as a data store, 13 forms, 14 messages, 15 documents and files, 16 scheduled reports, 17 approvals, 18 privacy and data protection, 19 duplicates, retries and reconciliation, 20 documentation and handover, 21 measuring value, 22 working with outside help). Appendix B rewritten with five fuller cases. No platform is named; every platform fact is to be checked on the provider's own dated pages; legal, privacy and contract points are directed to qualified advisers. | IMPLEMENTED |
| EB009-arith | 53/53 worked figures recomputed (ebooks/EB009/qa/WORKED_ARITHMETIC_CHECK_2026-12-01.md). Aligned before commit: the design card's run volume now matches the cost chapter (440 a month), and the matrix record states 8 passed and 1 not applicable instead of 8 of 8 or 9 of 9. | IMPLEMENTED |
| EB009-gate | 112 rendered pages; 107 confirmed substantive (strict 95); twelve short pages visually adjudicated against the current PDF hash; no stranded headings; EPUBCheck 0/0; ZIP and manifest OK; fixtures 118/118. | IMPLEMENTED |
| Q37 | Readable-page review of EB009 still to be done with the other books. | OPEN |

## Producer implementation — 2 Dec 2026, EB010 expansion (100-page gate)
| ID | Implementation and evidence | Status |
|---|---|---|
| EB010-expand | Chapters 1–10 deepened with worked tools (score bands including 8–11, which the earlier text left undefined, and a baseline; filled language plan, term list and translation check; document tracker, printed-arithmetic check, sequence check and query list; payment matching and a balanced reconciliation; enquiry funnel and follow-up rule; worksheet cost, two-plan comparison and trial record; personal-data list and request log; shift training plan and correction rates; scheme check record and loan-quote arithmetic; pilot review). Twelve chapters added (11 customer records, 12 suppliers and purchases, 13 stock and dispatch, 14 collections, 15 complaints, 16 responsible marketing, 17 payment safety, 18 cyber security, 19 working with the accountant, 20 measuring results in rupees, 21 second process and location, 22 one-page AI use policy). Appendix B rewritten with five cases. Amounts are now shown with ₹ (glyph checked in the rendered PDF). | IMPLEMENTED |
| EB010-sources | New external references are recorded in research/SOURCE_REGISTER.md I10–I14. The UPI PIN rule is from NPCI's own page. The MSMED Act and MSME Samadhaan are named only; periods and rates are not stated because the sources disagree and the primary text was not read. ASCI and CERT-In are named for existence only. No GST rate, threshold, filing date or DPDP commencement date is stated. | IMPLEMENTED |
| EB010-specialist | Specialist review package extended with items 8–22 for the accountant and lawyer. External gate remains BLOCKED pending qualified review (owner cost decision). | OPEN (professional approval) |
| EB010-arith | 62/62 worked figures recomputed (ebooks/EB010/qa/WORKED_ARITHMETIC_CHECK_2026-12-01.md). | IMPLEMENTED |
| EB010-gate | 116 rendered pages; 110 confirmed substantive (strict 97); thirteen short pages visually adjudicated against the current PDF hash; no stranded headings; EPUBCheck 0/0; ZIP and manifest OK; fixtures 118/118. | IMPLEMENTED |
| Q37 | Readable-page review of every page in EB001–EB010 remains open; it is the next task. | OPEN |

## Owner decision — 2 Dec 2026 (specialist gates)
| ID | Decision | Status | Source |
|---|---|---|---|
| Q-SPEC-OWNER | Owner instruction (Marathi, translated): "Get the review done by AI itself; that is our expert." The specialist gates for EB006 (finance) and EB010 (tax, GST, legal, privacy) are to be closed by an AI specialist review instead of a paid professional review. Each review is recorded separately in reviews/ and labelled as an AI specialist review, not a review by a licensed chartered accountant or lawyer. The books' disclaimers (general educational guidance; verify with a qualified professional) stay unchanged. | OWNER_DECIDED | Owner message in session, 2 Dec 2026 |

## Producer implementation — 2 Dec 2026, AI specialist review EB006 (reviews/2026-12-02_AI_SPECIALIST_REVIEW_EB006_FINANCE.md)
| ID | Implementation and evidence | Status |
|---|---|---|
| FIN-01–03 (must-fix) | Text-date behaviour corrected from a LibreOffice test (not "0 days"); internal gate wording removed from the tutorial and replaced with an honest limitation note (AI specialist review, not a licensed accountant; LibreOffice tested; functions listed by Google); close-checklist cash line now compares with the reconciled bank balance. | IMPLEMENTED |
| FIN-04–17 (should-fix) | Adjusted ledger defined; reconciliation checklist adds opening-balance roll-forward and independent sign-off; new ch01 section on cash vs accruals and double entry; liabilities example corrected; owner transfer no longer "never a business expense"; collection routine aligned with the stage table; receivables tie to ledger; other balances in the close; commentary checklist consistent; cash forecast adds loans and tax; variance threshold both ways; timing variance wording; contribution margin vs ratio; payroll liabilities cleared. | IMPLEMENTED |
| FIN-18 | Workbook builder now writes the reconciliation status row; workbook rebuilt (only cell C8 note differs from the shipped file); recalculation CSVs regenerated; fixtures 118/118. | IMPLEMENTED |
| FIN-19–29 (optional) | Function verification line; decimal places note; close timing; Green Row invoice figure; placeholder filled (1,500); balance sheet added to the pack (five pages or fewer); company equity; account-map wording; cross-references by full companion title; glossary adds cash/accruals basis, contribution margin ratio, credit note, cut-off, trial balance; workbook name consistent. | IMPLEMENTED |
| EB006-gate | 109 rendered pages; 103 confirmed (seven short pages re-adjudicated on the new hash); EPUBCheck 0/0; ZIP and manifest OK. | IMPLEMENTED |

## Producer implementation — 2 Dec 2026, AI specialist reviews of EB010 (tax and legal)
| ID | Implementation and evidence | Status |
|---|---|---|
| TAX-01–02 (must-fix) | Dispatch checklist: document that must travel with the goods and e-way bill where needed (CGST rules 138, 138A); ch19: responsibility for returns stays with the business (CGST s.48(3)). | IMPLEMENTED |
| TAX-03–19 | Invoice series wording (rule 46(b)); HSN or service code and reverse charge in checks and prompt; credit notes for refunds, settlements and write-offs; TDS on short payments and a TDS row in the division of work; cash-limit and MSE-payment income-tax pointers (secondary sources only, worded as "ask your accountant"); input tax credit conditions; stock losses; import of services from foreign vendors; record retention; Key Facts Statement; before-tax comparison; rounding; "Sent to accountant" status; glossary (credit note, e-way bill, input tax credit, TDS). Chapter-3 takeaway aligned with TAX-03. | IMPLEMENTED |
| LEG-01–02 (must-fix) | DPDP breach duty to the Board and each affected person (72-hour detailed report under the Rules once in force); CERT-In 6-hour reporting under the 28 Apr 2022 directions, including sole proprietorships per CERT-In's FAQ. | IMPLEMENTED |
| LEG-03–22, LEG-24 | DPDP Rules phases (no calendar dates), no general MSME exemption, s.43A note, children's data, vendor responsibility, notice language, rights, retention check, 90-day grievance ceiling; MSMED 45-day ceiling, 15-day default, three times bank rate, Facilitation Council; E-Commerce Rules on reviews; NCH 1915; WhatsApp opt-in policy; TRAI regulations named (text not read); CCPA guidelines; 1930 helpline and counter card; employment-law pointer; inactive-customer deletion; staff details in policy; tutorial vendor-setting wording; references 4–8 added; source register I5–I21 updated. | IMPLEMENTED |
| LEG-23 | Trademark sentence added to the EB010 disclaimer. The rights-holder name for the copyright line is not set: it depends on the owner's imprint decision. | OPEN (owner: imprint and rights holder) |
| EB010-gate | 119 rendered pages; 112 confirmed (strict 104); eight short pages re-adjudicated on the new hash; EPUBCheck 0/0; ZIP and manifest OK; fixtures 118/118. Arithmetic unchanged (62/62). | IMPLEMENTED |
| Note | Points resting only on secondary sources (TAX-07, TAX-09, part of TAX-13; TRAI) carry no legal figure and direct the reader to the accountant or the official text. | RECORDED |

## Q32 — title research complete (2 Dec 2026): owner decision needed
Research: ebooks/TITLE_RESEARCH_2026-12-02.md, with 5–6 dated competitor titles per book (India and global), a recommended title and subtitle, and one alternative.
Current titles are kept until the owner decides; renaming affects the cover, book.json, cross-references and the bundle listing together.
Recommended titles in short:
- EB001: Using AI in Your Small Business
- EB002: Running a Business Alone with AI (in India, "One Person Company" is a legal company type)
- EB003: 100 AI Workflows for Small Business (the subtitle "Tested" was already corrected to "Step-by-Step", because the prompts are untested)
- EB004: Small Business Marketing with AI
- EB005: Sales and Customer Service with AI for Small Teams
- EB006: Small Business Bookkeeping with AI
- EB007: Small Shop Operations with AI
- EB008: The Entrepreneur's Working Day with AI
- EB009: No-Code AI Automation for Small Business
- EB010: AI for Indian MSMEs

| ID | Question | Provisional default | Status |
|---|---|---|---|
| Q32-OWNER | Adopt the recommended titles (all, some or none)? | Keep current titles until the owner answers (EB003 subtitle correction stays because it fixes a false claim) | OPEN (owner) |
| Q-XREF | Cross-references between books by code ("EB001") vs by title | Use full titles in reader-facing text (applied centrally after the reviews) | PROVISIONAL DEFAULT |

## Producer implementation — 2 Dec 2026, Q37 page and claim review of EB001–EB010 (AI review, owner decision)
| ID | Implementation and evidence | Status |
|---|---|---|
| Q37 | Every page of all ten books was viewed at 75 dpi, two pages per image (no sampling), one AI reviewer per book. Brief: prompts/Q37_PAGE_AND_CLAIM_REVIEW_BRIEF.md; reports: reviews/2026-12-02_PAGE_REVIEW_EB001.md … EB010.md. About 240 findings were fixed across the set (counts per book are in each review report): contradictions (several in my own expansion text, e.g. the EB008 capacity example, the EB002 sample week, the EB005 plan table, the EB009 cost formula), wrong cross-references, internal production wording in reader text, broken lists and tables, stranded headings, diagram text, and unsupported generalisations. | IMPLEMENTED |
| Q37-builder | Found during review and fixed centrally: the contents page listed no chapters and the EPUB merged all chapters into one file (layout wrapper); internal imprint and test-sheet lines on the front matter; prompt library file names. Page classifier no longer treats a contents page as the first chapter. | IMPLEMENTED |
| Q-CLAIMS | Every claim-bearing sentence in all ten registers is now VERIFIED (dated primary or official source), QUALIFIED, the book's own METHOD, or a labelled example; per-book qa/claim_verification.json; all registers show Status: COMPLETE. | IMPLEMENTED |
| Q36 | Whitespace accepted after the readable review: remaining part-empty pages come from tables or prompt boxes kept whole; no padding or smaller type used. | IMPLEMENTED |
| GATE-FINAL | Final rebuild of all ten books: confirmed substantive pages EB001 114, EB002 104, EB003 107, EB004 103, EB005 101, EB006 103, EB007 103, EB008 103, EB009 108, EB010 113 (all PASS; 90 short pages visually adjudicated, 3 excluded in EB001). EPUBCheck 0/0 for all; ZIPs and manifests OK; workbook fixtures 118/118. | IMPLEMENTED |
| Q-XREF | Cross-references between books use full titles in reader text. | IMPLEMENTED |
| OPEN (owner) | Q32 titles; LEG-23 rights holder / imprint; USD price; publication approval. | OPEN |
| BLOCKED | Live prompt tests (no model access), real-device and Kindle Previewer tests (no device or tool here). | BLOCKED |

## Owner decisions — 2 Dec 2026 (answer "1, 2, 3, 4 all yes" and the follow-up choices)
| ID | Decision | Status |
|---|---|---|
| Q32-OWNER | Adopt the recommended titles and subtitles for all ten books. | OWNER_DECIDED, IMPLEMENTED |
| LEG-23 / imprint | Copyright © 2026 Sharayu Gaigole; published by the author, no separate imprint name. | OWNER_DECIDED, IMPLEMENTED |
| USD price | Set of 10: $29.99 list, $9.99 offer (INR remains ₹2,000 list, ₹499 offer). | OWNER_DECIDED |
| Publication | Authorised by the owner. Uploading needs the owner's store accounts (for example KDP, Google Play Books, Gumroad or Instamojo); nothing was uploaded and no credential was requested here. | OWNER_DECIDED; upload pending (owner accounts) |

Titles changed:
- EB001: AI for Small Business Owners → **Using AI in Your Small Business** — A Practical Guide to Choosing Tools, Writing Prompts, Protecting Data and Measuring Results
- EB002: The One-Person AI Company → **Running a Business Alone with AI** — Roles, Weekly Routines, Quality Checks and a Ninety-Day Setup for the Solo Owner
- EB003: 100 Practical AI Workflows for Business → **100 AI Workflows for Small Business** — Step-by-Step Recipes Across Ten Business Functions, Each with a Human Check and One Measure
- EB004: AI Marketing Playbook → **Small Business Marketing with AI** — A System for Audience, Offer, Content, Channels and Measurement, with a 90-Day Plan
- EB005: AI-Powered Sales & Customer Service → **Sales and Customer Service with AI for Small Teams** — Lead Routing, Qualification, Handoffs, Service Standards and Quality Checks
- EB006: AI for Accounting & Business Finance → **Small Business Bookkeeping with AI** — Document Capture, Bank Reconciliation and a Month-End Close, Reviewed with Your Accountant
- EB007: AI Automation for Retail Businesses → **Small Shop Operations with AI** — Stock, Reordering, Pricing Guardrails and Store, Online and Marketplace Sales, with Owner Approvals
- EB008: AI Productivity for Entrepreneurs → **The Entrepreneur's Working Day with AI** — A Personal Productivity System: Time Audit, Capture, Focus, Checked Delegation and Monthly Review
- EB009: AI Business Automation Without Coding → **No-Code AI Automation for Small Business** — A Platform-Neutral Method to Design, Test and Maintain Workflows with Data Checks, Error Handling and Human Approval
- EB010: AI Implementation Guide for Indian MSMEs → **AI for Indian MSMEs** — An Owner's 90-Day Plan: Local Languages, Phone and Messaging Sales, GST-Ready Records, Payment Reconciliation and DPDP Act Data Duties

Implementation: book.json and the EB001 builder updated; every cross-reference between books uses the new titles; front covers redesigned so long subtitles do not overlap the rule, and every front cover now prints the author, Sharayu Gaigole (it was missing from the covers).
