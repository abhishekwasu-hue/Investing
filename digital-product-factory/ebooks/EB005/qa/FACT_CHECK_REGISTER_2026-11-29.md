# EB005 fact-check register (claim-level), 29 Nov 2026

**Status: INCOMPLETE. This register lists every claim-bearing sentence. Only the calculations in tutorials are tested (fixture report). No general claim has been checked against a source in this pass. Each UNVERIFIED row needs a source, or qualifying words, before publication.**

Vendor notes (sources actually read on 29 Nov 2026): OpenAI ChatGPT Business overview says only 'OpenAI won't train on your workspace's data' (help.openai.com/en/articles/8792828-chatgpt-business-overview). Anthropic 'Model Improvement' help page: HTTP 404, not verified. Google Sheets function list (support.google.com/docs/table/25273): IF, COUNTIF, ARRAYFORMULA, ABS verified verbatim; others not confirmed. Wikipedia: reorder point and safety stock definitions (en.wikipedia.org/wiki/Reorder_point, /wiki/Safety_stock); EOQ formula (/wiki/Economic_order_quantity); base-stock page 404.

## Counts

- Claim-bearing sentences: 26
- Hypothetical (labelled): 4
- Calculation-tested (tutorial figures): 6
- Vendor or legal statements, partly checked: 9
- Unverified: 7

## Register

| # | File | Sentence (excerpt) | Status |
|---|---|---|---|
| 1 | ap-A-tutorial.md | **Tool:** Excel or Google Sheets, file templates/EB005_service_response_tracker.xlsx, sheet Response log | CALC-TESTED (see fixture report) |
| 2 | ap-A-tutorial.md | **Functions used and their verification:** IF, COUNTIF (both confirmed on Google's function list), MEDIAN (not confirmed on the Google page in this review), MED... | VENDOR-PARTLY (see note) |
| 3 | ap-A-tutorial.md | Check its value by hand before using it in Google Sheets, because the array behaviour was not tested there. | VENDOR-PARTLY (see note) |
| 4 | ap-A-tutorial.md | Expected output.** D12 = 0.875 (7 YES of 8 cases; C06 at 30 hours misses its 24-hour standard). | CALC-TESTED (see fixture report) |
| 5 | ap-A-tutorial.md | D11 = 21 hours. | CALC-TESTED (see fixture report) |
| 6 | ap-A-tutorial.md | D13 = 16 hours (Priority cases 6, 10, 30, 22). | CALC-TESTED (see fixture report) |
| 7 | ap-A-tutorial.md | Actual tested output.** Actual local test: LibreOffice headless recalculation, 29 Nov 2026. | CALC-TESTED (see fixture report) |
| 8 | ap-A-tutorial.md | Limitations and unverified points.** The array formula in D13 was not tested in Google Sheets. | CALC-TESTED (see fixture report) |
| 9 | ap-A-tutorial.md | Google's MEDIAN and COUNT behaviour is not confirmed on the function list in this review. | VENDOR-PARTLY (see note) |
| 10 | ap-B-case-studies.md | They published a standard they had already met at least 80% of the time, wrote acknowledgement templates for each tier, and added the median answer time to thei... | UNVERIFIED |
| 11 | ap-B-case-studies.md | **Risks and limitations.** Seasonal peaks (tax deadlines) would test the standard in a way the baseline did not. | VENDOR-PARTLY (see note) |
| 12 | ch01-the-sales-and-service-operating-system.md | *A hypothetical two-person home-renovation firm ("Brick & Lintel", a fictional name) found that three customers had been told different completion dates. | HYPOTHETICAL |
| 13 | ch03-qualification-standard.md | **Enquiry C.** "Can you help with our group's international tax filings?" | VENDOR-PARTLY (see note) |
| 14 | ch05-handoffs-and-pipeline.md | Overall, 6 of 40 qualified leads became customers, a 15% conversion. | UNVERIFIED |
| 15 | ch06-service-tiers-and-standards.md | Set a target you have achieved at least 80% of the time in that baseline. | UNVERIFIED |
| 16 | ch06-service-tiers-and-standards.md | *Synthetic data from the tracker.* The one case outside its standard is a Priority case answered in 30 hours against a 24-hour standard. | UNVERIFIED |
| 17 | ch06-service-tiers-and-standards.md | Notice that the Standard tier contains one case of 60 hours. | UNVERIFIED |
| 18 | ch06-service-tiers-and-standards.md | The owner introduced a Priority tier for students with a lesson within 48 hours. | UNVERIFIED |
| 19 | ch09-conversation-quality-control.md | A sample is meant to show patterns, not to grade individuals; if one person's replies appear often in the problems, discuss it privately as coaching, using the ... | HYPOTHETICAL |
| 20 | ch11-quotes-and-pricing-conversations.md | The calculation in EB004 Chapter 12 applies: at a 40% gross margin, a 10% discount requires about a third more sales to keep the same gross profit. | UNVERIFIED |
| 21 | ch12-complaints-and-recovery.md | *Hypothetical allocation.* Consumer rights to refunds, repairs and replacements are set by law in many countries and cannot be reduced by your policy. | HYPOTHETICAL |
| 22 | ch12-complaints-and-recovery.md | - [ ] Remedies follow the authority table and are consistent with consumer law. | VENDOR-PARTLY (see note) |
| 23 | ch14-the-weekly-dashboard.md | **Separate observed from caused.** A measure moving after a change is an observation. | VENDOR-PARTLY (see note) |
| 24 | ch15-training-the-team.md | Use them for coaching privately and constructively: show the reply, the score and the approved answer or rule it missed, and agree one change. | VENDOR-PARTLY (see note) |
| 25 | ch15-training-the-team.md | - [ ] Coaching uses specific examples, privately; system changes are logged and trained. | HYPOTHETICAL |
| 26 | ch16-phone-email-and-messaging.md | - **Shared inboxes, not personal ones.** Customer email should arrive in a shared inbox that the team can see, not in one person's private account. | VENDOR-PARTLY (see note) |
