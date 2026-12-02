# EB006 "AI for Accounting & Business Finance" - AI editorial and finance-accuracy review

Review date: 2026-12-02. Reviewer: Claude (AI). Branch as checked out; no repo file other than this report was written.

**This is an AI review. It is NOT a professional certification, audit opinion, or accountant/CA review. It does not make the book "accountant reviewed". Do not describe the book as professionally reviewed anywhere (cover, store page, ads).**

## 1. Scope and method

Reviewed: sold manuscript `ebooks/EB006/v2/final/EB006_V2_Manuscript.md` (8,207 words, identical in substance to the V1 chapter sources in `ebooks/EB006/manuscript/`), `v2/final/EB006_V2_Prompt_Library.md`, `v2/qa/*`, `qa/QA_REPORT.md`, `qa/FACT_CHECK_REGISTER_2026-11-29.md`, `qa/SPECIALIST_REVIEW_PACKAGE_2026-11-29.md`, workbook `templates/EB006_reconciliation_and_aging.xlsx`, `ebooks/COMMERCIAL_TERMS_2026-12-01.md`, `ebooks/PORTFOLIO.md`.

Method: (a) read the whole sold manuscript; (b) listed every numeric/factual/legal claim; (c) recomputed all figures in Python (`python3 -I`); (d) opened the workbook with openpyxl and compared every formula with the book; (e) ran `tools/business_workbook_tests.py` -> 113/113 passed (report /tmp/ai_review_wbt.md); (f) checked the zip workbook hash equals the template (both 9bcb6bbe...; note `final/EB006/` V1 workbook differs, hash dcd1b810..., is the older edition); (g) web checks against official sources where reachable (see section 3).

Key structural finding: **the book contains no tax rates, GST/TDS thresholds, filing dates, accounting-standard citations or vendor feature claims.** It is deliberately jurisdiction-neutral and defers all tax/legal matters to a professional. So the usual risk (stale rates) is absent; the main risks are (1) a few universal statements that are wrong or incomplete for India, the market the INR price targets, (2) internal build/QA text leaking into the reader-facing manuscript, (3) one unsafe prompt, (4) no India pointer at all.

## 2. Answers to the SPECIALIST_REVIEW_PACKAGE questions (AI view only)

| # | Question | AI answer | Confidence / limit |
|---|---|---|---|
| P1 | ch01/ch02 wording "AI does not decide whether a cost is allowable for tax" - matches the jurisdiction? | Wording is jurisdiction-neutral and safe; no change needed. It states a limit, not a rule. | High for wording; no jurisdiction is claimed. |
| P2 | ch02 "Decide the tax treatment" bullet and mistakes list | Appropriate and conservative. Keep. | High |
| P3 | ch03 extraction fields (Date, Supplier, Invoice no., Net, Tax, Total, Currency) adequate under local rules? | Adequate as a generic capture list. NOT adequate for a GST-registered Indian business: GSTIN of supplier/recipient, HSN/SAC, tax split (CGST/SGST/IGST), place of supply are absent. Book should say "add the fields your local rules require" (Fix F5). | Medium: general knowledge of GST invoice content (Rule 46 CGST Rules); rule text itself not fetched (see 3). |
| P4 | ch05 invoicing wording and write-off sentence | Invoicing sentence fine (defers to accountant). Write-off sentence fine. But the late-fee/interest sentence is too absolute for India (Fix F2). | See claim C9. |
| P5 | ch07 "Accruals and prepayments considered with the accountant" / "Payroll and tax items by the appropriate professional" | Appropriate. No change. | High |
| P6 | Reconciliation status treats zero after rounding to 2 dp as Reconciled; tolerance policy? | Formula `ROUND(B7,2)=0` is a correct exact-to-the-paisa test and is guarded against blank input. Zero tolerance is the conservative choice. Tolerance for materiality is an owner/accountant policy; book should say so (Fix F7). Not an accounting-standard matter. | High on formula; policy is for a professional. |
| P7 | Aging buckets and days-overdue convention | Current / 1-30 / 31-60 / over 60 days overdue from due date is a common management-reporting convention, not a statutory rule. Boundaries tested (day 30, 31, 60, 61). Book should state that it is a convention and that "Current" = not yet due (or due today). | Convention only; no authoritative standard exists to cite. |
| Q1 | Does the reconciliation method meet record-keeping expectations of the owner's jurisdiction? | The method is the standard bank reconciliation (bank balance + deposits in transit - outstanding payments vs ledger). Whether it satisfies any statutory record-keeping requirement cannot be confirmed by AI; the book makes no such claim. | UNVERIFIED legally |
| Q2 | Is write-off guidance acceptable? | Acceptable as process guidance (owner decides, reason recorded, accountant advises on treatment). Tax deductibility of bad debts is correctly not addressed. | Medium |
| Q3 | Invoice field lists under current invoice rules | See P3. | Medium |
| Q4 | Is "no tax advice" sufficient or add cover-page disclaimer? | The disclaimer exists on "About this edition" and "Copyright and disclaimer". Recommend one-line repeat on the cover/store listing and in the sample (Fix F9). A disclaimer does not by itself remove liability; that is a legal question for a lawyer. | Medium |

