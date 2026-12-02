"""EB007 worksheet: replenishment (moving average, lead-time demand, reorder point) and count variance. Formulas recalculated."""
import openpyxl
from openpyxl.styles import Font, PatternFill, Alignment
from pathlib import Path
HDR = PatternFill("solid", fgColor="8A3B6B")
def hdr(ws, row=1):
    for c in ws[row]:
        c.font = Font(bold=True, color="FFFFFF"); c.fill = HDR; c.alignment = Alignment(wrap_text=True, vertical="center")
wb = openpyxl.Workbook(); ws = wb.active; ws.title = "Replenishment"
ws.append(["SKU", "Wk1", "Wk2", "Wk3", "Wk4", "Wk5", "Wk6", "Wk7", "Wk8", "4-week avg (wk5-8)", "Lead time (weeks)", "Lead-time demand", "Safety stock (units)", "Reorder point", "On hand", "On order", "Position (on hand + on order)", "Order? (YES/NO)", "Order quantity to reach target (whole units, rounded up)"])
hdr(ws)
items = [
 ("HM-101", [10,12,9,11,12,15,9,14], 2, 6, 20, 0),
 ("HM-205", [4,5,3,4,6,5,4,4], 3, 3, 8, 0),
 ("HM-310", [20,22,25,18,21,19,23,22], 1, 10, 25, 15),
]
for i, (sku, sales, lt, ss, oh, oo) in enumerate(items, start=2):
    row = [sku] + sales + [f"=AVERAGE(F{i}:I{i})", lt, f"=J{i}*K{i}", ss, f"=L{i}+M{i}", oh, oo, f"=O{i}+P{i}", f"=IF(Q{i}<=N{i},\"YES\",\"NO\")", f"=IF(R{i}=\"YES\",ROUNDUP(N{i}-Q{i},0),0)"]
    ws.append(row)
ws.append([]); ws.append(["Note: hypothetical figures. Weeks are oldest (Wk1) to newest (Wk8); the average uses the last four weeks (Wk5–Wk8). Adjust for promotions before using. Safety stock is set by the owner."])
ws.column_dimensions["A"].width = 12
for col in range(2, 20): ws.column_dimensions[openpyxl.utils.get_column_letter(col)].width = 13
c = wb.create_sheet("Count variance")
c.append(["SKU", "System qty", "Counted qty", "Variance (counted - system)", "Unit cost", "Value of variance", "Investigate? (above threshold)"]); hdr(c)
c.append(["Threshold (value)", "", "", "", "", 50, ""])
counts = [("HM-101",20,19,12.5),("HM-205",8,8,4.0),("HM-310",40,36,6.0)]
for i, (sku, sys_q, cnt, cost) in enumerate(counts, start=3):
    c.append([sku, sys_q, cnt, f"=C{i}-B{i}", cost, f"=D{i}*E{i}", f"=IF(ABS(F{i})>$F$2,\"YES\",\"NO\")"])
c.append(["Total", "", "", "", "", "=SUM(F3:F5)", ""])
for col, w in zip("ABCDEFG", [16, 12, 12, 26, 12, 18, 26]): c.column_dimensions[col].width = w
wb.save(Path(__file__).with_name("EB007_replenishment_worksheet.xlsx")); print("built")
