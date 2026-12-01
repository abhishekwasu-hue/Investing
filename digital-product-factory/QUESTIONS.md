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