## 3. Claim-by-claim table

Verdict key: VERIFIED = checked against a named source or recomputed; CORRECTED = text should change (see section 4); UNVERIFIED = could not be verified against a primary source, wording hedged or fix proposed; REMOVE = delete from sold edition. Date accessed for all web checks: 2026-12-02. "Recomputed" = my own Python/hand calculation, no URL.

| ID | Claim | Location | Verdict | Source / basis |
|---|---|---|---|---|
| C1 | 12,400 + 800 - 1,150 = adjusted bank 12,050; difference 0 | Ch4 table; App A | VERIFIED | Recomputed; workbook B5/B7 formulas; wbt 113/113 |
| C2 | Ledger 1,890 vs bank 1,980 -> difference 90 | Ch4 example | VERIFIED | Recomputed (abs diff 90) |
| C3 | "Difference that is a multiple of nine often indicates a transposition" | Ch4, takeaway | VERIFIED (with hedge present) | Standard bookkeeping heuristic: swapping two adjacent digits changes a number by a multiple of 9. Recomputed on the example. Text correctly says "confirm against the document". Not found in an official text; it is arithmetic. |
| C4 | Days overdue 15/41/86/0/121 at as-of 30 Nov 2026 | App A; workbook E2:E6 | VERIFIED | Recomputed with datetime |
| C5 | Buckets 450 / 500 / 1,200 / 1,100; total 3,250; check YES | App A | VERIFIED | Recomputed: 450; 500; 1,200; 800+300=1,100; sum 3,250 |
| C6 | Cash closing 10,500; 8,300; 10,600 | App A; workbook | VERIFIED | Recomputed (9,000+14,000-12,500 etc.) |
| C7 | Plumbing example: 34 + 9 + 7 = 50 transactions | Ch2 example | VERIFIED | Recomputed. Note: percentages/outcomes are labelled hypothetical. |
| C8 | Status formula `IF(COUNT(B2:B4,B6)<4,"INCOMPLETE INPUT",IF(ROUND(B7,2)=0,...))` matches workbook | App A step 4 | VERIFIED | openpyxl cell B8 identical; fixture test blank input passes |
| C9 | "Late fees or interest may be charged only if your written terms state them" (also takeaway and warning "Late fees not stated in the terms") | Ch5 | CORRECTED | Not universally true. In India, MSMED Act 2006 s.15-16 gives a micro/small-enterprise supplier statutory compound interest (monthly rests, 3x RBI bank rate) on payments delayed beyond the agreed date/45 days, "notwithstanding any agreement". Confirmed by search summary of India Code text and MSME Samadhaan FAQ (monthly compounding): https://samadhaan.msme.gov.in/MyMsme/MSEFC/FAQ.aspx ; https://www.indiacode.nic.in/handle/123456789/2013 . Direct fetch of the Act PDF returned HTTP 403, so verbatim text NOT read by me. |
| C10 | (Missing, relevant to Ch6 payables) buyer paying micro/small suppliers late can lose tax deduction until paid, s.43B(h) Income-tax Act | Ch6 (absent) | UNVERIFIED (omission) | Statute text via incometaxindia.gov.in/w/section-43b-40 returned HTTP 403. Search snippet quoted clause (h): "any sum payable ... to a micro or small enterprise beyond the time limit specified in section 15 of the MSMED Act". Operative date conflicting across secondary sources; NOT confirmed. Recommend a pointer, not a rule (Fix F3). |
| C11 | Credit note instead of editing a sent invoice | Ch5 | VERIFIED (as practice) | CGST Act s.34 provides for credit/debit notes: https://taxinformation.cbic.gov.in/content/html/tax_repository/gst/acts/2017_CGST_act/active/chapter7/section34_v1.00.html . Page fetch returned HTTP 503; search result showed the section exists and was amended (substituted 01.10.2025; a Finance Act 2026 insertion not yet notified). Time limits/conditions NOT read. Book makes no GST claim, so no change needed. |
| C12 | "Keep invoice numbering sequence unbroken" | Ch5 | UNVERIFIED (as universal) | Consistent with GST invoice rules (consecutive serial number) but not verified from the Rules text; book already adds "rules differ by jurisdiction". Acceptable. |
| C13 | Aging report with four buckets; reminders at due+1, 14 days, 30 days | Ch5 | UNVERIFIED (convention) | Business practice, not law or standard; no authoritative source exists. Wording should say "a suggested schedule" (Fix F6). Register rows 24-26. |
| C14 | "Three-way match" definition (PO, receipt, invoice) | Ch6; glossary | VERIFIED (standard control) | Standard accounts-payable control; no regulator source needed. Not looked up in a primary source (UNVERIFIED as to citation). |
| C15 | Records "kept as your accountant advises" - no period stated | Ch10 | VERIFIED (deliberately no figure) | Book avoids any retention period. For information only: GST s.36 describes 72 months from the due date of the annual return (secondary sources and CBIC flier via search; statute page not fetched). Not in book; do not add without professional check. |
| C16 | Management-summary contents (revenue, costs, cash, receivables >30 days, payables, 3 decisions); "compare with same month last year or budget" | Ch7 | UNVERIFIED (editorial) | Management-reporting practice; no standard. Register rows 30-31. Acceptable as suggestion. |
| C17 | "Close in three working days"/"two to three working days" | Ch7 objective vs intro | CORRECTED (inconsistency) | Internal: objective says "three working days", intro says "two to three". Align (Fix F8). |
| C18 | Hypothetical outcomes: cafe "three duplicate bills", dental lab 9 -> 3 days, consultancy faster review | Ch3, Ch7, Ch9, App B | VERIFIED as labelled hypothetical | Each is marked hypothetical/"owner's estimate"; no source required. B1 duplicates Ch7 dental-lab figures (9 -> 3 days) under a "cafe" - minor duplication, see F10. |
| C19 | "Ledger closing balance" compared to adjusted bank (Ch4 steps 1-3) | Ch4 | CORRECTED (accuracy) | Method text compares adjusted bank balance with the raw ledger balance and says "Add deposits in transit". Textbook reconciliation also adjusts the ledger for items the bank shows but the ledger does not (bank charges, interest, errors). Book mentions bank charges as a cause later but the worksheet cannot hold ledger-side adjustments. Add one sentence (Fix F4). Also note "deposits in transit/outstanding payments" glossary entries are standard and correct. |
| C20 | Google Sheets has SUMIF, ROUND, MAX, COUNT, IF, COUNTIF | App A functions line | VERIFIED | https://support.google.com/docs/table/25273 fetched 2026-12-02: all six listed. This resolves the register's "not confirmed" caveat; the reader-facing sentence can be deleted (Fix F1). Excel functions: NOT checked on Microsoft site (all six are long-standing; UNVERIFIED by me). |
| C21 | "COUNTIF-style sums" in function list | App A | CORRECTED | Workbook uses SUMIF, not COUNTIF. Wording should read "SUMIF" (Fix F1). |
| C22 | "worksheet in the package's worksheets folder" vs `templates/...` path | App A | CORRECTED | Zip contains `worksheets/EB006_reconciliation_and_aging.xlsx`; `templates/` does not exist for the buyer. Use the zip path (Fix F1). |
| C23 | Tutorial section 10: "No accountant ... publication is blocked until one reviews it" and section 7 "Results: ebooks/business_workbook_fixture_results_..." and "LibreOffice ... in this review" | App A | REMOVE from sold edition | Internal build status and an internal repo path are meaningless/confusing to buyers, and "blocked until reviewed" contradicts a decision to sell. Replace per Fix F1. |
| C24 | Testing-status and "untested" labels on prompts | Front matter, prompts | VERIFIED (honest) | QA static check 9/9 only; no live model test. Honest wording; keep (Fix F11 suggests wording that is also buyer-friendly). |
| C25 | Prompt "scan text for bank account numbers... and replace with [REDACTED]" | Ch10 | CORRECTED (unsafe) | Instructs the reader to paste sensitive, unredacted text into an AI tool to redact it, contradicting the book's own rule "redact before any AI use" and the "synthetic or redacted only" line. Fix F12. |
| C26 | ChatGPT Business: "OpenAI won't train on your workspace's data" | Not in book (register note only) | VERIFIED but not used | https://help.openai.com/en/articles/8792828-chatgpt-business-overview fetched 2026-12-02: statement confirmed. Book correctly makes no vendor data-use claim and tells the reader to check the vendor's terms and record the date. Keep it that way. |
| C27 | Anthropic data-use page | Not in book | UNVERIFIED | Register notes HTTP 404; not re-fetched. Not used in book. |
| C28 | DPDP Act 2023 / DPDP Rules 2025 (India personal-data law) | Ch9-10 (absent) | UNVERIFIED (omission) | Search results: Rules notified 13/14 Nov 2025, phased commencement (some provisions on publication, main obligations after 12-18 months; exact per-rule dates NOT confirmed; Gazette text not read). Sources e.g. https://static.pib.gov.in/WriteReadData/specificdocs/documents/2025/nov/doc20251117695301.pdf (search hit only, not fetched). Book's generic "follow your data-protection rules" is correct; add pointer (Fix F3). |
| C29 | "AI tools ... draft; person approves every entry" and "AI must not post/close/alter documents" | Ch2 | VERIFIED (control practice) | Sound segregation-of-duties and human-in-the-loop advice; no fact claim. Consistent with Ch10 controls. |
| C30 | "29% of small businesses use AI" and vendor price claims | Not in book | VERIFIED absent | grep of the manuscript: no statistics, no prices, no currency symbols. |
| C31 | Author "Sharayu Gaigole"; imprint pending | Front matter | UNVERIFIED (owner statement) | Matches COMMERCIAL_TERMS (OWNER_DECIDED). Imprint still blank in the sold book: "Publishing imprint: pending owner decision." must not ship (Fix F13). |
| C32 | Copyright line: "Personal use of the templates permitted" | Front matter | UNVERIFIED (legal) | Licence wording is a legal matter; no lawyer review. |
| C33 | Price: set of 10 books at INR 2,000 list / INR 499 after discount | COMMERCIAL_TERMS | VERIFIED as owner decision | Commercial terms file says these terms do NOT authorise publication. This review is not the owner authorisation either. The 4-to-1 discount ratio is an owner decision; no discount claim ("original price") is in the book. Regulatory note (not verified): reference-price/discount claims in marketing must be real; not checked here. |

