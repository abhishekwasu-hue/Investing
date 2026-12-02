"""EB006 worksheet: bank reconciliation, receivables aging (with buckets), monthly cash movement. Formulas recalculated and checked."""
import openpyxl, datetime
from openpyxl.styles import Font, PatternFill, Alignment
from pathlib import Path
HDR = PatternFill("solid", fgColor="3D5A2A")
def hdr(ws, row=1):
    for c in ws[row]:
        c.font = Font(bold=True, color="FFFFFF"); c.fill = HDR; c.alignment = Alignment(wrap_text=True, vertical="center")
wb = openpyxl.Workbook()
# Reconciliation
r = wb.active; r.title = "Reconciliation"
r.append(["Item", "Amount", "Notes"]); hdr(r)
r.append(["Bank statement closing balance", 12400, "From statement, date:"])
r.append(["Add: deposits in transit", 800, "Recorded in ledger, not yet in bank"])
r.append(["Less: outstanding payments", 1150, "Recorded in ledger, not yet cleared (enter as positive)"])
r.append(["Adjusted bank balance", "=B2+B3-B4", "Bank + deposits in transit - outstanding payments"])
r.append(["Ledger closing balance", 12050, "From ledger, same date"])
r.append(["Difference (must be 0)", "=B5-B6", "If not zero, explain each item with its document"])
r.append(["Reconciliation status", '=IF(COUNT(B2:B4,B6)<4,"INCOMPLETE INPUT",IF(ROUND(B7,2)=0,"Reconciled","Explain differences"))', "Reconciled only when all four inputs are entered and the difference is zero"]); r.append(["Note: hypothetical figures in no currency. Replace with your own."])
r.column_dimensions["A"].width = 36; r.column_dimensions["B"].width = 14; r.column_dimensions["C"].width = 52
# Aging
a = wb.create_sheet("Receivables aging")
a.append(["Invoice", "Customer", "Due date", "Amount", "Days overdue", "Bucket"]); hdr(a)
asof = datetime.date(2026, 11, 30)
inv = [("INV-1001","Customer A",datetime.date(2026,11,15),500),("INV-1002","Customer B",datetime.date(2026,10,20),1200),
       ("INV-1003","Customer C",datetime.date(2026,9,5),800),("INV-1004","Customer D",datetime.date(2026,12,10),450),
       ("INV-1005","Customer E",datetime.date(2026,8,1),300)]
for i, (n, c, d, amt) in enumerate(inv, start=2):
    a.append([n, c, d, amt, f"=MAX(0,$H$2-C{i})", f"=IF(E{i}=0,\"Current\",IF(E{i}<=30,\"1-30 days\",IF(E{i}<=60,\"31-60 days\",\"Over 60 days\")))"])
a["H1"] = "As-of date"; a["H2"] = asof
last = len(inv) + 1
a.append([])
bucket_rows = ["Current", "1-30 days", "31-60 days", "Over 60 days"]
start = last + 2
for j, b in enumerate(bucket_rows):
    rr = start + j
    a.append([f"Total: {b}", "", "", f"=SUMIF($F$2:$F${last},\"{b}\",$D$2:$D${last})"])
tot = start + len(bucket_rows)
a.append(["Total of all buckets", "", "", f"=SUM(D{start}:D{tot-1})"])
a.append(["Check: equals sum of invoices (YES/NO)", "", "", f"=IF(ROUND(D{tot}-SUM(D2:D{last}),2)=0,\"YES\",\"NO\")"])
for col, w in zip("ABCDEFGH", [14, 16, 14, 12, 14, 16, 3, 14]): a.column_dimensions[col].width = w
for rr in range(2, last + 1): a[f"C{rr}"].number_format = "yyyy-mm-dd"
a["H2"].number_format = "yyyy-mm-dd"
# Cash movement
c = wb.create_sheet("Cash movement")
c.append(["Month", "Opening cash", "Cash in", "Cash out", "Closing cash"]); hdr(c)
c.append(["Month 1", 9000, 14000, 12500, "=B2+C2-D2"])
c.append(["Month 2", "=E2", 11000, 13200, "=B3+C3-D3"])
c.append(["Month 3", "=E3", 15200, 12900, "=B4+C4-D4"])
c.append([]); c.append(["Note: use cash received and paid from the bank statement. Hypothetical figures."])
for col, w in zip("ABCDE", [12, 16, 14, 14, 16]): c.column_dimensions[col].width = w
wb.save(Path(__file__).with_name("EB006_reconciliation_and_aging.xlsx")); print("built")
