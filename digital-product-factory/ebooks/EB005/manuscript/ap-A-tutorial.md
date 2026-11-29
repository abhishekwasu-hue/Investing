# Appendix A: Practical Tutorial

**Tool:** Excel or Google Sheets, file templates/EB005_service_response_tracker.xlsx, sheet Response log

**Functions used and their verification:** IF, COUNTIF (both confirmed on Google's function list), MEDIAN (not confirmed on the Google page in this review), MEDIAN(IF(...)) array formula (Excel array entry; not tested in Google Sheets)

**1. Business objective.** Measure median hours to answer and the share of answered cases within the standard, with blank hours excluded from both.

**2. Required tools.** The tool above, and the worksheet in the package's worksheets folder.

**3. Synthetic input preparation.** Synthetic eight cases C01-C08 (tier, hours to answer, standard hours already in the sheet): hours in D2:D9 = 20, 6, 60, 10, 30, 30, 15, 22; standards in E2:E9 = 72, 24, 72, 24, 72, 24, 72, 24. Use synthetic values first. Do not enter real personal, client or confidential data until you have checked your tool's data settings.

**4. Step-by-step instructions.**

1. Type the eight synthetic cases in rows 2-9 (tier in B, hours to acknowledge in C, hours to answer in D, standard in E).
2. Status in F: `=IF(OR(D2="",E2=""),"",IF(D2<=E2,"YES","NO"))`, copied to F9. A blank hours or blank standard stays blank.
3. Median of all answered cases: D11 `=IF(COUNT(D2:D9)=0,"",MEDIAN(D2:D9))`.
4. Share within standard: D12 `=IF(COUNTIF(F2:F9,"YES")+COUNTIF(F2:F9,"NO")=0,"",COUNTIF(F2:F9,"YES")/(COUNTIF(F2:F9,"YES")+COUNTIF(F2:F9,"NO")))`. The denominator counts only YES and NO records.
5. Median for Priority tier: D13 is an array formula `=IF(SUMPRODUCT((B2:B9="Priority")*(D2:D9<>""))=0,"",MEDIAN(IF((B2:B9="Priority")*(D2:D9<>""),D2:D9)))`. Blank Priority hours are excluded, not counted as zero. Enter it as an array formula in Excel. Check its value by hand before using it in Google Sheets, because the array behaviour was not tested there.

**5. Copy-ready prompt.** Not applicable. This tutorial uses no AI step.

**6. Expected output.** D12 = 0.875 (7 YES of 8 cases; C06 at 30 hours misses its 24-hour standard). D11 = 21 hours. D13 = 16 hours (Priority cases 6, 10, 30, 22). (Expected values are calculated by hand or independently; they are not measured output.)

**7. Actual tested output.** Actual local test: LibreOffice headless recalculation, 29 Nov 2026. Normal case: D12 = 0.875, D11 = 21, D13 = 16 (pass). One hours value blank: F2 blank, D12 = 0.857 (6 of 7), D11 = 22 (pass). All hours blank: D12 blank, no #DIV/0! (pass). Results: ebooks/business_workbook_fixture_results_2026-11-29.md.

**8. Common errors and edge cases.** Before this correction, a blank hours cell was counted as YES, because a blank is less than the standard. The blank guard in F now prevents that. The share uses YES and NO records only, so a status typed by hand as 'Pending' is not counted. Medians are not averages: use the median for response times.

**9. Business implementation guidance.** Enter hours from a fixed rule: the time the first substantive reply is sent. Record the rule in the sheet. Review the standards each quarter.

**10. Limitations and unverified points.** The array formula in D13 was not tested in Google Sheets. Google's MEDIAN and COUNT behaviour is not confirmed on the function list in this review.