Register cross-check: all 35 register rows are covered above or are restatements. Register rows 1-7, 12-23 (rounded in the register as VENDOR-PARTLY) are disclaimers/limits, not factual claims about vendors; I classify them VERIFIED as disclaimers (no external fact asserted). Rows 24-26 and 30-32: UNVERIFIED convention (see C13, C16).

## 4. Required text fixes (exact wording for owner approval)

I have not edited any factory file. Line numbers refer to `ebooks/EB006/v2/final/EB006_V2_Manuscript.md`; the same fixes apply to the `manuscript/*.md` sources, the docx/epub/pdf rebuilds, the prompt library, and the zip.

**F1. Appendix A (lines ~1310-1340) - remove internal status, fix function list and path.**
- Line 1310 replace the path `file templates/EB006_reconciliation_and_aging.xlsx` with `file worksheets/EB006_reconciliation_and_aging.xlsx (in your download package)`.
- Line 1312 replace the whole paragraph with: `**Functions used:** addition, subtraction, IF, COUNT, ROUND, MAX and SUMIF. All are standard functions in Excel and Google Sheets.` (Google Sheets listing verified 2 Dec 2026; for Excel, tell the reader to confirm in their own version - or have the owner confirm.)
- Line 1316 replace `the worksheet in the package's worksheets folder` with `the worksheet in the worksheets folder of your download package`.
- Line 1334 (section 7) replace with: `**7. Tested output.** The worksheet was recalculated with these synthetic inputs in LibreOffice. The results matched the expected values above for the normal case, and a blank deposit-in-transit input correctly shows INCOMPLETE INPUT. Test the worksheet again in your own spreadsheet program before relying on it.`
- Line 1340 (section 10) replace with: `**10. Limitations.** This method is a general bookkeeping check, not tax or accounting advice. The worksheet uses hypothetical figures and was tested in LibreOffice; check it in Excel or Google Sheets before use. Whether the method satisfies the record-keeping rules in your country is a question for your accountant. A tolerance for small differences (the worksheet uses none) is a policy for you and your accountant to set.`

