"""EB004 worksheet: measurement weekly table with averages and first-vs-last-four comparison (formulas checked)."""
import openpyxl
from openpyxl.styles import Font, PatternFill, Alignment
from pathlib import Path
wb = openpyxl.Workbook(); ws = wb.active; ws.title = "Weekly measures"
hdr = ["Week", "Visits", "Enquiries", "Quotes sent", "Quotes accepted", "Enquiry rate (enq/visits)", "Acceptance rate (accepted/quotes)"]
ws.append(hdr)
for c in ws[1]:
    c.font = Font(bold=True, color="FFFFFF"); c.fill = PatternFill("solid", fgColor="1D6F6A"); c.alignment = Alignment(wrap_text=True)
data = [(1,400,20,8,3),(2,420,22,9,3),(3,380,18,7,2),(4,410,21,8,4),(5,450,25,10,4),(6,440,24,9,5),(7,460,26,11,5),(8,430,23,10,4)]
for i, (w, v, e, q, a) in enumerate(data, start=2):
    ws.append([w, v, e, q, a, f"=C{i}/B{i}", f"=IF(D{i}=0,\"\",E{i}/D{i})"])
ws.append([])
ws.append(["Average (weeks 1-8)", "=AVERAGE(B2:B9)", "=AVERAGE(C2:C9)", "=AVERAGE(D2:D9)", "=AVERAGE(E2:E9)", "=AVERAGE(F2:F9)", "=AVERAGE(G2:G9)"])
ws.append(["Average weeks 1-4", "=AVERAGE(B2:B5)", "=AVERAGE(C2:C5)", "=AVERAGE(D2:D5)", "=AVERAGE(E2:E5)", "=AVERAGE(F2:F5)", "=AVERAGE(G2:G5)"])
ws.append(["Average weeks 5-8", "=AVERAGE(B6:B9)", "=AVERAGE(C6:C9)", "=AVERAGE(D6:D9)", "=AVERAGE(E6:E9)", "=AVERAGE(F6:F9)", "=AVERAGE(G6:G9)"])
ws.append(["Change (weeks 5-8 vs 1-4)", "=B13-B12", "=C13-C12", "=D13-D12", "=E13-E12", "=F13-F12", "=G13-G12"])
ws.append([]); ws.append(["Note: hypothetical figures for illustration. Replace with your own. Rates use the same definitions every week."])
for col in "ABCDEFG": ws.column_dimensions[col].width = 18
for r in range(2, 16):
    ws[f"F{r}"].number_format = "0.0%"; ws[f"G{r}"].number_format = "0.0%"
wb.save(Path(__file__).with_name("EB004_measurement.xlsx")); print("built")
