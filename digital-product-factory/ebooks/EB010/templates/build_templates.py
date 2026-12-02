"""EB010 worksheet: rupee cost calculator for tools (tax and extra-unit inputs are entered from vendor and accountant sources). Formulas recalculated."""
import openpyxl
from openpyxl.styles import Font, PatternFill, Alignment
from pathlib import Path
HDR = PatternFill("solid", fgColor="C2571A")
wb = openpyxl.Workbook(); ws = wb.active; ws.title = "Rupee cost"
ws.append(["Input or calculation", "Value", "Source / note"])
for c in ws[1]:
    c.font = Font(bold=True, color="FFFFFF"); c.fill = HDR
rows = [
 ("Plan price per month (INR), before tax", 1000, "EXAMPLE VALUE, not a price: enter from vendor page, with date"),
 ("Tax rate shown or applicable (%)", 18, "EXAMPLE VALUE: confirm the rate with your accountant"),
 ("Included units per month", 500, "EXAMPLE VALUE: from vendor plan page"),
 ("Expected units per month", 650, "Your own estimate from the trial"),
 ("Charge per extra unit (INR), before tax", 1.5, "EXAMPLE VALUE: from vendor page"),
 ("Extra units", "=MAX(0,B5-B4)", "Expected minus included, not below zero"),
 ("Subscription with tax (INR)", "=B2*(1+B3/100)", "Plan price plus tax"),
 ("Extra units cost with tax (INR)", "=B7*B6*(1+B3/100)", "Extra units x charge x (1 + tax)"),
 ("Estimated monthly cost (INR)", '=IF(COUNT(B2,B3,B4,B5,B6)<5,"INCOMPLETE INPUT",B8+B9)', "Subscription plus extra units"),
]
for r in rows: ws.append(list(r))
ws.append([]); ws.append(["Note: example values are not prices. Replace every input with the figure you read on the vendor's page (with date) and confirm tax with your accountant."])
ws.column_dimensions["A"].width = 40; ws.column_dimensions["B"].width = 14; ws.column_dimensions["C"].width = 66
wb.save(Path(__file__).with_name("EB010_rupee_cost_worksheet.xlsx")); print("built")
