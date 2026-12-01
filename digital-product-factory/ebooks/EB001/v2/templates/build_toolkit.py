"""EB001 V2 Editable Business Toolkit. Synthetic example values only; formulas are checked by LibreOffice recalculation."""
import openpyxl, datetime
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.worksheet.datavalidation import DataValidation
from pathlib import Path
COL = {"navy":"1B2A4A","royal":"2F5DBA","emerald":"1E8E5A","purple":"6B3FA0","orange":"E8772E","gold":"D9A400","red":"B3261E","grey":"F2F4F7"}
def style_header(ws, row, color):
    for c in ws[row]:
        c.font = Font(bold=True, color="FFFFFF"); c.fill = PatternFill("solid", fgColor=COL[color]); c.alignment = Alignment(wrap_text=True, vertical="center")
def title(ws, text, sub, color):
    ws["A1"] = text; ws["A1"].font = Font(bold=True, size=14, color=COL[color])
    ws["A2"] = sub; ws["A2"].font = Font(italic=True, color="4A5366")
wb = openpyxl.Workbook()
# 1 Readiness scorecard
ws = wb.active; ws.title = "1 Readiness scorecard"
title(ws, "AI Business Readiness Scorecard", "Score each task 1–5 (higher = better fit for a first AI task). Synthetic example rows.", "navy")
ws.append([]); ws.append(["Task", "Time spent (1–5, higher better)", "Repeatability (1–5, higher better)", "Error cost (1–5, higher worse)", "Data sensitivity (1–5, higher worse)", "Result (rules applied in order)", "Rule matched"])
style_header(ws, 4, "royal")
rows = [("Reply to routine enquiries",4,5,2,1),("Monthly bank reconciliation",3,4,4,4),("Weekly stock count summary",4,4,2,1),("Price changes",2,2,5,2)]
for i, r in enumerate(rows, start=5):
    ws.append(list(r) + [f'=IF(OR(E{i}>=4,D{i}>=4),"Not a first task: review risk first",IF(AND(B{i}>=4,C{i}>=4,D{i}<=2,E{i}<=2),"Strong first task",IF(AND(B{i}>=3,C{i}>=3,D{i}<=3,E{i}<=3),"Possible, with review and checker","Weak first task")))', f'=IF(OR(E{i}>=4,D{i}>=4),1,IF(AND(B{i}>=4,C{i}>=4,D{i}<=2,E{i}<=2),2,IF(AND(B{i}>=3,C{i}>=3,D{i}<=3,E{i}<=3),3,4)))'])
dv = DataValidation(type="whole", operator="between", formula1="1", formula2="5", allow_blank=True); ws.add_data_validation(dv); dv.add("B5:E20")
ws.append([]); ws.append(["Rules are applied in order: 1 = error cost or sensitivity of 4+; 2 = strong (time≥4, repeat≥4, error≤2, sensitivity≤2); 3 = possible with review (all ≥3 / ≤3); 4 = weak. Scores are not added together."])
for c, w in zip("ABCDEFG", [34, 16, 18, 22, 26, 26, 18]): ws.column_dimensions[c].width = w
# 2 Tool comparison
ws = wb.create_sheet("2 Tool comparison")
title(ws, "AI Tool Comparison Matrix (weighted)", "Enter your own trial scores (1–5). Vendor prices and data terms: read on the vendor page and record the date.", "royal")
ws.append([]); ws.append(["Criterion", "Weight", "Tool A score", "Tool B score", "Tool C score"]); style_header(ws, 4, "royal")
crit = [("Fit to task (trial)",0.30,4,3,5),("Accuracy on 5 synthetic tasks",0.25,4,4,3),("Data terms read and acceptable",0.20,5,3,4),("Language support for my team",0.15,3,4,4),("Total monthly cost fits budget",0.10,4,5,3)]
for i, r in enumerate(crit, start=5): ws.append(list(r))
ws.append(["Weighted total (out of 5)", "=SUM(B5:B9)", "=SUMPRODUCT($B$5:$B$9,C5:C9)", "=SUMPRODUCT($B$5:$B$9,D5:D9)", "=SUMPRODUCT($B$5:$B$9,E5:E9)"])
ws.append(["Check: weights total 1.00", "=IF(ROUND(B10,2)=1,\"YES\",\"NO\")"])
ws.append([]); ws.append(["Price and date read (per tool)", "", "", "", ""])
ws.append(["Tool name / plan / price in your currency / date read / tax note", "", "", "", ""])
for c, w in zip("ABCDE", [46, 12, 16, 16, 16]): ws.column_dimensions[c].width = w
# 3 Business facts sheet
ws = wb.create_sheet("3 Business facts sheet")
title(ws, "Business Facts Sheet", "The approved facts the AI tools may use. Fill in your own; update with a date when anything changes.", "emerald")
ws.append([]); ws.append(["Fact", "Value (synthetic example)", "Source / owner", "Date checked"]); style_header(ws, 4, "emerald")
facts = [("Business name","Example Crafts Studio","Owner","2026-11-28"),("Opening hours","Mon–Sat 10:00–18:00","Owner","2026-11-28"),("Delivery time (standard)","3–5 working days","Logistics lead","2026-11-28"),("Returns window","14 days with receipt","Policy document v2","2026-11-28"),("Price list version","v3, 1 Nov 2026","Owner","2026-11-28")]
for f in facts: ws.append(list(f))
for c, w in zip("ABCD", [28, 36, 26, 16]): ws.column_dimensions[c].width = w
# 4 Content calendar
ws = wb.create_sheet("4 Content calendar")
title(ws, "Marketing Content Calendar (8 weeks)", "Enter the start date in B3. Each week's date is calculated. Every post needs a claims-register check before publication.", "purple")
ws["A3"] = "Start date (Monday)"; ws["B3"] = datetime.date(2026,12,7); ws["B3"].number_format = "yyyy-mm-dd"
ws.append([]); ws.append(["Week", "Date", "Pillar", "Channel", "Format", "Claims checked? (YES/NO)", "Published? (YES/NO)"]); style_header(ws, 5, "purple")
pillars = ["Storing spices","Cooking basics","Ordering in bulk","Storing spices","Cooking basics","Ordering in bulk","Storing spices","Cooking basics"]
for w in range(1, 9):
    r = 5 + w
    ws.append([w, f"=$B$3+7*(A{r}-1)", pillars[w-1], "Email", "Checklist", "NO", "NO"])
    ws[f"B{r}"].number_format = "yyyy-mm-dd"
