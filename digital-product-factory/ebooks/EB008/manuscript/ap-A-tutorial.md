# Appendix A: Practical Tutorial

**Tool:** Excel or Google Sheets, the file EB008_time_audit.xlsx from the package, sheets Time audit and Audit comparison

**Functions used:** division, SUM and IF. Both SUM and IF appear on Google's published list of Sheets functions (read 8 December 2026)

**1. Business objective.** Calculate each category's share of one logged week, and compare two audits by share in percentage points.

**2. Required tools.** The tool above, and the worksheet in the package's worksheets folder.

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

**7. Actual tested output.** The worksheet was recalculated in LibreOffice (headless) with the synthetic values above. Normal case: B8, D2, D8 and the comparison cells match the expected output. All minutes zero: D2 is blank, D8 = 0 and no #DIV/0! error appears.

**8. Common errors and edge cases.** Shares are only as good as the logged minutes: unlogged interruptions appear only in the comparison sheet, not in the log. A share column that uses the wrong total (for example B7 instead of $B$8) gives wrong shares that still look plausible.

**9. Business implementation guidance.** Repeat the audit on the same days each time. Log interruptions as a category rather than leaving them out.

**10. Limitations and unverified points.** Synthetic week only. Excel and Google Sheets not tested directly (LibreOffice only).