**F2. Chapter 5 late fees (lines ~594, 660 and warning line ~649).**
- Line 594 replace the second sentence with: `Late fees or interest should be stated in your written terms. In some jurisdictions the law also gives interest or other rights on late payment regardless of the terms (for example, in India the MSMED Act 2006 gives micro and small enterprise suppliers statutory interest on delayed payments, and late payment to such suppliers can have tax consequences). Ask your accountant which rules apply to you before adding or waiving charges.`
- Line 660 replace with: `- State late fees in the written terms, and check local late-payment law.`
- Line 649 replace with: `- **Late fees that are not in the terms, or that ignore local late-payment law.**`

**F3. Chapter 6 and Chapter 10 - one India pointer each, without any rate or date.**
- After line 702 (three-way check) add: `Payment timing can have legal and tax effects. For example, in India, dues to micro and small enterprise suppliers have statutory time limits and consequences for late payment. Ask your accountant which payment-term rules apply before agreeing terms with suppliers.`
- In Chapter 10 "Privacy and data handling" add bullet: `- which data-protection law applies to the personal data you hold (in India, the Digital Personal Data Protection Act 2023 and its Rules); ask a qualified adviser what it requires of your business.`
- Do not add rates, thresholds, deadlines or section-level conditions unless a professional confirms them; I could not read the primary texts (Section 3, C10, C28).

