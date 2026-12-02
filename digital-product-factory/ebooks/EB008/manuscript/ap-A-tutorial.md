# Appendix A: Practical Tutorial

**Tool:** Excel or Google Sheets, with the time-audit workbook supplied with this book (sheets Time audit and Audit comparison)

**Functions used:** division, SUM and IF. Both named functions appear on Google's Sheets function list and on Microsoft's list of Excel functions (see References).

**1. Business objective.** Calculate each category's share of one logged week, and compare two audits by share in percentage points.

**2. Required tools.** The tool above, and the time-audit workbook supplied with this book.

**3. Synthetic input preparation.** Synthetic week: minutes B2:B7 = Client work 1230; Business admin 360; Sales and marketing 420; Learning 90; Messages and email 510; Personal 60. Comparison sheet: first and second audit shares typed as given in the sheet. Use synthetic values first. Do not enter real personal, client or confidential data until you have checked your tool's data settings.

**4. Step-by-step instructions.**

1. Enter the six synthetic minute totals in B2:B7 (round to five minutes first).
2. Total B8: `=SUM(B2:B7)`.
3. Share D2: `=IF($B$8=0,"",B2/$B$8)`; copy down to D7. Format as a percentage.
4. Check D8 `=SUM(D2:D7)` shows 100%.
5. Audit comparison: column D = `=(C2-B2)*100` gives the change in percentage points for each category.
6. Check B9 and C9 each equal 1.00 (100%).

**5. Copy-ready prompt.** Not applicable. This tutorial uses no AI step.

**6. Expected output.** B8 = 2,670 minutes; D2 = 46.07%; D8 = 100%. Comparison: Client work +3.0 points; Interruptions (unlogged) +6.0 points; both audits total 1.00. (Expected values are calculated by hand or independently; they are not measured output.)

**7. Actual tested output.** The workbook was recalculated in LibreOffice Calc when this edition was prepared. Normal case: B8 = 2,670, D2 = 46.07% and D8 = 100% on the Time audit sheet, and D2 = +3.0 and D8 = +6.0 on the Audit comparison sheet, all matching step 6. With every minute total set to zero, D2 was blank rather than a #DIV/0! error, and D8 showed 0.

**8. Common errors and edge cases.** Shares are only as good as the logged minutes: unlogged interruptions appear only in the comparison sheet, not in the log. A share column that uses the wrong total (for example B7 instead of $B$8) gives wrong shares that still look plausible.

**9. Business implementation guidance.** Repeat the audit on the same days each time. Log interruptions as a category rather than leaving them out.

**10. Limitations.** The figures are a synthetic week only. The formulas were recalculated in LibreOffice only; they were not run in Excel or Google Sheets. The functions they use appear on both vendors' function lists, but check the results against step 6 the first time you open the workbook in your own tool.
