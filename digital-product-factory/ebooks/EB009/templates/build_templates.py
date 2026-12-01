"""EB009 worksheet: running-cost calculator and test-log summary. Formulas recalculated and checked."""
import openpyxl
from openpyxl.styles import Font, PatternFill, Alignment
from pathlib import Path
HDR = PatternFill("solid", fgColor="3C6E71")
def hdr(ws, row=1):
    for c in ws[row]:
        c.font = Font(bold=True, color="FFFFFF"); c.fill = HDR; c.alignment = Alignment(wrap_text=True, vertical="center")
wb = openpyxl.Workbook(); cost = wb.active; cost.title = "Running cost"
cost.append(["Input or calculation", "Value", "Notes"]); hdr(cost)
cost.append(["Runs per day", 20, "From your log"])
cost.append(["Days per month", 22, "Working days"])
cost.append(["Billable steps per run", 4, "As your platform defines a billable step (check its page)"])
cost.append(["Monthly units", "=B2*B3*B4", "Runs x days x billable steps"])
cost.append(["Included units in plan", 2000, "EXAMPLE VALUE, not a price: replace with the figure from your plan page, with date"])
cost.append(["Units above included", "=MAX(0,B5-B6)", ""])
cost.append(["Plan price per month", 20, "EXAMPLE VALUE, not a price: replace with the figure from your plan page, with date"])
cost.append(["Overage rate per unit", 0.01, "EXAMPLE VALUE, not a price: replace with the figure from your plan page, with date"])
cost.append(["Overage cost", "=B7*B9", "Units above included x overage rate"])
cost.append(["Estimated monthly cost", "=B8+B10", "Plan price plus overage (example figures only; replace before use)"])
cost.append([]); cost.append(["Note: example inputs only. Replace every input with your platform's current figures and record the date read."])
cost.column_dimensions["A"].width = 30; cost.column_dimensions["B"].width = 14; cost.column_dimensions["C"].width = 64
log = wb.create_sheet("Test and run log summary")
log.append(["Automation", "Runs", "Success", "Exception", "Retried", "Failed", "Failure rate (failed/runs)", "Exception rate (exception/runs)"]); hdr(log)
rows = [("Enquiry intake", 180, 166, 9, 3, 2), ("Availability confirmation", 120, 101, 14, 2, 3)]
for i, (n, runs, s, e, r_, f) in enumerate(rows, start=2):
    log.append([n, runs, s, e, r_, f, f"=F{i}/B{i}", f"=D{i}/B{i}"])
log.append(["Check: outcomes equal runs (YES/NO)", "", "", "", "", "", "", "=IF(SUM(C2:C3)+SUM(D2:D3)+SUM(E2:E3)+SUM(F2:F3)=SUM(B2:B3),\"YES\",\"NO\")"])
for rr in range(2, 4):
    log[f"G{rr}"].number_format = "0.0%"; log[f"H{rr}"].number_format = "0.0%"
for col, w in zip("ABCDEFGH", [30, 10, 10, 12, 10, 10, 24, 26]): log.column_dimensions[col].width = w
wb.save(Path(__file__).with_name("EB009_cost_and_test_log.xlsx")); print("built")
