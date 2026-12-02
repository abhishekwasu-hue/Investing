# Appendix A: Practical Tutorial

**Tool:** Excel or Google Sheets, file templates/EB006_reconciliation_and_aging.xlsx, sheets Reconciliation, Receivables aging, Cash movement

**Functions used and their verification:** Addition, subtraction, IF, COUNT, ROUND, MAX and SUMIF. All five named functions appear in Google Sheets' official function list, and SUMIF is documented for current versions of Excel.

**1. Business objective.** Reconcile the bank statement to the ledger for one date, age receivables, and check the monthly cash movement.

**2. Required tools.** The tool above, and the workbook EB006_reconciliation_and_aging.xlsx supplied with this book.

**3. Synthetic input preparation.** Synthetic (one currency, no symbol): B2 bank closing 12400; B3 deposits in transit 800; B4 outstanding payments 1150 (enter as positive); B6 ledger closing 12050. Aging as-of date H2 = 30 Nov 2026. Five invoices INV-1001 to INV-1005 (see the sheet). Use synthetic values first. Do not enter real personal, client or confidential data until you have checked your tool's data settings.

**4. Step-by-step instructions.**

1. Enter the four reconciliation inputs in B2, B3, B4 and B6, in the same currency and to two decimals.
2. Adjusted bank balance B5: `=B2+B3-B4`.
3. Difference B7: `=B5-B6`. It must be 0.
4. Status B8: `=IF(COUNT(B2:B4,B6)<4,"INCOMPLETE INPUT",IF(ROUND(B7,2)=0,"Reconciled","Explain differences"))`. A blank input can never show Reconciled.
5. Aging: days overdue E = `=MAX(0,$H$2-C2)`; bucket F uses the IF ladder on E. Totals per bucket use SUMIF on F.
6. Check D13 must show YES (bucket totals equal the invoice total).
7. Cash movement: closing cash = opening + cash in - cash out, copied down the month rows.

**5. Copy-ready prompt.** Not applicable. This tutorial uses no AI step.

**6. Expected output.** B5 = 12,050; B7 = 0; B8 = Reconciled. Aging buckets: Current 450 (INV-1004); 1-30 days 500 (INV-1001); 31-60 days 1,200 (INV-1002); over 60 days 1,100 (INV-1003 and INV-1005); total 3,250; check YES. Cash movement closing month 3 = 10,600. (Expected values are calculated by hand or independently; they are not measured output.)

**7. Actual tested output.** Actual local test: LibreOffice headless recalculation, 29 Nov 2026. Normal case: B5, B7, B8, the bucket totals, D13 and E4 match the expected values (pass). Deposit in transit blank: B8 = INCOMPLETE INPUT (pass). Results: ebooks/business_workbook_fixture_results_2026-11-29.md. SUMIF was exercised by that recalculation in LibreOffice only.

**8. Common errors and edge cases.** Entering outstanding payments as negative makes B5 wrong: enter them as positive. A difference that is not zero must be explained item by item with its document, not forced to zero. Dates typed as text are not reliable: depending on the spreadsheet and its regional settings, a text date may be read as a date or may show #VALUE! in Days overdue and Bucket. An invoice with an error drops out of the bucket totals, and the check in D13 shows NO. Enter every due date and the as-of date as real dates, and do not use the totals until D13 shows YES. The status rounds the difference to two decimals. If your currency uses a different number of decimal places, change the 2 in ROUND(B7,2) to match.

**9. Business implementation guidance.** Reconcile on the same date each month. Keep the statement and the ledger export with the sheet. Ask an accountant to review the method before it is used for tax or for any filing.

**10. Limitations and unverified points.** This method was checked in an AI specialist review against standard bookkeeping practice; it has not been reviewed by a licensed accountant. Ask your own accountant to confirm it before you rely on it for tax or any filing. The workbook was tested in LibreOffice only. Excel and Google Sheets were not tested directly, although every function it uses (IF, COUNT, ROUND, MAX and SUMIF) appears in Google Sheets' official function list, and SUMIF is documented for current versions of Excel.
