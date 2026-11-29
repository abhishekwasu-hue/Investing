# Appendix A: Practical Tutorial

**Tool:** Google Sheets

**Functions and settings used:** `IF(logical_expression, value_if_true, value_if_false)` (verified on Google's function list)

**1. Business objective.** Calculate billable capacity and the required rate per hour for your own numbers.

**2. Required tools.** Google Sheets, and the worksheet in the package (worksheets folder).

**3. Input preparation.** Use synthetic values first. Keep real personal or confidential data out of any tool until its data settings are checked.

**4. Step-by-step instructions.**
1. Enter working weeks in B2 and sellable hours per week in B3.
2. In B4 type `=B2*B3` (billable capacity).
3. Enter target annual revenue in B5.
4. In B6 type `=B5/B4` (required rate per billable hour).
5. In B7 type `=IF(B6>C7,"Above floor","Below floor")` with your floor rate in C7.

**5. Copy-ready prompt.** Not applicable beyond the steps above unless the chapter prompts are used. Chapter prompts in this book are untested in this environment.

**6. Actual tested output.** Not run in this environment. Test on your own synthetic data and record the result.

**7. Output verification.** Recalculate at least one value by hand and compare it with the tool's result.

**8. Common errors.** Ranges that do not cover new rows; blank cells treated as zero; formulas copied with relative references that shift.

**9. Business implementation guidance.** Keep one master copy of the worksheet. Lock the formulas. Review the settings and results on a fixed schedule.

**10. Expected limitations.** Function support and settings change; check the vendor's current documentation on the day you use them.
