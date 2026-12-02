# EB006 specialist review package (finance / bookkeeping), 2026-11-29

**Status: CLOSED by owner decision (QUESTIONS.md, Q-SPEC-OWNER, 2 Dec 2026) through an AI specialist review: reviews/2026-12-02_AI_SPECIALIST_REVIEW_EB006_FINANCE.md. Verdict PASS WITH CORRECTIONS; all 29 findings (3 must-fix, 16 should-fix, 10 optional) implemented on 2 Dec 2026. This is not a review by a licensed accountant and must not be presented as one; the book's disclaimer stays.**

## Passages to review
1. ch01 (opening paragraph) and ch02 (tax-treatment bullet): AI does not decide whether a cost is allowable for tax. Reviewer to confirm the wording matches the jurisdiction the book assumes (none is stated).
2. ch02 (decision bullet and the mistakes list): 'Decide the tax treatment' and 'Using AI to decide tax treatment' (listed as a mistake).
3. ch03 (extraction prompt): fields include Tax amount and Currency. Reviewer to confirm the field list is adequate for invoices under local rules.
4. ch05 (invoicing paragraph): differ by jurisdiction; reviewer to confirm the wording and the write-off sentence (write-off paragraph: 'A debt may be written off only when the decision is made by the owner ... as your accountant advises').
5. ch07 checklist: 'Accruals and prepayments considered with the accountant' and 'Payroll and tax items handled by the appropriate professional'.
6. ap-A tutorial (reconciliation): the status formula treats a difference of zero after rounding to two decimals as 'Reconciled'. Reviewer to confirm the rounding and tolerance policy.
7. ap-A tutorial: the aging buckets (current, 1–30, 31–60, over 60 days) and the days-overdue rule. Reviewer to confirm the bucket convention.

## Calculations to verify (by hand, not by AI)
- Reconciliation: B5 = B2 + B3 − B4 = 12,050 with the synthetic inputs; difference B7 = 0.
- Aging totals: Current 450, 1–30 days 500, 31–60 days 1,200, over 60 days 1,100; total 3,250.
- Cash movement closing month 3 = 10,600.

## Questions requiring a qualified person
- Does the reconciliation method meet the record-keeping expectations for the owner's jurisdiction?
- Is the write-off guidance acceptable?
- Are the invoice field lists adequate under current invoice rules?
- Is the statement 'no tax advice' sufficient, or should a disclaimer be added on the cover page?

## Result
Reviewer name: [pending] · Qualification: [pending] · Date: [pending] · Outcome: [pending]

## Additions for review (1 Dec 2026 expansion)
These passages were added to reach the 100-page minimum. They need the same qualified review. AI review is not professional approval.
8. Chapter 11 (budgets and variance): the variance method, the 10% threshold example, and the instruction to correct errors in the books rather than in explanations.
9. Chapter 12 (margin and break-even): gross margin, operating profit and break-even formulas, presented as a management view and not as tax or statutory figures. Confirm the wording of the limits section.
10. Chapter 13 (fraud red flags and controls): bank-detail change control, payment-run exceptions, and the steps if a fraudulent payment is suspected.
11. Chapter 14 (year-end with your accountant): the preparation list and the cut-off section. Confirm nothing implies a particular treatment.
12. Chapter 15 (choosing and moving software): migration steps, opening balances and the parallel month.
13. Chapter 16 (payroll records and controls): division of work with a payroll provider, input and output checks, privacy. Confirm it gives no payroll or employment advice.
14. Chapter 17 (stock and cost records): the cost-of-goods principle (opening + purchases − closing) and the statement that valuation follows accounting rules applied by the accountant.
15. Chapter 6 and Chapter 2 additions: expense-claim policy outline; AI-use policy for finance work.

### Calculations to verify by hand
- Chapter 12: 50,000 − 30,000 = 20,000; 20,000 ÷ 50,000 = 40%; 20,000 − 12,000 = 8,000; 12,000 ÷ 0.40 = 30,000.
- Chapter 17: 4,000 + 9,000 − 3,500 = 9,500.
- Chapter 4: 12,400 + 800 − 1,235 = 11,965; difference 85.
All recomputed in ebooks/EB006/qa/WORKED_ARITHMETIC_CHECK_2026-12-01.md (arithmetic only).