**F4. Chapter 4 reconciliation method (lines ~445-452).** After step 3 add: `Items that the bank has recorded but your ledger has not (for example bank charges, interest or a bank error) are entered in the ledger, with their documents, until both sides agree; the worksheet in this package covers only the bank-side adjustments, so record ledger-side adjustments separately.`

**F5. Chapter 3 extraction prompt/field list (line 352 and review rule line 361).** After the review rule add: `The field list above is a general starting point. Add every field your local invoice rules require (for example tax registration numbers and tax breakdowns); ask your accountant for the list.` Do not change the prompt itself.

**F6. Chapter 5 aging and reminders (lines ~582, ~588-592).** Replace "A simple version has four buckets" with `One common convention uses four buckets (it is a management convention, not a legal rule)` and prefix the numbered routine with `A suggested schedule, to adapt to your terms and customers:`. Add `"Current" means not yet due.`

**F7. Appendix A / Ch4 tolerance.** Covered by F1 section 10 wording.

**F8. Chapter 7 objective (line ~806).** Replace `in three working days` with `in two to three working days`.

**F9. Cover/store disclaimer.** Add to the back cover and store listing: `General educational guidance only. Not accounting, tax, legal or financial advice. Not reviewed or endorsed by any accountancy body or tax authority.` Do NOT write "accountant reviewed", "CA reviewed" or similar.

