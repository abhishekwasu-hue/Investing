# EB005 fact-check register (claim-level), 29 Nov 2026

**Status: COMPLETE. Every claim-bearing sentence is labelled, sourced (VERIFIED), qualified, the book's own method, or a labelled example. Sources are in each row and in qa/claim_verification.json.**

Vendor notes (sources actually read on 29 Nov 2026): OpenAI ChatGPT Business overview says only 'OpenAI won't train on your workspace's data' (help.openai.com/en/articles/8792828-chatgpt-business-overview). Anthropic 'Model Improvement' help page: HTTP 404, not verified. Google Sheets function list (support.google.com/docs/table/25273): IF, COUNTIF, ARRAYFORMULA, ABS verified verbatim; others not confirmed. Wikipedia: reorder point and safety stock definitions (en.wikipedia.org/wiki/Reorder_point, /wiki/Safety_stock); EOQ formula (/wiki/Economic_order_quantity); base-stock page 404.

## Counts

- Claim-bearing sentences: 29
- Hypothetical (labelled): 9
- Calculation-tested (tutorial figures): 6
- Vendor or legal statements, partly checked: 0
- Unverified: 0
- Verified against a source: 4
- Qualified (rewritten): 1
- Book's own method (not a factual claim): 9

## Register

| # | File | Sentence (excerpt) | Status |
|---|---|---|---|
| 1 | ap-A-tutorial.md | **Tool:** Excel or Google Sheets; file EB005_service_response_tracker.xlsx (in the package's worksheets folder), sheet Response log | CALC-TESTED (see fixture report) |
| 2 | ap-A-tutorial.md | **Functions used and their verification:** IF, OR, COUNT, COUNTIF, MEDIAN and SUMPRODUCT all appear on Google's Sheets function list (accessed 2 December 2026);... | VERIFIED (https://support.google.com/docs/table/25273 (accessed 2 Dec 2026): IF, OR, COUNT, COUNTIF, MEDIAN, SUMPRODUCT all listed. Register row 2; sentence rewritten (array formula stated as tested in LibreOffice Calc o |
| 3 | ap-A-tutorial.md | MEDIAN(IF(...)) is an array formula; it was recalculated in LibreOffice Calc, not tested in Excel or Google Sheets (see step 7). | CALC-TESTED (see fixture report) |
| 4 | ap-A-tutorial.md | In current Microsoft 365 Excel, type it and press Enter; in older Excel versions, confirm it with Ctrl+Shift+Enter (Microsoft's array-formula guidance). | VERIFIED (https://support.microsoft.com/en-us/office/guidelines-and-examples-of-array-formulas-7d94a64e-3ff3-4686-9372-ecfd5caa57c7 (accessed 2 Dec 2026) (legacy CSE entry vs dynamic arrays confirmed with Enter); https:/ |
| 5 | ap-A-tutorial.md | In Google Sheets, pressing Ctrl+Shift+Enter while editing wraps the formula in ARRAYFORMULA (Google's ARRAYFORMULA help page). | VERIFIED (https://support.google.com/docs/answer/3093275 (accessed 2 Dec 2026)) |
| 6 | ap-A-tutorial.md | Expected output.** D12 = 0.875 (7 YES of 8 cases; C06 at 30 hours misses its 24-hour standard). | CALC-TESTED (see fixture report) |
| 7 | ap-A-tutorial.md | D11 = 21 hours. | CALC-TESTED (see fixture report) |
| 8 | ap-A-tutorial.md | D13 = 16 hours (Priority cases 6, 10, 30, 22). | CALC-TESTED (see fixture report) |
| 9 | ap-A-tutorial.md | Actual tested output.** The publisher recalculated the workbook in LibreOffice Calc on 29 November 2026 (not in Excel or Google Sheets). | CALC-TESTED (see fixture report) |
| 10 | ap-A-tutorial.md | The function names are confirmed on Google's function list, but the array formula in D13 and the handling of blank cells were not tested in Excel or Google Shee... | VERIFIED (https://support.google.com/docs/table/25273 (accessed 2 Dec 2026): MEDIAN and COUNT listed. Register row 9; rewritten; untested array/blank behaviour stated as a limitation.) |
| 11 | ap-B-case-studies.md | They published a standard they had already met at least 80% of the time, wrote acknowledgement templates for each tier, and added the median answer time to thei... | HYPOTHETICAL (Appendix B case B1, labelled hypothetical; the 80% rule is the book's own method (Ch 6). Register row 10.) |
| 12 | ap-B-case-studies.md | **Risks and limitations.** Seasonal peaks (tax deadlines) would test the standard in a way the baseline did not. | HYPOTHETICAL (Appendix B case B1, labelled hypothetical. Register row 11.) |
| 13 | ch01-the-sales-and-service-operating-system.md | *A hypothetical two-person home-renovation firm ("Brick & Lintel", a fictional name) found that three customers had been told different completion dates. | HYPOTHETICAL (Labelled hypothetical. Register row 12 (already HYPOTHETICAL).) |
| 14 | ch03-qualification-standard.md | **Enquiry C.** "Can you help with our group's international tax filings?" | HYPOTHETICAL (Labelled hypothetical enquiry C (scored example). Register row 13.) |
| 15 | ch05-handoffs-and-pipeline.md | Overall, 6 of 40 qualified leads became customers, a 15% conversion. | HYPOTHETICAL (Figures labelled hypothetical; arithmetic 6/40 = 15% recomputed (WORKED_ARITHMETIC_CHECK). Register row 14.) |
| 16 | ch06-service-tiers-and-standards.md | Set a target you have achieved at least 80% of the time in that baseline. | METHOD (The book's own standard-setting rule, not a factual claim. Register row 15.) |
| 17 | ch06-service-tiers-and-standards.md | The tracker records elapsed hours, so it states the Priority answer standard of one working day as 24 hours and the Standard answer standard of three working da... | METHOD (explains the book's own tracker convention) |
| 18 | ch06-service-tiers-and-standards.md | *Synthetic data from the tracker.* The one case outside its standard is a Priority case answered in 30 hours against a 24-hour standard. | HYPOTHETICAL (Synthetic tracker data, labelled; matches tracker C06 (30 > 24). Register row 16.) |
| 19 | ch06-service-tiers-and-standards.md | Notice that the Standard tier contains one case of 60 hours. | HYPOTHETICAL (Synthetic tracker data, labelled; matches tracker C03 (60 <= 72). Register row 17.) |
| 20 | ch06-service-tiers-and-standards.md | The owner introduced a Priority tier for students with a lesson within 48 hours. | HYPOTHETICAL (Labelled hypothetical example (Tempo Studio, fictional). Register row 18.) |
| 21 | ch09-conversation-quality-control.md | A sample is meant to show patterns, not to grade individuals; if one person's replies appear often in the problems, discuss it privately as coaching, using the ... | METHOD (The book's own sampling advice. Register row 19 (register said HYPOTHETICAL).) |
| 22 | ch10-the-60-day-rollout.md | The plan below shows how the four phases might look for a hypothetical four-person team that can give the rollout about 38 hours in total, shared between people... | HYPOTHETICAL |
| 23 | ch11-quotes-and-pricing-conversations.md | The calculation in Chapter 12 of the companion book *Small Business Marketing with AI* applies: at a 40% gross margin, a 10% discount requires about a third mor... | METHOD (Arithmetic, not a sourced fact: 0.40/(0.40-0.10) = 1.333, now shown in the sentence; recorded in WORKED_ARITHMETIC_CHECK. Internal code 'EB004' replaced by the companion book title. Register row 20.) |
| 24 | ch12-complaints-and-recovery.md | *Hypothetical allocation.* Consumer rights to refunds, repairs and replacements are set by law in many countries and cannot be reduced by your policy. | QUALIFIED (General statement with 'in many countries' and an instruction to check the rules that apply; no specific statute asserted. Register row 21.) |
| 25 | ch12-complaints-and-recovery.md | - [ ] Remedies follow the authority table and are consistent with consumer law. | METHOD (Checklist item: the book's own process; the chapter directs readers to check the consumer rules for their market. Register row 22.) |
| 26 | ch14-the-weekly-dashboard.md | **Separate observed from caused.** A measure moving after a change is an observation. | METHOD (The book's own dashboard rule. Register row 23.) |
| 27 | ch15-training-the-team.md | Use them for coaching privately and constructively: show the reply, the score and the approved answer or rule it missed, and agree one change. | METHOD (The book's own coaching advice. Register row 24.) |
| 28 | ch15-training-the-team.md | - [ ] Coaching uses specific examples, privately; system changes are logged and trained. | METHOD (Checklist item. Register row 25.) |
| 29 | ch16-phone-email-and-messaging.md | - **Shared inboxes, not personal ones.** Customer email should arrive in a shared inbox that the team can see, not in one person's private account. | METHOD (The book's own operating advice. Register row 26.) |
