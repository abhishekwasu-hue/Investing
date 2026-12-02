"""Fixture tests for business workbooks (EB002-EB010).
Each case copies a template, sets synthetic inputs (normal, zero, missing, boundary),
recalculates the copy in LibreOffice headless, and compares each result with a value
computed independently in Python. Writes a markdown result table.
usage: python3 tools/business_workbook_tests.py <out.md>"""
import openpyxl, subprocess, tempfile, os, sys, math
from datetime import datetime
BASE = "ebooks"
def recalc(src, outdir):
    """Fail closed: a non-zero exit or a missing/stale output file raises."""
    import time
    started = time.time()
    r = subprocess.run(["soffice", "--headless", "--calc", "--convert-to", "xlsx", "--outdir", outdir, src],
                       capture_output=True, text=True, timeout=180)
    out = os.path.join(outdir, os.path.basename(src))
    if r.returncode != 0 or not os.path.exists(out) or os.path.getmtime(out) < started - 1:
        raise RuntimeError(f"recalculation failed for {src}: rc={r.returncode} {r.stderr[:200]}")
    return out
def same(got, exp):
    if exp == "":
        return got in ("", None)
    if isinstance(exp, float) or (isinstance(exp, int) and not isinstance(exp, bool)):
        return isinstance(got, (int, float)) and math.isclose(got, exp, rel_tol=1e-9, abs_tol=1e-9)
    return got == exp
# EB004 expected values, computed independently from the synthetic inputs
V = [400,420,380,410,450,440,460,430]; E = [20,22,18,21,25,24,26,23]
F = [e/v for e, v in zip(E, V)]
W1_4 = sum(F[:4])/4; W5_8 = sum(F[4:])/4
CASES = []
def case(book, tpl, name, inputs, checks):
    CASES.append((book, tpl, name, inputs, checks))
# ---- EB002
case("EB002","EB002_worksheets.xlsx","normal",{},[
 ("Capacity","B4",1012,"billable hours = 46 x 22"),
 ("Capacity","B6",40000/1012,"required rate = 40000 / 1012"),
 ("Capacity","B8",22*0.7,"plannable hours = 22 x (1 - 0.3)")])
case("EB002","EB002_worksheets.xlsx","zero working weeks",{("Capacity","B2"):0},[
 ("Capacity","B4",0,"billable hours = 0"),
 ("Capacity","B6","","required rate blank (no #DIV/0!)")])
# ---- EB003
case("EB003","EB003_budget_variance.xlsx","normal",{},[
 ("Budget variance","D6",40,"total variance = 1970 - 1930"),
 ("Budget variance","F2","YES","Software 340 vs 300 is over 10%"),
 ("Budget variance","F3","NO","Rent on budget"),
 ("Budget variance","F4","YES","Supplies 310 vs 250 is over 10%"),
 ("Budget variance","F5","NO","Travel under budget")])
case("EB003","EB003_budget_variance.xlsx","zero budget line",{("Budget variance","B3"):0},[
 ("Budget variance","E3","","variance % blank when budget is 0"),
 ("Budget variance","F3","","flag blank when budget is 0")])
# ---- EB004
case("EB004","EB004_measurement.xlsx","normal",{},[
 ("Weekly measures","F2",0.05,"enquiry rate week 1 = 20/400"),
 ("Weekly measures","F12",W1_4,"average enquiry rate weeks 1-4"),
 ("Weekly measures","F13",W5_8,"average enquiry rate weeks 5-8"),
 ("Weekly measures","F14",W5_8-W1_4,"change weeks 5-8 vs 1-4")])
case("EB004","EB004_measurement.xlsx","week 8 missing",{("Weekly measures","B9"):None},[
 ("Weekly measures","F9","","rate blank for missing visits"),
 ("Weekly measures","F11","INCOMPLETE","all-weeks average refuses incomplete data"),
 ("Weekly measures","F12",W1_4,"weeks 1-4 still complete"),
 ("Weekly measures","F13","INCOMPLETE","weeks 5-8 refuse incomplete data")])
# ---- EB005
case("EB005","EB005_service_response_tracker.xlsx","normal",{},[
 ("Response log","D12",7/8,"share within standard = 7 YES / 8 records"),
 ("Response log","D11",21,"median hours all = 21"),
 ("Response log","D13",16,"median hours Priority = 16"),
 ("Response log","F7","NO","C06 30h vs 24h standard")])
case("EB005","EB005_service_response_tracker.xlsx","one hours value missing",{("Response log","D2"):None},[
 ("Response log","F2","","blank hours not counted as YES"),
 ("Response log","D12",6/7,"share uses 7 answered records"),
 ("Response log","D11",22,"median ignores blank")])
