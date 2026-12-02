# EB010 specialist review package (tax, GST, legal, privacy), 2026-11-29

**Status: CLOSED by owner decision (QUESTIONS.md, Q-SPEC-OWNER, 2 Dec 2026) through AI specialist reviews: reviews/2026-12-02_AI_SPECIALIST_REVIEW_EB010_TAX.md (PASS WITH CORRECTIONS, 19 findings) and reviews/2026-12-02_AI_SPECIALIST_REVIEW_EB010_LEGAL.md (PASS WITH CORRECTIONS, 24 findings). All findings implemented on 2 Dec 2026 except the rights-holder name in LEG-23, which awaits the owner's imprint decision. Not a review by a licensed chartered accountant or lawyer; the book's disclaimer stays.**

## Tax (accountant)
1. ch03 GST routines: the book says the tax rate must be confirmed by the accountant for each product. Confirm the wording and that no rate is stated as fact.
2. ch03 invoice fields (seller and buyer identifiers, invoice number, net, tax, total): confirm against current GST invoice rules.
3. ch03 'one invoice sequence per registration' and 'cancelled invoices are recorded as cancelled, not deleted': confirm.
4. ap-A tutorial: the tax rate in B3 is a plain number (18) and the formula divides by 100; confirm the example is clearly marked as an example.

## Legal and privacy (lawyer)
5. Any passage on customer data, consent or retention: the owner's instruction is to avoid any claim about a vendor's retention period. The Anthropic help page could not be read on 29 Nov 2026 (HTTP 404), so no retention statement is made. Reviewer to confirm the book's guidance to check vendor terms, including business plans.
6. The assistant data-setting wording (Appendix A tutorial, step 1): the OpenAI page reviewed says only that OpenAI won't train on workspace data. Reviewer to confirm the wording.
7. Disclaimers on the cover and copyright page ('general educational guidance').

## Calculations to verify by hand
- Subscription with tax: 1,000 × 1.18 = 1,180.
- Extra units: (650 − 500) × 1.50 × 1.18 = 265.50.
- Estimated monthly cost: 1,445.50 (example values only).

## Questions requiring a qualified person
- Do the GST passages comply with current rules for the owner's registration status?
- Is the privacy guidance sufficient for personal data processed by AI tools in India?
- Are the disclaimers sufficient?

## Added 2 Dec 2026 — expansion passages for review
**Tax (accountant)**
8. ch03 worked arithmetic check of a bill (₹24,500 + ₹2,205 + ₹2,205 = ₹28,910): confirm the text makes clear it checks printed arithmetic only, not the tax type or rate.
9. ch03 invoice-sequence check and cancelled invoice recorded as cancelled: confirm against current rules.
10. ch06 worksheet example uses a tax figure of 18 as an example input: confirm it is clearly marked as an example and not a rate for any supply.
11. ch12 quote comparison "tax treatment confirmed with the accountant, not assumed equal": confirm wording.
12. ch13 dispatch checklist item "invoice or delivery document in the parcel or sent, as your accountant advises": confirm wording.
13. ch19 division of work and "filing dates come from the accountant": confirm.
14. ch09 loan quote arithmetic (36 × ₹7,800 = ₹2,80,800; cost ₹40,800 before separate fees): confirm wording is not financial advice.

**Legal and privacy (lawyer)**
15. ch07 personal data list and request log: confirm wording; response times are not stated and are referred to the lawyer.
16. ch11 customer master: consent for offers recorded with the date; deletion on request subject to retention advice.
17. ch14 MSMED Act, 2006 and MSME Samadhaan named without periods or rates; confirm the wording is accurate and sufficiently qualified (source register I10–I11).
18. ch15 complaints and online reviews (no fake or undisclosed reviews); consumer protection referred to an adviser.
19. ch16 consent for promotional messages, platform policies, ASCI code named, claims and AI images; confirm wording.
20. ch17 payment safety: "UPI PIN is never needed to receive money" attributed to NPCI (source register I12); fraud reporting through official cybercrime channels (no helpline number stated).
21. ch18 incident reporting: "some incidents may have to be reported to authorities such as CERT-In"; confirm wording and whether any time limit should be stated.
22. ch22 one-page AI use policy: employment and data wording to be checked by an adviser.

**Calculations to verify by hand (added)**
- See ebooks/EB010/qa/WORKED_ARITHMETIC_CHECK_2026-12-01.md (62/62 recomputed in Python).

## Result
Tax reviewer: [pending] · Legal reviewer: [pending] · Date: [pending] · Outcome: [pending]
