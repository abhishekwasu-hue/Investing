# Appendix A: Practical Tutorial

**Tool:** Excel or Google Sheets; file EB005_service_response_tracker.xlsx (in the package's worksheets folder), sheet Response log

**Functions used and their verification:** IF, OR, COUNT, COUNTIF, MEDIAN and SUMPRODUCT all appear on Google's Sheets function list (accessed 2 December 2026); all are standard Excel functions. MEDIAN(IF(...)) is an array formula; it was recalculated in LibreOffice Calc, not tested in Excel or Google Sheets (see step 7).

**1. Business objective.** Measure median hours to answer and the share of answered cases within the standard, with blank hours excluded from both.

**2. Required tools.** The tool above, and the worksheet in the package's worksheets folder.

**3. Synthetic input preparation.** Synthetic eight cases C01-C08 (tier, hours to answer, standard hours already in the sheet): hours in D2:D9 = 20, 6, 60, 10, 30, 30, 15, 22; standards in E2:E9 = 72, 24, 72, 24, 72, 24, 72, 24. Use synthetic values first. Do not enter real personal, client or confidential data until you have checked your tool's data settings.

**4. Step-by-step instructions.**

1. Type the eight synthetic cases in rows 2-9 (tier in B, hours to acknowledge in C, hours to answer in D, standard in E).
2. Status in F: `=IF(OR(D2="",E2=""),"",IF(D2<=E2,"YES","NO"))`, copied to F9. A blank hours or blank standard stays blank.
3. Median of all answered cases: D11 `=IF(COUNT(D2:D9)=0,"",MEDIAN(D2:D9))`.
4. Share within standard: D12 `=IF(COUNTIF(F2:F9,"YES")+COUNTIF(F2:F9,"NO")=0,"",COUNTIF(F2:F9,"YES")/(COUNTIF(F2:F9,"YES")+COUNTIF(F2:F9,"NO")))`. The denominator counts only YES and NO records.
5. Median for Priority tier: D13 is an array formula `=IF(SUMPRODUCT((B2:B9="Priority")*(D2:D9<>""))=0,"",MEDIAN(IF((B2:B9="Priority")*(D2:D9<>""),D2:D9)))`. Blank Priority hours are excluded, not counted as zero. In current Microsoft 365 Excel, type it and press Enter; in older Excel versions, confirm it with Ctrl+Shift+Enter (Microsoft's array-formula guidance). In Google Sheets, pressing Ctrl+Shift+Enter while editing wraps the formula in ARRAYFORMULA (Google's ARRAYFORMULA help page). Check its value by hand against step 6 before relying on it in either program, because the array behaviour was not tested there.

**5. Copy-ready prompt.** Not applicable. This tutorial uses no AI step.

**6. Expected output.** D12 = 0.875 (7 YES of 8 cases; C06 at 30 hours misses its 24-hour standard). D11 = 21 hours. D13 = 16 hours (Priority cases 6, 10, 30, 22). (Expected values are calculated by hand or independently; they are not measured output.)

**7. Actual tested output.** The publisher recalculated the workbook in LibreOffice Calc on 29 November 2026 (not in Excel or Google Sheets). Normal case: D12 = 0.875, D11 = 21, D13 = 16 (pass). One hours value blank: F2 blank, D12 = 0.857 (6 of 7), D11 = 22 (pass). All hours blank: D12 blank, no #DIV/0! (pass).

**8. Common errors and edge cases.** Without a blank guard, a blank hours cell would be counted as YES, because a blank is treated as less than the standard. The blank guard in F prevents that. The share uses YES and NO records only, so a status typed by hand as 'Pending' is not counted. Medians are not averages: use the median for response times.

**9. Business implementation guidance.** Enter hours from a fixed rule: the time the first substantive reply is sent. Record the rule in the sheet. Review the standards each quarter.

**10. Limitations and unverified points.** The formulas were recalculated in LibreOffice Calc only. The function names are confirmed on Google's function list, but the array formula in D13 and the handling of blank cells were not tested in Excel or Google Sheets. After opening the file, compare D11, D12 and D13 with step 6 before entering your own records.