dv2 = DataValidation(type="list", formula1='"YES,NO"', allow_blank=True); ws.add_data_validation(dv2); dv2.add("F6:G13")
ws.append([]); ws.append(["Summary: weeks with claims checked", "", "", "", "", '=COUNTIF(F6:F13,"YES")'])
for c, w in zip("ABCDEFG", [30, 14, 18, 14, 14, 24, 18]): ws.column_dimensions[c].width = w
# 5 Sales follow-up tracker
ws = wb.create_sheet("5 Sales follow-up tracker")
title(ws, "Sales Follow-up Tracker", "As-of date in B3. Days since contact and overdue flags are calculated.", "orange")
ws["A3"] = "As-of date"; ws["B3"] = datetime.date(2026,12,10); ws["B3"].number_format = "yyyy-mm-dd"
ws.append([]); ws.append(["Lead (synthetic)", "Stage", "Last contact", "Next step date", "Days since contact", "Next step overdue?"]); style_header(ws, 5, "orange")
leads = [("Lead A","Quote sent",datetime.date(2026,12,2),datetime.date(2026,12,9)),("Lead B","Discovery",datetime.date(2026,12,8),datetime.date(2026,12,12)),("Lead C","Decision",datetime.date(2026,11,20),datetime.date(2026,12,5))]
for i, (n, s, lc, nd) in enumerate(leads, start=6):
    ws.append([n, s, lc, nd, f"=$B$3-C{i}", f"=IF(D{i}<$B$3,\"YES\",\"NO\")"])
    ws[f"C{i}"].number_format = "yyyy-mm-dd"; ws[f"D{i}"].number_format = "yyyy-mm-dd"
