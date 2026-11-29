# Appendix A: Practical Tutorial

**Tool:** Google Sheets (IF and COUNTIF verified on Google's function list)

**Functions and settings used:** `IF`, `COUNTIF`

**1. Business objective.** Reconcile a statement to the ledger and flag any difference.

**2. Required tools.** Google Sheets (IF and COUNTIF verified on Google's function list), and the worksheet in the package (worksheets folder).

**3. Input preparation.** Use synthetic values first. Keep real personal or confidential data out of any tool until its data settings are checked.

**4. Step-by-step instructions.**
1. Enter the bank closing balance, deposits in transit and outstanding payments.
2. Adjusted bank balance: `=B2+B3-B4`.
3. Difference: `=B5-B6` (ledger in B6).
4. Flag: `=IF(B7=0,"Reconciled","Explain differences")`.
5. Investigate any difference before closing the period.

**5. Copy-ready prompt.** Not applicable beyond the steps above unless the chapter prompts are used. Chapter prompts in this book are untested in this environment.

**6. Actual tested output.** Not run in this environment. Test on your own synthetic data and record the result.

**7. Output verification.** Recalculate at least one value by hand and compare it with the tool's result.

**8. Common errors.** Ranges that do not cover new rows; blank cells treated as zero; formulas copied with relative references that shift.

**9. Business implementation guidance.** Keep one master copy of the worksheet. Lock the formulas. Review the settings and results on a fixed schedule.

**10. Expected limitations.** Function support and settings change; check the vendor's current documentation on the day you use them.
