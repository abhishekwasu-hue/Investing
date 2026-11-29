# Appendix A: Practical Tutorial

**Tool:** Google Sheets (arithmetic only)

**Functions and settings used:** Division and addition only; no functions needed

**1. Business objective.** Calculate each category's share of logged time for one week.

**2. Required tools.** Google Sheets (arithmetic only), and the worksheet in the package (worksheets folder).

**3. Input preparation.** Use synthetic values first. Keep real personal or confidential data out of any tool until its data settings are checked.

**4. Step-by-step instructions.**
1. List categories in A2:A7 and minutes logged in B2:B7.
2. Total minutes in B8: `=B2+B3+B4+B5+B6+B7`.
3. Share for each row: `=B2/$B$8`, copied down. Format as a percentage.
4. Check that the shares add to 100%.

**5. Copy-ready prompt.** Not applicable beyond the steps above unless the chapter prompts are used. Chapter prompts in this book are untested in this environment.

**6. Actual tested output.** Not run in this environment. Test on your own synthetic data and record the result.

**7. Output verification.** Recalculate at least one value by hand and compare it with the tool's result.

**8. Common errors.** Ranges that do not cover new rows; blank cells treated as zero; formulas copied with relative references that shift.

**9. Business implementation guidance.** Keep one master copy of the worksheet. Lock the formulas. Review the settings and results on a fixed schedule.

**10. Expected limitations.** Function support and settings change; check the vendor's current documentation on the day you use them.
