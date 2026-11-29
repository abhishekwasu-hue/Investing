# Appendix A: Practical Tutorial

**Tool:** Claude (Model Improvement setting verified on Anthropic's privacy page); Google Sheets for the rate card

**Functions and settings used:** `IF` (Google Sheets, verified)

**1. Business objective.** Draft a WhatsApp quote reply from a rate card, with the training setting checked first.

**2. Required tools.** Claude (Model Improvement setting verified on Anthropic's privacy page); Google Sheets for the rate card, and the worksheet in the package (worksheets folder).

**3. Input preparation.** Use synthetic values first. Keep real personal or confidential data out of any tool until its data settings are checked.

**4. Step-by-step instructions.**
1. In Claude's privacy settings, locate "Model Improvement" (consumer accounts) and record the setting you chose and the date. The Team and Enterprise terms were not covered in the page read: check them before any business use.
2. Keep the rate card in a sheet. Use `=IF(quantity>=minimum,"Eligible","Below minimum")` to check eligibility.
3. Paste only the rate card and a synthetic enquiry into the prompt.
4. Check every price in the reply against the card.

**5. Copy-ready prompt.** Not applicable beyond the steps above unless the chapter prompts are used. Chapter prompts in this book are untested in this environment.

**6. Actual tested output.** Not run in this environment. Test on your own synthetic data and record the result.

**7. Output verification.** Recalculate at least one value by hand and compare it with the tool's result.

**8. Common errors.** Ranges that do not cover new rows; blank cells treated as zero; formulas copied with relative references that shift.

**9. Business implementation guidance.** Keep one master copy of the worksheet. Lock the formulas. Review the settings and results on a fixed schedule.

**10. Expected limitations.** Function support and settings change; check the vendor's current documentation on the day you use them.
