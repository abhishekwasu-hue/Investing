# Appendix A: Practical Tutorial

**Tool:** Google Sheets (AVERAGE and IF verified; ROUNDUP not verified on Google's page in this edition)

**Functions and settings used:** `AVERAGE`, `IF`; `ROUNDUP` to check

**1. Business objective.** Calculate a four-week average, a reorder point and whether to order.

**2. Required tools.** Google Sheets (AVERAGE and IF verified; ROUNDUP not verified on Google's page in this edition), and the worksheet in the package (worksheets folder).

**3. Input preparation.** Use synthetic values first. Keep real personal or confidential data out of any tool until its data settings are checked.

**4. Step-by-step instructions.**
1. Enter the last eight weeks of sales for one item in B2:I2.
2. Four-week average: `=AVERAGE(F2:I2)`.
3. Reorder point: lead time (weeks) times the average, plus safety stock.
4. Order flag: `=IF(onhand+onorder<=reorder_point,"ORDER","OK")`.
5. Confirm rounding of the order quantity on Google's own function page before relying on it.

**5. Copy-ready prompt.** Not applicable beyond the steps above unless the chapter prompts are used. Chapter prompts in this book are untested in this environment.

**6. Actual tested output.** Not run in this environment. Test on your own synthetic data and record the result.

**7. Output verification.** Recalculate at least one value by hand and compare it with the tool's result.

**8. Common errors.** Ranges that do not cover new rows; blank cells treated as zero; formulas copied with relative references that shift.

**9. Business implementation guidance.** Keep one master copy of the worksheet. Lock the formulas. Review the settings and results on a fixed schedule.

**10. Expected limitations.** Function support and settings change; check the vendor's current documentation on the day you use them.