case("EB005","EB005_service_response_tracker.xlsx","all hours missing",{("Response log",f"D{r}"):None for r in range(2,10)},[
 ("Response log","D12","","share blank when no records (no #DIV/0!)")])
# ---- EB006
case("EB006","EB006_reconciliation_and_aging.xlsx","normal",{},[
 ("Reconciliation","B5",12050,"adjusted bank = 12400 + 800 - 1150"),
 ("Reconciliation","B7",0,"difference = 0"),
 ("Reconciliation","B8","Reconciled","status"),
 ("Receivables aging","D8",450,"current bucket"),
 ("Receivables aging","D9",500,"1-30 days bucket"),
 ("Receivables aging","D10",1200,"31-60 days bucket"),
 ("Receivables aging","D11",1100,"over 60 days bucket"),
 ("Receivables aging","D13","YES","buckets equal invoice total"),
 ("Cash movement","E4",10600,"closing cash month 3")])
case("EB006","EB006_reconciliation_and_aging.xlsx","deposit in transit blank",{("Reconciliation","B3"):None},[
 ("Reconciliation","B8","INCOMPLETE INPUT","blank input cannot show Reconciled")])
# ---- EB007
case("EB007","EB007_replenishment_worksheet.xlsx","normal",{},[
 ("Replenishment","J2",12.5,"4-week average HM-101"),
 ("Replenishment","N2",31,"reorder point HM-101 = 25 + 6"),
 ("Replenishment","R2","YES","HM-101 at or below point"),
 ("Replenishment","S2",24,"order quantity = roundup(43.5 - 20), cycle 1 week"),
 ("Replenishment","S3",14,"order quantity HM-205 = roundup(22.0 - 8)")])
case("EB007","EB007_replenishment_worksheet.xlsx","position exactly at reorder point",{("Replenishment","O2"):31},[
 ("Replenishment","R2","YES","flag at equality"),
 ("Replenishment","S2",13,"at reorder point: roundup(43.5 - 31)")])
case("EB007","EB007_replenishment_worksheet.xlsx","count threshold 5",{("Count variance","F2"):5},[
 ("Count variance","G3","YES","-12.5 value above threshold 5"),
 ("Count variance","G4","NO","no variance"),
 ("Count variance","G5","YES","-24 above threshold 5")])
# ---- EB008
case("EB008","EB008_time_audit.xlsx","normal",{},[
 ("Time audit","B8",2670,"total logged minutes"),
 ("Time audit","D2",1230/2670,"client share"),
 ("Time audit","D8",1.0,"shares total 100%"),
 ("Audit comparison","D2",3.0,"client change in points"),
 ("Audit comparison","D8",6.0,"interruptions change in points")])
case("EB008","EB008_time_audit.xlsx","all minutes zero",{("Time audit",f"B{r}"):0 for r in range(2,8)},[
 ("Time audit","D2","","share blank when total is 0 (no #DIV/0!)"),
 ("Time audit","D8",0,"sum of blanks = 0")])
# ---- EB009
case("EB009","EB009_cost_and_test_log.xlsx","normal",{},[
 ("Running cost","B5",1760,"monthly units = 20 x 22 x 4"),
 ("Running cost","B11",20,"estimated cost = 20 + 0 overage"),
 ("Test and run log summary","G2",2/180,"failure rate enquiry intake"),
 ("Test and run log summary","H3",14/120,"exception rate availability"),
 ("Test and run log summary","H4","YES","outcomes equal runs")])
case("EB009","EB009_cost_and_test_log.xlsx","runs per day 120",{("Running cost","B2"):120},[
 ("Running cost","B7",8560,"units above included"),
 ("Running cost","B10",85.6,"overage cost = 8560 x 0.01"),
 ("Running cost","B11",105.6,"estimated monthly cost")])
case("EB009","EB009_cost_and_test_log.xlsx","runs zero for enquiry intake",{("Test and run log summary","B2"):0},[
 ("Test and run log summary","G2","","failure rate blank when runs = 0"),
 ("Test and run log summary","H4","NO","outcomes no longer equal runs")])
# ---- EB010
case("EB010","EB010_rupee_cost_worksheet.xlsx","normal",{},[
 ("Rupee cost","B8",1180,"subscription with tax"),
 ("Rupee cost","B7",150,"extra units"),
 ("Rupee cost","B9",265.5,"extra cost with tax = 150 x 1.5 x 1.18"),
 ("Rupee cost","B10",1445.5,"estimated monthly cost")])
case("EB010","EB010_rupee_cost_worksheet.xlsx","plan price missing",{("Rupee cost","B2"):None},[
 ("Rupee cost","B10","INCOMPLETE INPUT","blank input cannot show a cost")])