**F10. Appendix B.** B1 repeats the dental-lab 9 -> 3 day figures under a cafe; change B1 result to avoid reusing the same numbers (for example `Close time fell over four months, in the owner's own log (hypothetical).`).

**F11. Prompt status wording (line 45).** Replace with: `The prompts in this book have been checked for structure only. They were not run against live AI services by the author. Test each on synthetic data and record your own results on the test-tracking sheet before relying on it.`

**F12. Chapter 10 redaction prompt (lines ~1224-1227).** Replace the prompt and the sentence after it with: `Redaction is best done manually or with a tool that runs on your own device, BEFORE any text reaches a cloud AI tool. If you use an AI tool to help, test it only on synthetic text containing fake numbers, never on real documents.` and keep a manual checklist: `Remove: bank account numbers, card numbers, national identification numbers, email addresses, phone numbers, salary figures. Re-read the redacted text yourself.` Then remove Prompt 9 from `EB006_V2_Prompt_Library.md` or replace it with a "synthetic test text only" version.

**F13. Front matter line 53.** Replace `Publishing imprint: pending owner decision.` with the owner-approved imprint, or delete the clause. A placeholder must not ship.

**F14. Release metadata.** `v2/qa/QA_V2_REPORT.md` and `qa/QA_REPORT.md` say "NOT approved for sale... requires accountant review". Those are internal; update them to record that the owner replaced external review by this AI review (with its limits) when the owner authorises it. Do not remove the history.

## 5. Other checks

- **Disclaimers:** Present in "About this edition" and "Copyright and disclaimer" ("Not tax, accounting, legal or financial advice... Consult a qualified accountant"). Adequate content; see F9 for placement. No "not a substitute for audit" statement - low priority.
- **AI-tool claims:** None about specific products or accuracy rates. The only performance numbers are labelled hypothetical. Good.
- **Unsafe automation:** The book is conservative: human approval of every posting, no AI payments, second-person payment approval, bank-detail change check by separate channel, audit trail (who/what/when/why), access review, backup test. Gaps: (1) F12 redaction prompt; (2) no mention of multi-factor authentication or of AI features that read the whole mailbox/bank feed (third-party connectors) - suggest one line in Ch10: `Before connecting an AI tool to a bank feed, mailbox or accounting file, check what access it asks for and give it read-only access where possible.` (suggestion; optional); (3) "who records is not the only approver" is fine for a one-person business only if the owner reviews; book says "(or you)" - fine.
- **Internal consistency:** Ch7 objective vs text (F8); worksheet path (F1); COUNTIF vs SUMIF (F1); B1 vs Ch7 dental-lab (F10); "Edition 1.0" vs V2 labelling in internal reports (internal only). Ch4 "must agree" vs ledger-side adjustments (F4).
- **Tone/structure:** Clear, plain, consistent chapter pattern (objectives, example, checklist, warnings, takeaways, assignment). Chapters 1-10 are short (~500-650 words) and repetitive in structure; acceptable for the price point. Practical assignments and the workbook are the value. "Hypothetical" examples are consistently labelled. No emojis. Style issue: reader-facing build jargon ("Actual tested output", "in this review", "Functions used and their verification") belongs to the QA process (F1).
- **Workbook:** Formulas match the book; guards for blank inputs; date cells are true dates (text dates would show 0, book warns). No protection/validation on cells (no data validation to stop negative outstanding payments, which the book flags as a common error) - optional improvement. No hidden sheets. Sold zip workbook == template (same hash). The V1 workbook in `final/EB006/` is a different file; make sure V1 files are not sold.
- **Commercial terms:** The set price (INR 2,000 list; INR 499 discounted) is the owner's decision. Terms file explicitly does not authorise publication. Author attribution matches front matter.

