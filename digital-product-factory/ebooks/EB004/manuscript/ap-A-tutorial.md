# Appendix A: Practical Tutorial

**Tool:** Excel or Google Sheets, file templates/EB004_measurement.xlsx, sheet Weekly measures

**Functions used and their verification:** Division, IF, COUNT, AVERAGE, OR (IF and COUNT verified on Google's function list only for IF; AVERAGE is unverified)

**1. Business objective.** Measure the weekly enquiry rate (enquiries per visit) and compare weeks 1-4 with weeks 5-8, without reporting a comparison from incomplete data.

**2. Required tools.** The tool above, and the worksheet in the package's worksheets folder.

**3. Synthetic input preparation.** Synthetic eight weeks: visits B2:B9 = 400, 420, 380, 410, 450, 440, 460, 430; enquiries C2:C9 = 20, 22, 18, 21, 25, 24, 26, 23. Use synthetic values first. Do not enter real personal, client or confidential data until you have checked your tool's data settings.

**4. Step-by-step instructions.**

1. Type the eight synthetic weeks of visits in B2:B9 and enquiries in C2:C9.
2. Weekly rate: F2 holds `=IF(OR(B2="",C2="",B2<=0,C2<0),"",C2/B2)`; copy it down to F9. Both inputs must be entered. Zero enquiries is a valid zero rate; a blank or negative enquiry count gives a blank rate, not a zero.
3. Average of all eight weeks: F11 `=IF(COUNT(F2:F9)<8,"INCOMPLETE",AVERAGE(F2:F9))`.
4. Weeks 1-4 average: F12 `=IF(COUNT(F2:F5)<4,"INCOMPLETE",AVERAGE(F2:F5))`.
5. Weeks 5-8 average: F13 `=IF(COUNT(F6:F9)<4,"INCOMPLETE",AVERAGE(F6:F9))`.
6. Change: F14 shows the difference between F13 and F12, or blank if either average is INCOMPLETE.
7. Report the comparison only when F12 and F13 are numbers.

**5. Copy-ready prompt.** Not applicable. This tutorial uses no AI step.

**6. Expected output.** F2 = 5.00%; F12 (weeks 1-4) = 5.02%; F13 (weeks 5-8) = 5.50%; F14 = 0.48% (change in percentage points: 0.48). (Expected values are calculated by hand or independently; they are not measured output.)

**7. Actual tested output.** Actual local test: LibreOffice headless recalculation, 29 Nov 2026. Normal case: F2 = 0.05, F12 and F13 equal the Python-computed averages, F14 equals their difference (pass). Week 8 missing (visits blank): F9 blank, F11 and F13 show INCOMPLETE, F12 still computed (pass). Results: ebooks/business_workbook_fixture_results_2026-11-29.md.

**8. Common errors and edge cases.** A missing week silently lowers the average if the formula ignores blanks; the COUNT guard blocks this. A week with zero visits gives a blank rate, not an error. Averaging rates is not the same as dividing total enquiries by total visits: this workbook uses the average of weekly rates.

**9. Business implementation guidance.** Enter the same definitions every week. Record any week that is missing and say why, instead of leaving it blank.

**10. Limitations and unverified points.** Excel and Google Sheets not tested directly (LibreOffice only). Google's AVERAGE, COUNT and OR are not confirmed on the function list in this review; check them on the function list before relying on the formulas in Google Sheets.