case("EB010","EB010_rupee_cost_worksheet.xlsx","units within included",{("Rupee cost","B5"):400},[
 ("Rupee cost","B7",0,"no extra units"),
 ("Rupee cost","B10",1180,"cost equals subscription with tax")])
# ---- reviewer follow-up (29 Nov 2026): EB002 rate on plannable hours and floor input
case("EB002","EB002_worksheets.xlsx","reserve not billable",{},[
 ("Capacity","B11",40000/(46*15.4),"rate on plannable hours = 40000 / (46 x 15.4)"),
 ("Capacity","B13","Enter floor rate","no floor entered")])
case("EB002","EB002_worksheets.xlsx","floor 30 entered",{("Capacity","B12"):30},[
 ("Capacity","B13","Meets floor","39.53 at or above floor 30")])
case("EB002","EB002_worksheets.xlsx","zero weeks, plannable rate",{("Capacity","B2"):0},[
 ("Capacity","B11","","plannable-hours rate blank when capacity is 0")])
# ---- EB004: both inputs required; zero valid; negative and blank blocked
case("EB004","EB004_measurement.xlsx","blank enquiries week 2",{("Weekly measures","C3"):None},[
 ("Weekly measures","F3","","blank enquiries do not count as zero"),
 ("Weekly measures","F12","INCOMPLETE","weeks 1-4 incomplete")])
case("EB004","EB004_measurement.xlsx","zero enquiries week 2",{("Weekly measures","C3"):0},[
 ("Weekly measures","F3",0,"zero enquiries is a valid zero rate")])
case("EB004","EB004_measurement.xlsx","negative enquiries week 2",{("Weekly measures","C3"):-1},[
 ("Weekly measures","F3","","negative enquiries blocked")])
# ---- EB005: Priority blanks must not coerce to zero; empty and missing-standard cases
case("EB005","EB005_service_response_tracker.xlsx","Priority hours missing (C04)",{("Response log","D5"):None},[
 ("Response log","D13",22,"Priority median of 6, 22, 30 (blank excluded, not zero)")])
case("EB005","EB005_service_response_tracker.xlsx","no Priority cases",{("Response log",f"B{r}"):"Standard" for r in (3,5,7,9)},[
 ("Response log","D13","","no Priority records gives blank")])
case("EB005","EB005_service_response_tracker.xlsx","all hours blank, medians",{("Response log",f"D{r}"):None for r in range(2,10)},[
 ("Response log","D11","","overall median blank"),
 ("Response log","D13","","Priority median blank")])
case("EB005","EB005_service_response_tracker.xlsx","standard missing (C01)",{("Response log","E2"):None},[
 ("Response log","F2","","missing standard not counted"),
 ("Response log","D12",6/7,"share uses 7 comparable records (6 YES)")])
# ---- EB009: offsetting row errors must not hide behind the aggregate
case("EB009","EB009_cost_and_test_log.xlsx","offsetting row errors",{("Test and run log summary","C2"):167,("Test and run log summary","C3"):100},[
 ("Test and run log summary","I2","NO","row 2 outcomes exceed runs"),
 ("Test and run log summary","I3","NO","row 3 outcomes below runs"),
 ("Test and run log summary","H4","NO","aggregate check refuses offsetting errors")])

# ---- review 2026-11-29 (final-gate follow-up): EB002 floor on B11, EB007 order-up-to, EB009 validity
case("EB002","EB002_worksheets.xlsx","floor 45 (reserve treatment matters)",{("Capacity","B12"):45},[
 ("Capacity","B13","Below floor","sellable-hours rate 39.53 below 45"),
 ("Capacity","B14","Meets floor","plannable-hours rate 56.47 at or above 45")])
case("EB007","EB007_replenishment_worksheet.xlsx","after order received (position at target)",{("Replenishment","O2"):43.5},[
 ("Replenishment","R2","NO","position above reorder point: no re-order"),
 ("Replenishment","S2",0,"no quantity")])
case("EB007","EB007_replenishment_worksheet.xlsx","zero demand at reorder point",{**{("Replenishment",f"{c}2"):0 for c in "BCDEFGHI"},("Replenishment","O2"):6},[
 ("Replenishment","J2",0,"zero average demand"),
 ("Replenishment","R2","NO","target equals position: no order"),
 ("Replenishment","S2",0,"no quantity")])
case("EB007","EB007_replenishment_worksheet.xlsx","HM-310 above reorder point",{},[
 ("Replenishment","T4",52.5,"order-up-to 31.25 + 21.25"),
 ("Replenishment","R4","NO","position 40 above point 31.25"),
 ("Replenishment","S4",0,"no quantity")])
