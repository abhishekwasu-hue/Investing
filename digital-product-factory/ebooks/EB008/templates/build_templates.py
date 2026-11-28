"""EB008 worksheet: time audit with share calculation and a two-audit comparison. Formulas recalculated."""
import openpyxl
from openpyxl.styles import Font, PatternFill, Alignment
from pathlib import Path
HDR = PatternFill("solid", fgColor="B8860B")
def hdr(ws, row=1):
    for c in ws[row]:
        c.font = Font(bold=True, color="FFFFFF"); c.fill = HDR; c.alignment = Alignment(wrap_text=True, vertical="center")
wb = openpyxl.Workbook(); ws = wb.active; ws.title = "Time audit"
ws.append(["Category", "Minutes logged", "Hours", "Share of logged time"]); hdr(ws)
cats = [("Client work", 1230), ("Business admin", 360), ("Sales and marketing", 420), ("Learning", 90), ("Messages and email", 510), ("Personal", 60)]
for i, (name, mins) in enumerate(cats, start=2):
    ws.append([name, mins, f"=B{i}/60", f"=B{i}/$B${len(cats)+2}"])
tot = len(cats) + 2
ws.append(["Total logged", f"=SUM(B2:B{tot-1})", f"=B{tot}/60", f"=SUM(D2:D{tot-1})"])
for r in range(2, tot + 1): ws[f"D{r}"].number_format = "0.0%"; ws[f"C{r}"].number_format = "0.0"
ws.append([]); ws.append(["Note: hypothetical week. Replace with your own log. Round logged times to five minutes."])
for col, w in zip("ABCD", [24, 16, 10, 22]): ws.column_dimensions[col].width = w
c = wb.create_sheet("Audit comparison")
c.append(["Category", "First audit share", "Second audit share", "Change (percentage points)"]); hdr(c)
first = [0.41, 0.12, 0.14, 0.03, 0.21, 0.02, 0.07]
second = [0.44, 0.10, 0.13, 0.05, 0.12, 0.03, 0.13]
names = ["Client work", "Business admin", "Sales and marketing", "Learning", "Messages and email", "Personal", "Interruptions (unlogged)"]
for i, (n, a, b) in enumerate(zip(names, first, second), start=2):
    c.append([n, a, b, f"=(C{i}-B{i})*100"])
last = len(names) + 1
c.append(["Total", f"=SUM(B2:B{last})", f"=SUM(C2:C{last})", ""])
for r in range(2, last + 2):
    c[f"B{r}"].number_format = "0.0%"; c[f"C{r}"].number_format = "0.0%"; c[f"D{r}"].number_format = "0.0"
c.append([]); c.append(["Check: each audit's shares should total 100%. Largest change: see column D."])
for col, w in zip("ABCD", [28, 20, 22, 26]): c.column_dimensions[col].width = w
wb.save(Path(__file__).with_name("EB008_time_audit.xlsx")); print("built")
