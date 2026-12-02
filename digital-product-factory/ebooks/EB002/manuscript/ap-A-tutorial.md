# Appendix A: Practical Tutorial

**Tool:** Excel or Google Sheets, using the worksheet file supplied with this book (EB002_worksheets.xlsx in the worksheets folder), sheet Capacity

**Functions used:** multiplication, division, subtraction and IF. IF appears in both Google's Sheets function list and Microsoft's Excel help, with the form IF(test, value if true, value if false).

**1. Business objective.** Turn a yearly income target into the average rate you must earn per billable hour, and see how many hours you can plan each week.

**2. Required tools.** The spreadsheet tool above, and the worksheet file from the worksheets folder supplied with this book.

**3. Synthetic input preparation.** Synthetic: B2 = 46 working weeks; B3 = 22 sellable hours per week; B5 = 40000 target; B7 = 0.3 reserve share. Use synthetic values first. Do not enter real personal, client or confidential data until you have checked your tool's data settings.

**4. Step-by-step instructions.**

1. Type the four synthetic inputs in B2, B3, B5 and B7 of the Capacity sheet.
2. B4 (billable hours per year): `=B2*B3`.
3. B6 (required rate per billable hour): `=IF(B4=0,"",B5/B4)`. The cell stays blank when billable hours are zero.
4. B8 (plannable hours per week): `=B3*(1-B7)`.
5. Two rates are shown on purpose. B6 uses sellable hours (the reserve is already removed from billable hours only in B8). B11 `=IF(B2*B8=0,"",B5/(B2*B8))` gives the rate if the reserve earns nothing. Use B11 if your reserve time is not billable.
6. Enter your own floor rate in B12, leave it blank until you have one. B13 compares the sellable-hours rate (B6) with the floor: "Enter floor rate", "Meets floor" (at or above) or "Below floor". B14 repeats the check on the plannable-hours rate (B11). The two can disagree: with a floor of 45, B13 says Below floor and B14 says Meets floor. Decide which rate your floor applies to and use that row.

**5. Copy-ready prompt.** Not applicable. This tutorial uses no AI step.

**6. Expected output.** B4 = 1,012 hours; B6 = 39.53 per hour (sellable-hours basis) (40000 / 1012 = 39.5257); B8 = 15.4 hours per week; B11 = 56.47 per hour if the reserve is not billable (40000 / 708.4 = 56.4653). (Expected values are calculated by hand or independently; they are not measured output.)

**7. Actual tested output.** The supplied worksheet was recalculated in LibreOffice Calc (not in Excel or Google Sheets). Normal case: B4 = 1012, B6 = 39.5257, B8 = 15.4, B11 = 56.4653 (pass). Floor 30 entered: B13 = Meets floor (pass). No floor entered: B13 = Enter floor rate (pass). Zero working weeks: B4 = 0, B6 and B11 blank with no error (pass). Repeat these four checks in your own spreadsheet tool before relying on the sheet.

**8. Common errors and edge cases.** Working weeks of zero: B6 is blank by design, so no #DIV/0! error appears. Entering hours as text (for example '22 hrs') makes B4 fail: enter numbers only. A floor comparison written with > instead of >= reports an equal rate as below floor (the workbook uses >=).

**9. Business implementation guidance.** Keep one master copy. Change the inputs only when your own figures change, and record the date of each change.

**10. Limitations.** The worksheet has been recalculated in LibreOffice Calc only; it has not been run in Excel or Google Sheets, so check the four cases in step 7 in your own tool. The figures are synthetic. The floor comparison is a static check.