case("EB009","EB009_cost_and_test_log.xlsx","blank row is INCOMPLETE, not YES",{("Test and run log summary",f"{c}2"):None for c in "BCDEF"},[
 ("Test and run log summary","I2","INCOMPLETE","blank row"),
 ("Test and run log summary","H4","NO","aggregate refuses incomplete row")])
case("EB009","EB009_cost_and_test_log.xlsx","genuine zero-run row is YES",{("Test and run log summary",f"{c}2"):0 for c in "BCDEF"},[
 ("Test and run log summary","I2","YES","all counts entered as zero"),
 ("Test and run log summary","I3","YES","other row unchanged")])
case("EB009","EB009_cost_and_test_log.xlsx","negative count",{("Test and run log summary","C2"):-1},[
 ("Test and run log summary","I2","INVALID","negative count refused")])
case("EB009","EB009_cost_and_test_log.xlsx","non-whole count",{("Test and run log summary","D2"):9.5},[
 ("Test and run log summary","I2","INVALID","non-whole count refused")])

# ---- review Q18 (2026-11-29): EB007 input validation
case("EB007","EB007_replenishment_worksheet.xlsx","negative sales",{("Replenishment","C2"):-1},[
 ("Replenishment","V2","INVALID","negative sales refused"),
 ("Replenishment","R2","CHECK INPUTS","no flag on invalid input"),
 ("Replenishment","S2",0,"no quantity on invalid input")])
case("EB007","EB007_replenishment_worksheet.xlsx","order cycle zero",{("Replenishment","U3"):0},[
 ("Replenishment","V3","INVALID","zero order cycle refused")])
case("EB007","EB007_replenishment_worksheet.xlsx","missing lead time",{("Replenishment","K2"):None},[
 ("Replenishment","V2","INCOMPLETE","missing lead time"),
 ("Replenishment","R2","CHECK INPUTS","no flag on incomplete input")])
case("EB007","EB007_replenishment_worksheet.xlsx","valid rows show OK",{},[
 ("Replenishment","V2","OK","complete valid row"),
 ("Replenishment","V4","OK","HM-310 complete")])

# ---- review 2026-12-02 (4f96c936): EB007 count variance uses absolute value; boundary is strict
case("EB007","EB007_replenishment_worksheet.xlsx","shortage above threshold",{("Count variance","C3"):15},[
 ("Count variance","F3",-62.5,"value of variance = -5 x 12.50"),
 ("Count variance","G3","YES","shortage of 62.50 flagged at threshold 50")])
case("EB007","EB007_replenishment_worksheet.xlsx","gain above threshold",{("Count variance","C3"):25},[
 ("Count variance","F3",62.5,"value of variance = +5 x 12.50"),
 ("Count variance","G3","YES","gain of 62.50 flagged at threshold 50")])
case("EB007","EB007_replenishment_worksheet.xlsx","shortage exactly at threshold",{("Count variance","C3"):15,("Count variance","F2"):62.5},[
 ("Count variance","G3","NO","62.50 is not above a threshold of 62.50")])

def main(out):
    tmp = tempfile.mkdtemp(prefix="wbtest_")
    rows = []; n = 0; passed = 0
    for i, (book, tpl, name, inputs, checks) in enumerate(CASES):
        wb = openpyxl.load_workbook(f"{BASE}/{book}/templates/{tpl}")
        for (sh, cell), val in inputs.items():
            wb[sh][cell].value = val
        src = os.path.join(tmp, f"case{i:02d}_{tpl}")
        wb.save(src)
        res = openpyxl.load_workbook(recalc(src, os.path.join(tmp, f"out{i:02d}")), data_only=True)
        for sh, cell, exp, label in checks:
            got = res[sh][cell].value
            ok = same(got, exp); n += 1; passed += ok
            rows.append(f"| {book} | {name} | {label} | {sh}!{cell} | {exp!r} | {got!r} | {'PASS' if ok else 'FAIL'} |")
    hdr = ("# Business workbook fixture tests (LibreOffice recalculation)\n\n"
           f"Run: {datetime.now():%d %b %Y}. Actual local recalculation of copies of the packaged templates with synthetic inputs. "
           "Expected values are computed independently in Python. Not a test of any live service.\n\n"
           f"Result: {passed}/{n} checks passed.\n\n"
           "| Book | Case | Check | Cell | Expected | Recalculated | Result |\n|---|---|---|---|---|---|---|\n")
    open(out, "w").write(hdr + "\n".join(rows) + "\n")
    print(f"{passed}/{n} passed -> {out}")
    return 0 if passed == n else 1
if __name__ == "__main__":
    sys.exit(main(sys.argv[1]))
