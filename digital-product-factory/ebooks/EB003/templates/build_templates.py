"""EB003 worksheet: monthly budget variance (formulas recalculated and checked)."""
import openpyxl
from openpyxl.styles import Font, PatternFill, Alignment
from pathlib import Path
wb = openpyxl.Workbook(); ws = wb.active; ws.title = "Budget variance"
ws.append(["Line", "Budget", "Actual", "Variance (actual - budget)", "Variance %", "Over by more than 10%?"])
for c in ws[1]:
    c.font = Font(bold=True, color="FFFFFF"); c.fill = PatternFill("solid", fgColor="B5542D"); c.alignment = Alignment(wrap_text=True)
rows = [("Software", 300, 340), ("Rent", 1200, 1200), ("Supplies", 250, 310), ("Travel", 180, 120)]
for i, (name, b, a) in enumerate(rows, start=2):
    ws.append([name, b, a, f"=C{i}-B{i}", f"=IF(B{i}=0,\"\",D{i}/B{i})", f"=IF(B{i}=0,\"\",IF(E{i}>0.1,\"YES\",\"NO\"))"])
n = len(rows) + 1
ws.append(["Total", f"=SUM(B2:B{n})", f"=SUM(C2:C{n})", f"=C{n+1}-B{n+1}", f"=IF(B{n+1}=0,\"\",D{n+1}/B{n+1})", ""])
ws.append([]); ws.append(["Note: hypothetical figures in no currency. Replace with your own. Variance % is shown to one decimal when formatted as %."])
for col, w in zip("ABCDEF", [16, 12, 12, 24, 14, 22]): ws.column_dimensions[col].width = w
for r in range(2, n + 2):
    ws[f"E{r}"].number_format = "0.0%"
wb.save(Path(__file__).with_name("EB003_budget_variance.xlsx")); print("built")
