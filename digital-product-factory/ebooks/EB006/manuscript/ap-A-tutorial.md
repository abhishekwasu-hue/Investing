# Appendix A: Practical Tutorial

**Tool:** Excel or Google Sheets, file worksheets/EB006_reconciliation_and_aging.xlsx (in your download package), sheets Reconciliation, Receivables aging, Cash movement

**Functions used:** addition, subtraction, IF, COUNT, ROUND, MAX and SUMIF. All are standard functions in Excel and Google Sheets.

**1. Business objective.** Reconcile the bank statement to the ledger for one date, age receivables, and check the monthly cash movement.

**2. Required tools.** The tool above, and the worksheet in the worksheets folder of your download package.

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

**6. Expected output.** B5 = 12,050; B7 = 0; B8 = Reconciled. Aging buckets: Current 450 (INV-1004); 1-30 days 500 (INV-1001); 31-60 days 1,200 (INV-1002); over 60 days 1,100 (INV-1003 and INV-1005); total 3,250; check YES. Cash movement closing month 3 = 10,600. (Expected values are calculated by hand.)

**7. Tested output.** The worksheet was recalculated with these synthetic inputs in LibreOffice. The results matched the expected values above for the normal case, and a blank deposit-in-transit input correctly shows INCOMPLETE INPUT. Test the worksheet again in your own spreadsheet program before relying on it.

**8. Common errors and edge cases.** Entering outstanding payments as negative makes B5 wrong: enter them as positive. A difference that is not zero must be explained item by item with its document, not forced to zero. Dates typed as text give 0 days overdue for every invoice.

**9. Business implementation guidance.** Reconcile on the same date each month. Keep the statement and the ledger export with the sheet. Ask an accountant to review the method before it is used for tax or for any filing.

**10. Limitations.** This method is a general bookkeeping check, not tax or accounting advice. The worksheet uses hypothetical figures and was tested in LibreOffice; check it in Excel or Google Sheets before use. Whether the method satisfies the record-keeping rules in your country is a question for your accountant. A tolerance for small differences (the worksheet uses none) is a policy for you and your accountant to set.