ws.append([]); ws.append(["Overdue count", "", "", "", "", '=COUNTIF(F6:F8,"YES")'])
for c, w in zip("ABCDEF", [18, 16, 14, 16, 20, 20]): ws.column_dimensions[c].width = w
# 6 Cash flow
ws = wb.create_sheet("6 Cash flow")
title(ws, "Cash Flow Worksheet (3 months)", "Cash received and paid, from the bank statement. Synthetic example figures, no currency.", "emerald")
ws.append([]); ws.append(["Month", "Opening cash", "Cash in", "Cash out", "Closing cash"]); style_header(ws, 4, "emerald")
ws.append(["Month 1", 6000, 4200, 3100, "=B5+C5-D5"]); ws.append(["Month 2", "=E5", 2800, 3300, "=B6+C6-D6"]); ws.append(["Month 3", "=E6", 3500, 2900, "=B7+C7-D7"])
ws.append([]); ws.append(["Check: closing cash equals opening + in − out for every row", "=IF(AND(E5=B5+C5-D5,E6=B6+C6-D6,E7=B7+C7-D7),\"YES\",\"NO\")"])
for c, w in zip("ABCDE", [16, 16, 14, 14, 16]): ws.column_dimensions[c].width = w
# 7 AI ROI calculator
ws = wb.create_sheet("7 AI ROI calculator")
title(ws, "AI ROI Calculator", "Inputs in column B (synthetic example). Net benefit is money; the ROI ratio is a separate number.", "gold")
ws.append([]); ws.append(["Item", "Value", "Note"]); style_header(ws, 4, "gold")
ws.append(["Hours per week before", 5, "Timed log, at least two weeks"])          # row5
ws.append(["Hours per week after", 3, "Timed log, at least two weeks"])          # row6
ws.append(["Checking time per week (hours)", 0.5, "Count the time you check AI output"])  # row7
ws.append(["Net hours saved per week", "=B5-(B6+B7)", "Before − (after + checking)"])     # row8
ws.append(["Hourly value (your figure)", 20, "Your own basis, in your currency"])     # row9
ws.append(["Weekly value of time saved", "=B8*B9", "Net hours × hourly value"])      # row10
ws.append(["Monthly value (× 4.33)", "=B10*4.33", "Average weeks per month"])        # row11
ws.append(["Monthly tool cost", 40, "Plan price plus usage, with tax if applicable"])  # row12
ws.append(["Other monthly costs", 0, "Setup amortised, training, etc."])            # row13
ws.append(["Monthly net benefit (money)", "=B11-B12-B13", "Monthly value − monthly cost − other costs"])  # row14
ws.append(["ROI ratio (per month, no units)", "=IF(B12+B13=0,\"\",B14/(B12+B13))", "Net benefit ÷ total monthly cost"])  # row15
ws.append(["Decision (rule written before the test)", "=IF(B14>0,\"Continue if error count is stable\",\"Revise or stop\")", "Apply your written rule; error count checked separately"])
for c, w in zip("ABC", [40, 22, 52]): ws.column_dimensions[c].width = w
# 8 Automation planning sheet
ws = wb.create_sheet("8 Automation planning")
title(ws, "Automation Planning Sheet", "One line per automation. Test cases and approvals before go-live.", "navy")
ws.append([]); ws.append(["Automation", "Trigger", "Steps (plain words)", "Human approval point", "Test cases passed (of 8)", "Go-live allowed? (YES only when 8 of 8)", "Owner", "Last review"]); style_header(ws, 4, "navy")
ws.append(["Enquiry intake (example)", "New form submission", "Check required fields; add row; notify owner", "None (no customer message sent)", 8, "=IF(E5=8,\"YES\",\"NO\")", "Owner", "2026-11-28"])
ws.append(["Reminder for unpaid invoice (example)", "Invoice 7 days overdue", "Draft reminder from template; log", "Owner approves each reminder", 6, "=IF(E6=8,\"YES\",\"NO\")", "Bookkeeper", "2026-11-28"])
for c, w in zip("ABCDEFGH", [30, 24, 36, 30, 22, 26, 14, 14]): ws.column_dimensions[c].width = w
# 9 SOP template
ws = wb.create_sheet("9 SOP template")
title(ws, "Business Process SOP Template", "Copy this sheet for each process. Fill every field; write 'To confirm' where unknown.", "royal")
ws.append([]); ws.append(["Field", "Content"]); style_header(ws, 4, "royal")
for f in ["Process name","Purpose","Owner","Trigger (when does it start?)","Inputs needed","Steps (numbered, one action each)","Checks before the next step","Exceptions and who handles them","Records kept and where","Review date"]:
    ws.append([f, ""])
