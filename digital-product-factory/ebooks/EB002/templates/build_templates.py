"""EB002 worksheets: capacity calculator, cash-flow view, error log. Formulas are checked by recalculation."""
import openpyxl
from openpyxl.styles import Font, PatternFill, Alignment
from pathlib import Path
HDR = PatternFill("solid", fgColor="5A3D8A")
def header(ws, row=1):
    for c in ws[row]:
        c.font = Font(bold=True, color="FFFFFF"); c.fill = HDR; c.alignment = Alignment(wrap_text=True, vertical="center")
wb = openpyxl.Workbook()
ws = wb.active; ws.title = "Capacity"
ws.append(["Item", "Value", "Notes"]); header(ws)
ws.append(["Working weeks per year", 46, "After holidays and illness allowance"])
ws.append(["Sellable hours per week", 22, "After admin and planning (about 30-40% off)"])
ws.append(["Billable capacity (hours per year)", "=B2*B3", "Working weeks x sellable hours"])
ws.append(["Target annual revenue (your currency)", 40000, "Your own target"])
ws.append(["Required average rate per billable hour", "=B5/B4", "Compare with your floor rate"])
ws.append(["Reserve share kept unplanned", 0.30, "Chapter 4"])
ws.append(["Plannable hours per week", "=B3*(1-B7)", "Sellable hours minus reserve"])
ws.append([]); ws.append(["Note: all figures are hypothetical. Replace with your own."])
ws.column_dimensions["A"].width = 42; ws.column_dimensions["B"].width = 16; ws.column_dimensions["C"].width = 44
cf = wb.create_sheet("Cash flow")
cf.append(["Month", "Opening cash", "Cash in (paid)", "Cash out (costs)", "Closing cash"]); header(cf)
cf.append([1, 6000, 4200, 3100, "=B2+C2-D2"])
cf.append([2, "=E2", 2800, 3300, "=B3+C3-D3"])
cf.append([3, "=E3", 3500, 2900, "=B4+C4-D4"])
cf.append([]); cf.append(["Note: use cash received, not invoices issued. Hypothetical figures."])
for col, w in zip("ABCDE", [10, 16, 16, 18, 16]): cf.column_dimensions[col].width = w
el = wb.create_sheet("Error log")
el.append(["Date", "Deliverable", "What went wrong", "Caught where", "Root cause", "Checklist change made"]); header(el)
el.append(["", "", "", "", "", ""])
for col, w in zip("ABCDEF", [12, 22, 40, 18, 22, 30]): el.column_dimensions[col].width = w
wb.save(Path(__file__).with_name("EB002_worksheets.xlsx"))
print("built")
# NOTE (2 Dec 2026): the shipped EB002_worksheets.xlsx was later extended by hand (guards in B6, rows 11-14, note in C3).
# This script reproduces only the first version; do not re-run it to regenerate the shipped workbook.
