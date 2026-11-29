# Appendix A: Practical Tutorial

**Tool:** Google Sheets (AVERAGE and MAX appear on Google's function list)

**Functions and settings used:** `AVERAGE`, `MAX`

**1. Business objective.** Compute weekly averages and compare the first four weeks with the last four.

**2. Required tools.** Google Sheets (AVERAGE and MAX appear on Google's function list), and the worksheet in the package (worksheets folder).

**3. Input preparation.** Use synthetic values first. Keep real personal or confidential data out of any tool until its data settings are checked.

**4. Step-by-step instructions.**
1. Put weeks 1–8 of visits in B2:B9.
2. In B11 type `=AVERAGE(B2:B5)` for weeks 1–4 and in B12 `=AVERAGE(B6:B9)` for weeks 5–8.
3. In B13 type `=B12-B11` for the change.
4. Recalculate one average by hand before you report it.

**5. Copy-ready prompt.** Not applicable beyond the steps above unless the chapter prompts are used. Chapter prompts in this book are untested in this environment.

**6. Actual tested output.** Not run in this environment. Test on your own synthetic data and record the result.

**7. Output verification.** Recalculate at least one value by hand and compare it with the tool's result.

**8. Common errors.** Ranges that do not cover new rows; blank cells treated as zero; formulas copied with relative references that shift.

**9. Business implementation guidance.** Keep one master copy of the worksheet. Lock the formulas. Review the settings and results on a fixed schedule.

**10. Expected limitations.** Function support and settings change; check the vendor's current documentation on the day you use them.
