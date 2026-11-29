# Appendix A: Practical Tutorial

**Tool:** Excel or Google Sheets, file templates/EB002_worksheets.xlsx, sheet Capacity

**Functions used and their verification:** Multiplication, division, subtraction, IF (IF is confirmed on Google's function list)

**1. Business objective.** Turn a yearly income target into the average rate you must earn per billable hour, and see how many hours you can plan each week.

**2. Required tools.** The tool above, and the worksheet in the package's worksheets folder.

**3. Synthetic input preparation.** Synthetic: B2 = 46 working weeks; B3 = 22 sellable hours per week; B5 = 40000 target; B7 = 0.3 reserve share. Use synthetic values first. Do not enter real personal, client or confidential data until you have checked your tool's data settings.

**4. Step-by-step instructions.**

1. Type the four synthetic inputs in B2, B3, B5 and B7 of the Capacity sheet.
2. B4 (billable hours per year): `=B2*B3`.
3. B6 (required rate per billable hour): `=IF(B4=0,"",B5/B4)`. The cell stays blank when billable hours are zero.
4. B8 (plannable hours per week): `=B3*(1-B7)`.
5. Compare B6 with your own floor rate, kept in a note: use `=IF(B6="","No billable hours",IF(B6>=floor,"Meets floor","Below floor"))`. Equality with the floor counts as "Meets floor". (This comparison is a static check; it is not in the packaged workbook.)

**5. Copy-ready prompt.** Not applicable. This tutorial uses no AI step.

**6. Expected output.** B4 = 1,012 hours; B6 = 39.53 per hour (40000 / 1012 = 39.5257); B8 = 15.4 hours per week. (Expected values are calculated by hand or independently; they are not measured output.)

**7. Actual tested output.** Actual local test: LibreOffice headless recalculation of the packaged template, 29 Nov 2026. Normal case: B4 = 1012, B6 = 39.5257, B8 = 15.4 (pass). Zero working weeks: B4 = 0, B6 blank with no error (pass). Results: ebooks/business_workbook_fixture_results_2026-11-29.md.

**8. Common errors and edge cases.** Working weeks of zero: B6 is blank by design, so no #DIV/0! error appears. Entering hours as text (for example '22 hrs') makes B4 fail: enter numbers only. A floor comparison written with > instead of >= reports an equal rate as below floor.

**9. Business implementation guidance.** Keep one master copy. Change the inputs only when your own figures change, and record the date of each change.

**10. Limitations and unverified points.** Excel and Google Sheets were not tested directly; only LibreOffice recalculation was run. The figures are synthetic. The floor comparison is a static check.