ws.column_dimensions["A"].width = 34; ws.column_dimensions["B"].width = 70
# 10 Security checklist
ws = wb.create_sheet("10 Data security checklist")
title(ws, "AI Data Security Checklist", "Answer YES or NO. The score is calculated.", "red")
ws.append([]); ws.append(["Check", "Answer (YES/NO)"]); style_header(ws, 4, "red")
items = ["Data classes (public, internal, personal, sensitive) written and shared","Personal and sensitive data redacted before any AI use","AI account uses the training setting I have checked and recorded","Vendor data terms read on the vendor's own site, date recorded","Staff know which data may not be pasted into AI tools","Passwords and one-time codes never shared or pasted","Shared accounts reviewed; former staff access removed","Customer request channel (access, correction, deletion) exists","Backups of key records tested by a restore","Breach response: who is told, in what order, is written"]
start = 5
for i, t in enumerate(items): ws.append([t, "NO"])
end = start + len(items) - 1
dv3 = DataValidation(type="list", formula1='"YES,NO"', allow_blank=False); ws.add_data_validation(dv3); dv3.add(f"B{start}:B{end}")
ws.append([]); ws.append(["Score (YES count out of 10)", f'=COUNTIF(B{start}:B{end},"YES")'])
ws.column_dimensions["A"].width = 80; ws.column_dimensions["B"].width = 18
# 11 Prompt testing tracker
ws = wb.create_sheet("11 Prompt testing tracker")
title(ws, "Prompt Testing Tracker", "Record every real test: model, date, synthetic input, output and evaluation. Result: PASS, FAIL or NOT RUN.", "purple")
ws.append([]); ws.append(["Prompt ID", "Category", "Model name and version", "Test date", "Synthetic input used", "Output summary", "Result (PASS/FAIL/NOT RUN)", "Errors found", "Evaluator"]); style_header(ws, 4, "purple")
ids = [("MR-01","Market Research"),("MR-02","Market Research"),("MK-01","Marketing"),("MK-02","Marketing"),("SL-01","Sales"),("SL-02","Sales"),("CS-01","Customer Service"),("CS-02","Customer Service"),("FM-01","Financial Management"),("FM-02","Financial Management"),("BO-01","Business Operations"),("BO-02","Business Operations"),("PR-01","Productivity"),("PR-02","Productivity"),("AU-01","Automation"),("BP-01","Business Planning"),("DS-01","Decision Support"),("DS-02","Decision Support")]
for pid, cat in ids: ws.append([pid, cat, "", "", "", "", "NOT RUN", "", ""])
dv4 = DataValidation(type="list", formula1='"PASS,FAIL,NOT RUN"', allow_blank=False); ws.add_data_validation(dv4); dv4.add("G5:G22")
ws.append([]); ws.append(["Count NOT RUN", "", "", "", "", "", '=COUNTIF(G5:G22,"NOT RUN")'])
ws.append(["Count PASS", "", "", "", "", "", '=COUNTIF(G5:G22,"PASS")'])
for c, w in zip("ABCDEFGHI", [12, 22, 24, 12, 26, 30, 22, 26, 16]): ws.column_dimensions[c].width = w
# 12 90-day planner
ws = wb.create_sheet("12 90-day planner")
title(ws, "90-Day AI Implementation Planner", "One process at a time. Mark status: TODO, DOING, DONE. Progress is calculated.", "navy")
ws.append([]); ws.append(["Week", "Phase", "Main task", "Owner", "Exit check (must be true to move on)", "Status"]); style_header(ws, 4, "navy")
plan = [(1,"Assess and choose","Readiness scorecard and baseline start"),(2,"Assess and choose","Baseline continues; choose one tool"),(3,"Assess and choose","Business facts sheet and data classes"),(4,"Assess and choose","Exit check: one task, one baseline, one tool"),(5,"Pilot","Pilot on 5–10 synthetic examples"),(6,"Pilot","Pilot on real examples; each output reviewed"),(7,"Pilot","Prompt testing tracker updated"),(8,"Pilot","Exit check: error rate and net time known"),(9,"Operate and measure","Weekly measure review"),(10,"Operate and measure","Weekly measure review; claims or data check"),(11,"Operate and measure","Monthly ROI calculation"),(12,"Operate and measure","Continue, revise or stop decision written"),(13,"Extend or stop","Next process chosen; governance page updated")]
for w, ph, task in plan:
    r = 5 + w - 1
    ws.append([w, ph, task, "Owner", "Written check (fill in)", "TODO"])
dv5 = DataValidation(type="list", formula1='"TODO,DOING,DONE"', allow_blank=False); ws.add_data_validation(dv5); dv5.add("F5:F17")
ws.append([]); ws.append(["Weeks DONE", "", "", "", "", '=COUNTIF(F5:F17,"DONE")'])
ws.append(["Progress (DONE / 13)", "", "", "", "", '=F19/13'])
ws["F20"].number_format = "0%"
for c, w in zip("ABCDEF", [8, 22, 44, 14, 40, 14]): ws.column_dimensions[c].width = w
for s in wb.worksheets:
    s.sheet_view.showGridLines = True
    s.freeze_panes = None
wb.save(Path(__file__).with_name("EB001_V2_Editable_Business_Toolkit.xlsx")); print("built")
