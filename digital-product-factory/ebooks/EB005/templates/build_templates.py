"""EB005 worksheet: weekly service-response tracker with within-standard counts and median (formulas checked)."""
import openpyxl
from openpyxl.styles import Font, PatternFill, Alignment
from pathlib import Path
wb = openpyxl.Workbook(); ws = wb.active; ws.title = "Response log"
hdr = ["Case ID", "Tier", "Hours to acknowledge", "Hours to answer", "Standard hours to answer", "Within standard? (YES/NO)"]
ws.append(hdr)
for c in ws[1]:
    c.font = Font(bold=True, color="FFFFFF"); c.fill = PatternFill("solid", fgColor="2B5D8C"); c.alignment = Alignment(wrap_text=True)
cases = [("C01","Standard",2,20,72),("C02","Priority",1,6,24),("C03","Standard",4,60,72),("C04","Priority",0.5,10,24),
         ("C05","Standard",3,30,72),("C06","Priority",2,30,24),("C07","Standard",1,15,72),("C08","Priority",1,22,24)]
for i, (cid, tier, ack, ans, std) in enumerate(cases, start=2):
    ws.append([cid, tier, ack, ans, std, f"=IF(D{i}<=E{i},\"YES\",\"NO\")"])
last = len(cases) + 1
ws.append([])
ws.append(["Median hours to answer (all)", "", "", f"=MEDIAN(D2:D{last})"])
ws.append(["Share within standard", "", "", f"=COUNTIF(F2:F{last},\"YES\")/COUNTA(F2:F{last})"])
ws.append(["Median hours to answer, Priority", "", "", ""])
from openpyxl.worksheet.formula import ArrayFormula
pr = ws.max_row
ws[f"D{pr}"] = ArrayFormula(f"D{pr}", f"=MEDIAN(IF(B2:B{last}=\"Priority\",D2:D{last}))")
ws.append([]); ws.append(["Note: hypothetical cases. Replace with your record. Use median, not average, for response times."])
for col, w in zip("ABCDEF", [22, 12, 20, 18, 24, 26]): ws.column_dimensions[col].width = w
ws[f"D{last+3}"].number_format = "0.0%"
wb.save(Path(__file__).with_name("EB005_service_response_tracker.xlsx")); print("built")