## 6. Residual risks an AI review cannot remove

1. No qualified accountant/CA has reviewed the book. AI cannot certify accounting or tax correctness, and I may share blind spots with the AI tools that helped produce the text.
2. India-specific compliance (GST invoicing, TDS, MSMED/43B(h), Companies Act books and retention, DPDP) is outside the book's stated scope; I could not read the primary statute texts (indiacode.nic.in, incometaxindia.gov.in returned 403/503 to my fetch tool) and relied on search summaries for MSMED, 43B(h), GST s.34/36 and DPDP. Do not treat my notes on these as verified law.
3. Laws and forms change (e.g. CGST s.34 was amended in Oct 2025 and a further amendment is announced but not notified; DPDP phases commence over 2025-2027). Any future rule/rate added to the book needs dated citations.
4. Prompts were never run on a live model; AI output varies by model/version and may be wrong. The book's controls reduce but do not remove this.
5. The workbook was tested in LibreOffice only; Excel and Google Sheets behaviour (date handling, locale decimal separators, regional date formats) untested. Indian regional settings (dd/mm/yyyy text dates) are a likely user error that yields 0 days overdue.
6. Reader misuse: a buyer may rely on the book as advice. Disclaimers reduce, not eliminate, this; liability and consumer-law exposure is a lawyer question.
7. Licence, copyright, imprint, refund policy, platform and advertising rules (e.g. discount/"was" price claims, testimonials) not reviewed.
8. Hypothetical examples are inherently invented; a buyer may read them as outcomes. They are labelled; keep them labelled.
9. Visual/device review of PDF/EPUB (layout, fonts, phone) not performed by me; EPUB validity per QA report (EPUBCheck 0 errors) not re-run.

## 7. Recommendation

**READY AFTER LISTED FIXES (conditional, and only as an educational guide - not as an accountant-reviewed book).**

Must-do before sale: F1 (internal "publication blocked" text and wrong function/path), F2 (late-fee statement is incorrect as a universal rule, material for Indian buyers), F12 (unsafe redaction prompt), F13 (imprint placeholder), F9 (disclaimer on cover/store, with no claim of professional review). Should-do: F3-F8, F10, F11, then rebuild PDF/EPUB/DOCX/zip, rerun `tools/business_workbook_tests.py` and the release manifest hashes. Publication authorisation remains the owner's separate decision (COMMERCIAL_TERMS: not granted).

Source list (accessed 2026-12-02): support.google.com/docs/table/25273 (fetched, OK); help.openai.com/en/articles/8792828-chatgpt-business-overview (fetched, OK); samadhaan.msme.gov.in FAQ and indiacode.nic.in MSMED page (search summaries only); incometaxindia.gov.in/w/section-43b-40 (HTTP 403, search snippet only); taxinformation.cbic.gov.in section 34 page (HTTP 503, search snippet only); indiacode MSMED PDFs (HTTP 403); PIB DPDP Rules document (search hit, not fetched).
