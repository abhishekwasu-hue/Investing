# Appendix A: Practical Tutorial

**Tool:** Google Sheets (MEDIAN appears on Google's function list sidebar)

**Functions and settings used:** `MEDIAN`, `COUNTIF`

**1. Business objective.** Calculate the median time to answer and the share of cases within standard.

**2. Required tools.** Google Sheets (MEDIAN appears on Google's function list sidebar), and the worksheet in the package (worksheets folder).

**3. Input preparation.** Use synthetic values first. Keep real personal or confidential data out of any tool until its data settings are checked.

**4. Step-by-step instructions.**
1. Enter hours to answer in column D from row 2.
2. In a summary cell type `=MEDIAN(D2:D9)`.
3. Use `=COUNTIF(F2:F9,"YES")/COUNTA(F2:F9)` for the share within standard (COUNTIF syntax verified; check COUNTA in the function list before use).
4. Report the median, not the average, for response times.

**5. Copy-ready prompt.** Not applicable beyond the steps above unless the chapter prompts are used. Chapter prompts in this book are untested in this environment.

**6. Actual tested output.** Not run in this environment. Test on your own synthetic data and record the result.

**7. Output verification.** Recalculate at least one value by hand and compare it with the tool's result.

**8. Common errors.** Ranges that do not cover new rows; blank cells treated as zero; formulas copied with relative references that shift.

**9. Business implementation guidance.** Keep one master copy of the worksheet. Lock the formulas. Review the settings and results on a fixed schedule.

**10. Expected limitations.** Function support and settings change; check the vendor's current documentation on the day you use them.
