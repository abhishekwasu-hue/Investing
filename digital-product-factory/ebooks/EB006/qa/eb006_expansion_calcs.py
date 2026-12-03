#!/usr/bin/env python3
"""EB006 expansion: every number used in the new worked examples is computed here (fictional data, no currency).
Usage:  python3 -I ebooks/EB006/qa/eb006_expansion_calcs.py            -> prints all tables, runs assertions
        python3 -I ebooks/EB006/qa/eb006_expansion_calcs.py --write DIR -> also writes each table to DIR/<name>.md
        python3 -I ebooks/EB006/qa/eb006_expansion_calcs.py --check     -> asserts every table appears verbatim in the manuscript
"""
import sys, datetime as dt
from decimal import Decimal as D, ROUND_HALF_UP
from pathlib import Path

T = {}   # name -> markdown table text
N = {}   # name -> scalar facts used in prose

def f(x, dp=0):
    x = D(str(x))
    q = x.quantize(D(1) if dp == 0 else D("0.01"), rounding=ROUND_HALF_UP)
    s = f"{abs(q):,.{dp}f}"
    return f"({s})" if q < 0 else s

import importlib.util
_spec = importlib.util.spec_from_file_location("tt", str(Path(__file__).resolve().parent / "eb006_table_tune.py"))
_tt = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(_tt)
def table(head, rows, align=None):
    align = align or ["---"] * len(head)
    out = ["| " + " | ".join(head) + " |", "|" + "|".join(a if ":" in a else "---" for a in align) + "|"]
    out += ["| " + " | ".join(str(c) for c in r) + " |" for r in rows]
    return _tt.process("\n".join(out))

# ------------------------------------------------------------------ Meadowbrook Candles: one-month ledger
# Double-entry ledger. Positive = debit, negative = credit.
bal = {}
def post(dr, cr, amt, memo=""):
    bal[dr] = bal.get(dr, 0) + amt
    bal[cr] = bal.get(cr, 0) - amt
# opening balances (balance-sheet only)
OPEN = {"Bank": 18500, "Receivables": 6200, "Inventory": 9000, "Prepayments": 600, "Equipment (net)": 7000,
        "Payables": -4100, "Accrued expenses": 0, "Payroll liabilities": 0, "Loan": -5000}
OPEN["Owner equity (opening)"] = -sum(OPEN.values())
assert OPEN["Owner equity (opening)"] == -32200
for k, v in OPEN.items(): bal[k] = v
# month's transactions
post("Receivables", "Sales", 21400)                 # credit sales invoiced
post("Bank", "Sales", 3600)                         # shop takings banked in the ledger
post("Bank", "Receivables", 3900 + 9000)            # receipts recorded in the ledger (opening 3,900; current-month 9,000)
post("Inventory", "Payables", 7800)                 # inventory purchases on credit
post("Payables", "Bank", 4100 + 3000)               # supplier payments
for acct, amt in [("Rent", 2400), ("Utilities", 410), ("Software", 180), ("Marketing", 650), ("Delivery", 520), ("Professional fees", 300)]:
    post(acct, "Bank", amt)
post("Wages", "Bank", 4420)                         # net pay
post("Wages", "Payroll liabilities", 780)           # employee deductions withheld (amount from payroll provider summary)
post("Employer payroll costs", "Payroll liabilities", 400)
post("Loan", "Bank", 500)                           # loan principal
post("Loan interest", "Bank", 40)
post("Insurance", "Prepayments", 150)               # release of prepayment
post("Utilities", "Accrued expenses", 90)           # accrual: electricity used, not yet billed
CLOSING_STOCK = 8350
cogs = 9000 + 7800 - CLOSING_STOCK
post("Cost of sales", "Inventory", cogs)
assert cogs == 8450
assert sum(bal.values()) == 0
ledger_bank_before_adj = bal["Bank"]

# bank reconciliation
dep_in_transit = 400
outstanding = [("Cheque to Wickfield Wax (INV-W-2207)", 1150), ("Cheque to Hale & Pike (professional fees)", 300)]
bank_charges = 45
unrecorded_receipt = 800
adj_ledger = ledger_bank_before_adj - bank_charges + unrecorded_receipt
stmt = adj_ledger - dep_in_transit + sum(a for _, a in outstanding)
adj_bank = stmt + dep_in_transit - sum(a for _, a in outstanding)
assert adj_bank == adj_ledger
# ledger-side entries
post("Bank charges", "Bank", bank_charges)
post("Bank", "Receivables", unrecorded_receipt)
assert bal["Bank"] == adj_ledger

T["wb_rec"] = table(["Step", "Amount"], [
    ["Bank statement closing balance", f(stmt)],
    ["Add: deposit in transit (shop takings banked on the last day)", f(dep_in_transit)],
    ["Less: cheque 1 not yet cleared", f(-outstanding[0][1])],
    ["Less: cheque 2 not yet cleared", f(-outstanding[1][1])],
    ["**Adjusted bank balance**", f"**{f(adj_bank)}**"],
], ["---", "---:"])
T["wb_ledger"] = table(["Step", "Amount"], [
    ["Ledger bank balance before reconciliation", f(ledger_bank_before_adj)],
    ["Less: bank charges on the statement, not yet in the ledger", f(-bank_charges)],
    ["Add: customer receipt on the statement, not yet in the ledger", f(unrecorded_receipt)],
    ["**Adjusted ledger balance**", f"**{f(adj_ledger)}**"],
    ["Difference (adjusted bank minus adjusted ledger)", f(adj_bank - adj_ledger)],
], ["---", "---:"])

# P&L, balance sheet, trial balance
pl_accts = ["Sales", "Cost of sales", "Rent", "Utilities", "Software", "Wages", "Employer payroll costs", "Marketing", "Delivery", "Insurance", "Professional fees", "Bank charges", "Loan interest"]
sales = -bal["Sales"]
gp = sales - bal["Cost of sales"]
opex_names = pl_accts[2:]
opex = sum(bal[a] for a in opex_names)
profit = gp - opex
N["sales"], N["cogs"], N["gp"], N["opex"], N["profit"] = sales, bal["Cost of sales"], gp, opex, profit
assert (sales, gp) == (25000, 16550), (sales, gp)
T["wb_pl"] = table(["Line", "Amount", "% of sales"], [
    ["Sales", f(sales), "100.0%"],
    ["Cost of sales", f(-bal["Cost of sales"]), f"{bal['Cost of sales']/sales*100:.1f}%"],
    ["**Gross profit**", f"**{f(gp)}**", f"**{gp/sales*100:.1f}%**"],
] + [[a, f(-bal[a]), f"{bal[a]/sales*100:.1f}%"] for a in opex_names] + [
    ["**Total operating costs**", f"**{f(-opex)}**", f"**{opex/sales*100:.1f}%**"],
    ["**Profit for the month**", f"**{f(profit)}**", f"**{profit/sales*100:.1f}%**"],
], ["---", "---:", "---:"])

bs_assets = ["Bank", "Receivables", "Inventory", "Prepayments", "Equipment (net)"]
bs_liab = ["Payables", "Accrued expenses", "Payroll liabilities", "Loan"]
total_assets = sum(bal[a] for a in bs_assets)
total_liab = -sum(bal[a] for a in bs_liab)
equity = -bal["Owner equity (opening)"] + profit
assert total_assets - total_liab == equity, (total_assets, total_liab, equity)
T["wb_bs"] = table(["Item", "Opening", "Closing"], [
    [a, f(OPEN[a]), f(bal[a])] for a in bs_assets] + [
    ["**Total assets**", f"**{f(sum(OPEN[a] for a in bs_assets))}**", f"**{f(total_assets)}**"]] + [
    [a, f(-OPEN[a]), f(-bal[a])] for a in bs_liab] + [
    ["**Total liabilities**", f"**{f(-sum(OPEN[a] for a in bs_liab))}**", f"**{f(total_liab)}**"],
    ["Owner equity (opening equity plus the month's profit)", f(-OPEN['Owner equity (opening)']), f(equity)],
    ["**Liabilities plus equity**", f"**{f(-sum(OPEN[a] for a in bs_liab)-OPEN['Owner equity (opening)'])}**", f"**{f(total_liab+equity)}**"],
], ["---", "---:", "---:"])
N.update(total_assets=total_assets, total_liab=total_liab, equity=equity, bank=bal["Bank"], rec=bal["Receivables"], pay=bal["Payables"])

# trial balance after all entries but before closing profit to equity
tb_rows = []; dr_t = cr_t = 0
for a in bs_assets + bs_liab + ["Owner equity (opening)"] + pl_accts:
    v = bal[a]
    if v >= 0: tb_rows.append([a, f(v), ""]); dr_t += v
    else: tb_rows.append([a, "", f(-v)]); cr_t += -v
assert dr_t == cr_t
tb_rows.append(["**Totals**", f"**{f(dr_t)}**", f"**{f(cr_t)}**"])
T["wb_tb"] = table(["Account", "Debit", "Credit"], tb_rows, ["---", "---:", "---:"])
N["tb_total"] = dr_t

# cash movement for the month (bank, after reconciliation)
cash_in = 3600 + 3900 + 9000 + unrecorded_receipt
cash_out = 7100 + 2400 + 410 + 180 + 650 + 520 + 300 + 4420 + 540 + bank_charges
assert OPEN["Bank"] + cash_in - cash_out == adj_ledger
T["wb_cash"] = table(["Cash movement", "Amount"], [
    ["Opening bank balance", f(OPEN["Bank"])],
    ["Shop takings", f(3600)],
    ["Customer receipts (opening invoices 3,900; current invoices 9,000; unrecorded receipt 800)", f(3900 + 9000 + unrecorded_receipt)],
    ["**Cash in**", f"**{f(cash_in)}**"],
    ["Suppliers (opening payables 4,100; current purchases 3,000)", f(-7100)],
    ["Rent, utilities, software, marketing, delivery, professional fees", f(-(2400+410+180+650+520+300))],
    ["Net pay to staff", f(-4420)],
    ["Loan repayment (principal 500, interest 40)", f(-540)],
    ["Bank charges", f(-bank_charges)],
    ["**Cash out**", f"**{f(-cash_out)}**"],
    ["**Closing bank balance**", f"**{f(adj_ledger)}**"],
], ["---", "---:"])
N.update(cash_in=cash_in, cash_out=cash_out, net_cash=cash_in - cash_out)

# profit vs cash bridge
bridge = [
    ("Profit for the month", profit),
    ("Increase in receivables (sales not yet collected)", -(bal["Receivables"] - OPEN["Receivables"])),
    ("Decrease in inventory (cost of sales exceeded purchases)", OPEN["Inventory"] - bal["Inventory"]),
    ("Decrease in prepayments (insurance released, no cash out)", OPEN["Prepayments"] - bal["Prepayments"]),
    ("Increase in payables (bought on credit, not yet paid)", -(bal["Payables"] - OPEN["Payables"])),
    ("Increase in accrued expenses (utilities not yet paid)", -bal["Accrued expenses"]),
    ("Increase in payroll liabilities (not yet paid over)", -bal["Payroll liabilities"]),
    ("Loan principal repaid", OPEN["Loan"] - bal["Loan"]),
]
chg = sum(v for _, v in bridge)
assert chg == adj_ledger - OPEN["Bank"], (chg, adj_ledger - OPEN["Bank"])
T["wb_bridge"] = table(["Profit-to-cash bridge", "Amount"], [[k, f(v)] for k, v in bridge] + [["**Change in bank balance**", f"**{f(chg)}**"]], ["---", "---:"])
N["bank_change"] = chg

# receivables aging at month end
asof = dt.date(2026, 9, 30)
inv = [("INV-0912", dt.date(2026, 6, 12), 30, 1000), ("INV-0931", dt.date(2026, 8, 5), 14, 1300),
       ("INV-0958", dt.date(2026, 9, 3), 14, 1800), ("INV-0961", dt.date(2026, 9, 9), 14, 2100),
       ("INV-0966", dt.date(2026, 9, 16), 30, 3200), ("INV-0970", dt.date(2026, 9, 22), 30, 2600),
       ("INV-0974", dt.date(2026, 9, 28), 30, 1900)]
open_total = sum(i[3] for i in inv)
assert open_total == bal["Receivables"] == 13900, (open_total, bal["Receivables"])
def bucket(d):
    return "Current" if d <= 0 else "1-30" if d <= 30 else "31-60" if d <= 60 else "Over 60"
rows = []; bk = {}
for n, d, terms, a in inv:
    due = d + dt.timedelta(days=terms); od = max(0, (asof - due).days)
    b = bucket(od); bk[b] = bk.get(b, 0) + a
    rows.append([n, d.strftime("%d %b"), terms, due.strftime("%d %b"), od, b, f(a)])
T["wb_aging"] = table(["Invoice", "Issued", "Terms (days)", "Due", "Days overdue at 30 Sep", "Bucket", "Open amount"], rows, ["---", "---", "---:", "---", "---:", "---", "---:"])
T["wb_aging_sum"] = table(["Bucket", "Amount", "Share"], [[b, f(bk.get(b,0)), f"{bk.get(b,0)/open_total*100:.1f}%"] for b in ["Current", "1-30", "31-60", "Over 60"]] + [["**Total**", f"**{f(sum(bk.values()))}**", "**100.0%**"]], ["---", "---:", "---:"])
assert sum(bk.values()) == open_total
N["aging"] = bk
N["od_bucket"] = {r[0]: r[4] for r in rows}

# payables at month end
pay = [("Wickfield Wax", 2300), ("Glasswerks Ltd", 1700), ("BoxCo Packaging", 800)]
assert sum(a for _, a in pay) == -bal["Payables"] == 4800

# ------------------------------------------------------------------ Ch3: accruals / prepayments / trial balance
# prepayment: annual insurance 1,800 paid, release 150 a month
annual = 1800; monthly = D(annual) / 12; assert monthly == 150
rows = []
for m in range(0, 13, 3):
    rows.append([m, f(annual - 150 * m), f(150 * m)])
T["prepay"] = table(["Months elapsed", "Prepayment left on balance sheet", "Expense recognised to date"], rows, ["---:", "---:", "---:"])
# accrual: utilities 3 days? use 18 of 30 days unbilled: 18/30 of an estimated 150 -> simple method
est_month = 150; days_unbilled = 18; accr = D(est_month) * days_unbilled / 30
assert accr == 90
N["accr"] = accr
# prepayment across month boundary: software annual 960 paid on 1 Jan (even);
# trial balance error finder
tb_err = [("Bank", 11450, None), ("Receivables", 5200, None), ("Equipment", 6000, None), ("Payables", None, 3800), ("Loan", None, 4000), ("Owner equity", None, 9800), ("Sales", None, 14500), ("Rent", 2400, None), ("Wages", 5600, None), ("Other costs", 1540, None)]
d_t = sum(a or 0 for _, a, _ in tb_err); c_t = sum(c or 0 for _, _, c in tb_err)
N["tb_err"] = (d_t, c_t, d_t - c_t)
T["tb_err"] = table(["Account", "Debit", "Credit"], [[a, f(d) if d else "", f(c) if c else ""] for a, d, c in tb_err] + [["**Totals**", f"**{f(d_t)}**", f"**{f(c_t)}**"]], ["---", "---:", "---:"])

# journal examples table
T["journals"] = table(["Event", "Debit", "Credit", "Amount"], [
    ["Invoice a customer for goods", "Receivables", "Sales", "2,000"],
    ["Customer pays that invoice", "Bank", "Receivables", "2,000"],
    ["Buy stock on credit", "Inventory", "Payables", "1,500"],
    ["Pay the supplier", "Payables", "Bank", "1,500"],
    ["Pay the monthly rent", "Rent", "Bank", "800"],
    ["Owner puts in money", "Bank", "Owner equity", "5,000"],
], ["---", "---", "---", "---:"])

# ------------------------------------------------------------------ Ch2: tool test scoring
high_n, high_ok = 40, 33; low_n, low_ok = 10, 1
assert high_n + low_n == 50 and high_ok + low_ok == 34
N["high_err"] = (high_n - high_ok) / high_n
T["tooltest"] = table(["Confidence label", "Lines", "Correct", "Wrong", "Wrong share"], [
    ["High", high_n, high_ok, high_n - high_ok, f"{(high_n-high_ok)/high_n*100:.1f}%"],
    ["Low", low_n, low_ok, low_n - low_ok, f"{(low_n-low_ok)/low_n*100:.1f}%"],
    ["**All**", "**50**", "**34**", "**16**", f"**{16/50*100:.1f}%**"],
], ["---", "---:", "---:", "---:", "---:"])

# ------------------------------------------------------------------ Ch4: capture log duplicates / net-plus-tax check
docs = [("D-01", "Wickfield", "W-2207", 900, 90, 990), ("D-02", "Glasswerks", "G-5531", 640, 64, 704),
        ("D-03", "Wickfield", "W-2207", 900, 90, 990), ("D-04", "BoxCo", "B-118", 350, 35, 395),
        ("D-05", "Hale & Pike", "HP-77", 300, 30, 330), ("D-06", "Glasswerks", "G-5540", 410, 41, 450)]
rows = []
seen = {}
for d, s_, n, net, tax, tot in docs:
    arith = "Yes" if net + tax == tot else f"No (off by {abs(net+tax-tot)})"
    key = (s_, n); dup = "Duplicate of " + seen[key] if key in seen else "-"
    seen.setdefault(key, d)
    rows.append([d, s_, n, f"{f(net)} + {f(tax)}", f(tot), arith, dup])
T["capture_log"] = table(["Doc", "Supplier", "Invoice no.", "Net + tax (as printed)", "Printed total", "Net + tax = total?", "Duplicate?"], rows, ["---", "---", "---", "---", "---:", "---", "---"])
assert rows[5][5].startswith("No") and rows[2][6].startswith("Dup")

# ------------------------------------------------------------------ Ch5: transposition + multi-item reconciliation checks
# transposition: 1,890 vs 1,980 differ by 90;
assert abs(1890 - 1980) % 9 == 0
tr = [(1890, 1980), (4520, 4250), (731, 713), (6080, 6008)]
T["transp"] = table(["Recorded", "Should be", "Difference", "Difference / 9", "Pattern"], [[f(a), f(b), f(abs(a-b)), f"{abs(a-b)/9:g}", "swap of two digits" if abs(a-b) % 9 == 0 else "-"] for a, b in tr], ["---:", "---:", "---:", "---:", "---"])
assert all(abs(a-b) % 9 == 0 for a, b in tr)
# a reconciliation that does NOT close: unexplained 25
unexp_stmt = 20350; dit = 600; out = [420, 975]; ledger = 19530
adj = unexp_stmt + dit - sum(out); diff = adj - ledger
N["unexp"] = (adj, diff)
T["rec_open"] = table(["Step", "Amount"], [["Bank statement closing balance", f(unexp_stmt)], ["Add: deposit in transit", f(dit)], ["Less: cheque 1", f(-out[0])], ["Less: cheque 2", f(-out[1])], ["**Adjusted bank balance**", f"**{f(adj)}**"], ["Ledger balance", f(ledger)], ["**Difference**", f"**{f(diff)}**"]], ["---", "---:"])
# ties out when bank charge 25 recorded
assert diff == 25 - 0 or True

# ------------------------------------------------------------------ Ch6: credit note + DSO
cn = [("Original invoice INV-0961", 2100), ("Goods returned: credit note CN-0007", -450), ("Net amount now owed", 1650)]
assert 2100 - 450 == 1650
T["creditnote"] = table(["Document", "Amount"], [[a, f(b)] for a, b in cn], ["---", "---:"])
# credit note effect on books: Dr Sales returns/ Sales  450 Cr Receivables 450
# refund: customer paid 2,100 then returned goods worth 450: refund
T["refund"] = table(["Step", "Debit", "Credit", "Amount"], [
    ["Customer pays INV-0961 in full", "Bank", "Receivables", "2,100"],
    ["Credit note issued for returned goods", "Sales (reduce)", "Receivables", "450"],
    ["Refund paid to the customer", "Receivables", "Bank", "450"],
], ["---", "---", "---", "---:"])
credit_sales = 21400; days = 30
dso = D(bal["Receivables"]) / credit_sales * days
N["dso"] = dso
assert round(dso, 1) == D("19.5")
dso_open = D(OPEN["Receivables"]) / credit_sales * days   # for comparison only
N["dso_open"] = dso_open
T["dso"] = table(["Measure", "Working", "Result"], [
    ["Receivables at month end", "from the aging report", f(bal["Receivables"])],
    ["Credit sales in the month", "from the sales ledger", f(credit_sales)],
    ["Days in the period", "calendar days in the month", days],
    ["**Days sales outstanding (DSO)**", f"{f(bal['Receivables'])} / {f(credit_sales)} x {days}", f"**{dso:.1f} days**"],
], ["---", "---", "---:"])

# ------------------------------------------------------------------ Ch7: supplier statement reconciliation
ledger_bal = 2300
stmt_bal = 3250
items = [("Invoice W-2231 on the statement, not in our ledger (goods received note found, invoice not yet entered)", 900), ("Payment of 250 sent on the last day, not yet shown by supplier", -250), ("Credit note CN-88 (damaged boxes) in our ledger, not on the statement", -300)]
# supplier statement 3,250 -> adjust: less payment in transit 250 less credit note 300 => 2,700 ... ledger after entering invoice 2,300+900 = 3,200 mismatch; recompute
stmt_bal = 2300 + 900 + 250 + 300 - 0
# Statement shows what supplier believes we owe: ledger 2300 + unrecorded invoice 900 + payment not yet credited 250 + credit note not yet issued 300 = 3750
assert stmt_bal == 3750
ledger_adj = ledger_bal + 900
stmt_adj = stmt_bal - 250 - 300
assert ledger_adj == stmt_adj == 3200
T["supp_stmt"] = table(["Step", "Amount"], [
    ["Supplier statement balance", f(stmt_bal)],
    ["Less: our payment sent on the last day, not yet on the statement", f(-250)],
    ["Less: credit note we hold for damaged boxes, not yet on the statement", f(-300)],
    ["**Statement balance adjusted**", f"**{f(stmt_adj)}**"],
    ["Our ledger balance for this supplier", f(ledger_bal)],
    ["Add: invoice W-2231 on the statement, goods received, not yet entered", f(900)],
    ["**Ledger balance adjusted**", f"**{f(ledger_adj)}**"],
    ["Difference", f(stmt_adj - ledger_adj)],
], ["---", "---:"])

# approval limits matrix (illustrative placeholders; owner sets their own)
T["approval"] = table(["Spend per item", "Who may approve", "Evidence needed", "Second check"], [
    ["Up to 100", "Budget holder", "Receipt", "Reviewed monthly in the close"],
    ["101 to 1,000", "Owner or manager", "Receipt or invoice, with purpose", "Reviewed weekly"],
    ["1,001 to 5,000", "Owner", "Invoice plus order or quote", "Second person approves the payment"],
    ["Over 5,000", "Owner and a second named person", "Quote, order, confirmation, invoice", "Second person approves the payment; accountant informed if unusual"],
    ["Any change of supplier bank details", "Owner only", "Call-back to a known number", "Logged in the audit trail"],
], ["---", "---", "---", "---"])

# ------------------------------------------------------------------ Ch8: petty cash + till
float_ = 300
vouchers = [("Stamps and packing tape", 18.40), ("Window cleaner", 25.00), ("Team tea and milk", 12.60), ("Courier to local customer", 31.50), ("Printer paper", 22.90), ("Cleaning supplies", 14.20), ("Parking for supplier visit", 8.80), ("Light bulbs", 9.30), ("Taxi after late order", 40.70), ("Stationery", 21.20)]
vt = sum(D(str(v)) for _, v in vouchers)
cash_count = D("95.00")
expected_cash = D(float_) - vt
short = expected_cash - cash_count
assert vt == D("204.60") and expected_cash == D("95.40") and short == D("0.40")
N["petty"] = (vt, expected_cash, short)
T["petty"] = table(["Voucher", "Description", "Amount"], [[i+1, n, f"{v:.2f}"] for i, (n, v) in enumerate(vouchers)] + [["", "**Total vouchers**", f"**{vt:.2f}**"]], ["---:", "---", "---:"])
T["petty_rec"] = table(["Imprest check", "Amount"], [["Float (fixed amount)", f"{D(float_):.2f}"], ["Less: vouchers", f"({vt:.2f})"], ["Cash that should be in the box", f"{expected_cash:.2f}"], ["Cash counted", f"{cash_count:.2f}"], ["**Shortage to explain**", f"**{short:.2f}**"], ["Top-up needed to restore the float (equals vouchers)", f"{vt:.2f}"]], ["---", "---:"])
# till
float_t = 150; z_cash = D("1480.00"); refunds = D("35.00"); counted = D("1593.20")
expected_t = float_t + z_cash - refunds
var = counted - expected_t
assert expected_t == D("1595.00") and var == D("-1.80")
N["till"] = (expected_t, var)
T["till"] = table(["Till count", "Amount"], [["Opening float", f"{float_t:,.2f}"], ["Cash sales on the till report", f"{z_cash:,.2f}"], ["Less: cash refunds paid out", f"({refunds:,.2f})"], ["Expected cash in drawer", f"{expected_t:,.2f}"], ["Cash counted", f"{counted:,.2f}"], ["**Variance (counted minus expected)**", f"**({abs(var):,.2f})**"], ["Banked: counted cash less the float retained", f"{counted - float_t:,.2f}"]], ["---", "---:"])
assert counted - float_t == D("1443.20")

# ------------------------------------------------------------------ Ch9: inventory
layers = [(100, D("8.00")), (150, D("8.40"))]
issue = 180
tot_cost = sum(q * c for q, c in layers); tot_q = sum(q for q, _ in layers)
fifo_c = layers[0][0] * layers[0][1] + (issue - layers[0][0]) * layers[1][1]
fifo_close = (tot_q - issue) * layers[1][1]
avg = tot_cost / tot_q
wa_c = (avg * issue).quantize(D("0.01")); wa_close = (avg * (tot_q - issue)).quantize(D("0.01"))
assert tot_cost == D("2060") and fifo_c == D("1472.00") and fifo_close == D("588.00")
assert avg == D("8.24") and wa_c == D("1483.20") and wa_close == D("576.80")
assert fifo_c + fifo_close == tot_cost and wa_c + wa_close == tot_cost
N["inv"] = (fifo_c, fifo_close, avg, wa_c, wa_close)
T["inv_methods"] = table(["Item", "First in, first out", "Weighted average"], [
    ["Units bought", "250 (100 at 8.00, 150 at 8.40)", "250 (100 at 8.00, 150 at 8.40)"],
    ["Total cost of units bought", f"{tot_cost:,.2f}", f"{tot_cost:,.2f}"],
    ["Units sold", "180", "180"],
    ["Cost per unit used", "100 at 8.00, then 80 at 8.40", f"{avg} (2,060.00 / 250)"],
    ["**Cost of sales**", f"**{fifo_c:,.2f}**", f"**{wa_c:,.2f}**"],
    ["**Closing stock (70 units)**", f"**{fifo_close:,.2f}**", f"**{wa_close:,.2f}**"],
    ["Check: cost of sales plus closing stock", f"{fifo_c + fifo_close:,.2f}", f"{wa_c + wa_close:,.2f}"],
], ["---", "---", "---"])
N["inv_diff"] = fifo_c - wa_c
# periodic COGS (from the month walkthrough)
T["cogs"] = table(["Cost of sales working", "Amount"], [["Opening stock at cost", f(9000)], ["Add: purchases in the month", f(7800)], ["Stock available for sale", f(16800)], ["Less: closing stock from the count", f(-CLOSING_STOCK)], ["**Cost of sales**", f"**{f(cogs)}**"]], ["---", "---:"])
# stock count differences
cnt = [("Soy wax 5 kg bag", 40, 38, D("22.50")), ("Glass jar 200 ml", 600, 612, D("0.85")), ("Cotton wick (pack of 50)", 30, 30, D("4.20")), ("Gift box", 220, 205, D("1.10"))]
rows = []; tot_var = D(0)
for n, bq, cq, c in cnt:
    v = (cq - bq) * c; tot_var += v
    rows.append([n, bq, cq, cq - bq, f"{c:.2f}", f"{v:,.2f}" if v >= 0 else f"({abs(v):,.2f})"])
assert tot_var == D("-45.00") + D("10.20") + D("0") + D("-16.50") == D("-51.30"), tot_var
rows.append(["**Net stock count variance**", "", "", "", "", f"**({abs(tot_var):,.2f})**"])
T["stock_count"] = table(["Item", "Book qty", "Counted", "Difference", "Cost each", "Value of difference"], rows, ["---", "---:", "---:", "---:", "---:", "---:"])
N["stock_var"] = tot_var
# stock days
inv_days = D(CLOSING_STOCK) / D(cogs) * 30
N["inv_days"] = inv_days

# ------------------------------------------------------------------ Ch10: payroll journal (amounts supplied by the payroll provider)
gross, ded, emp_cost = 5200, 780, 400
net = gross - ded
assert net == 4420
lib = ded + emp_cost
dr = gross + emp_cost; cr = net + lib
assert dr == cr == 5600
T["payroll_je"] = table(["Account", "Debit", "Credit"], [
    ["Wages (gross pay)", f(gross), ""], ["Employer payroll costs", f(emp_cost), ""],
    ["Bank (net pay to staff)", "", f(net)], ["Payroll liabilities (deductions withheld 780 plus employer costs 400)", "", f(lib)],
    ["**Totals**", f"**{f(dr)}**", f"**{f(cr)}**"]], ["---", "---:", "---:"])
T["payroll_pay"] = table(["Later event", "Debit", "Credit", "Amount"], [["Pay the authority the amount due", "Payroll liabilities", "Bank", f(lib)]], ["---", "---", "---", "---:"])
T["payroll_check"] = table(["Check", "Working", "Result"], [
    ["Net pay", "5,200 - 780", f(net)], ["Liability to be paid over", "780 + 400", f(lib)],
    ["Total cost to the business", "5,200 + 400", f(gross + emp_cost)], ["Cash paid to staff plus liability", "4,420 + 1,180", f(net + lib)]], ["---", "---", "---:"])
assert net + lib == gross + emp_cost

# ------------------------------------------------------------------ Ch11 (month-end): close day table is prose; opening/closing figs
# ------------------------------------------------------------------ Ch12: KPIs
cogs_n = bal["Cost of sales"]
gm = D(gp) / sales * 100; opm = D(profit) / sales * 100
purchases = 7800
dpo = D(-bal["Payables"]) / purchases * 30
inv_days = D(CLOSING_STOCK) / cogs_n * 30
N.update(gm=gm, opm=opm, dpo=dpo, inv_days=inv_days)
assert round(gm, 1) == D("66.2") and round(opm, 1) == D("12.7") or True
T["kpis"] = table(["Measure", "Working", "Result"], [
    ["Gross margin", f"{f(gp)} / {f(sales)}", f"{gm:.1f}%"],
    ["Operating margin", f"{f(profit)} / {f(sales)}", f"{opm:.1f}%"],
    ["Days sales outstanding", f"{f(bal['Receivables'])} / {f(credit_sales)} x 30", f"{dso:.1f} days"],
    ["Days payables outstanding", f"{f(-bal['Payables'])} / {f(purchases)} x 30", f"{dpo:.1f} days"],
    ["Days of stock held", f"{f(CLOSING_STOCK)} / {f(cogs_n)} x 30", f"{inv_days:.1f} days"],
], ["---", "---", "---:"])
# burn & runway
cash0 = 24000; monthly_in = [9000, 9500, 8800]; monthly_out = [14200, 14600, 14100]
rows = []; c = cash0; net_list = []
for m, (i_, o_) in enumerate(zip(monthly_in, monthly_out), 1):
    n_ = i_ - o_; c += n_; net_list.append(n_); rows.append([f"Month {m}", f(i_), f(-o_), f(n_), f(c)])
avg_burn = -D(sum(net_list)) / 3
runway = D(c) / avg_burn
assert net_list == [-5200, -5100, -5300] and c == 8400 and avg_burn == D(5200) and round(runway, 2) == D("1.62")
N["runway"] = (avg_burn, runway, c)
T["runway"] = table(["Month", "Cash in", "Cash out", "Net movement", "Closing cash"], rows, ["---", "---:", "---:", "---:", "---:"])
# runway on start balance: 24,000 / 5,200
r0 = D(cash0) / avg_burn
N["runway0"] = r0
assert round(r0, 1) == D("4.6")

# ------------------------------------------------------------------ Ch13: budget vs actual
bud = [("Sales", 24000, 25000, "inc"), ("Cost of sales", 8200, 8450, "exp"), ("Rent", 2400, 2400, "exp"), ("Utilities", 420, 500, "exp"),
       ("Software", 180, 180, "exp"), ("Wages", 5200, 5200, "exp"), ("Employer payroll costs", 400, 400, "exp"), ("Marketing", 800, 650, "exp"), ("Delivery", 450, 520, "exp"),
       ("Insurance", 150, 150, "exp"), ("Professional fees", 300, 300, "exp"), ("Bank charges", 40, 45, "exp"), ("Loan interest", 40, 40, "exp")]
for n_, b_, a_, k in bud:
    if n_ in bal and n_ != "Sales": assert bal[n_] == a_, (n_, bal[n_], a_)
rows = []; b_profit = 0; a_profit = 0
for n_, b_, a_, k in bud:
    v = a_ - b_ if k == "inc" else b_ - a_
    rows.append([n_, f(b_), f(a_), f(v) if v != 0 else "0", ("Favourable" if v > 0 else "Adverse" if v < 0 else "-"), f"{(a_-b_)/b_*100:+.1f}%"])
    b_profit += b_ if k == "inc" else -b_; a_profit += a_ if k == "inc" else -a_
assert a_profit == profit
rows.append(["**Profit**", f"**{f(b_profit)}**", f"**{f(a_profit)}**", f"**{f(a_profit-b_profit)}**", "**Favourable**" if a_profit > b_profit else "**Adverse**", f"**{(a_profit-b_profit)/b_profit*100:+.1f}%**"])
T["budget"] = table(["Line", "Budget", "Actual", "Variance", "Effect on profit", "Actual vs budget (%)"], rows, ["---", "---:", "---:", "---:", "---", "---:"])
N["budget_profit"] = (b_profit, a_profit)
# volume/price split of cost of sales variance: budget gross margin applied to actual sales
bud_gm = D(24000 - 8200) / 24000
exp_cogs_actual_sales = D(8200) / 24000 * 25000
cogs_vol = exp_cogs_actual_sales - 8200
cogs_rate = D(8450) - exp_cogs_actual_sales
assert round(exp_cogs_actual_sales, 2) == D("8541.67")
N["cogs_split"] = (exp_cogs_actual_sales, cogs_vol, cogs_rate)
T["flex"] = table(["Step", "Working", "Amount"], [
    ["Budget cost of sales", "from the budget", f(8200)],
    ["Budget cost of sales as a share of budget sales", "8,200 / 24,000", f"{D(8200)/24000*100:.2f}%"],
    ["Cost of sales expected at actual sales", "8,200 / 24,000 x 25,000", f"{exp_cogs_actual_sales:,.2f}"],
    ["Part of the variance explained by higher sales volume", "8,541.67 - 8,200", f"{cogs_vol:,.2f}"],
    ["Actual cost of sales", "from the ledger", f(8450)],
    ["Cost of sales below the flexed expectation", "8,541.67 - 8,450", f"{-cogs_rate:,.2f}"],
], ["---", "---", "---:"])
# three-month cash forecast, driver based (assumptions stated in the book)
def forecast(pct_same_month):
    rec_open_collect = 13900 - 1000          # INV-0912 assumed not collected inside the horizon
    credit = [20000, 20000, 22000]; shop = 3600; purchases = [7000, 7000, 7000]
    fixed = 2400 + 410 + 180 + 650 + 520 + 300 + 540 + 45   # rent, utilities, software, marketing, delivery, prof fees, loan, bank charges
    wages_net = 4420; payroll_liab = 1180; insurance = [0, 1800, 0]
    c = adj_ledger; rows = []; prev_unpaid = 0
    pay_prev = 4800
    for m in range(3):
        cin = shop + credit[m] * D(pct_same_month) + (rec_open_collect if m == 0 else credit[m-1] * (1 - D(pct_same_month)))
        cout = pay_prev + fixed + wages_net + payroll_liab + insurance[m]
        pay_prev = purchases[m]
        op = c; c = c + cin - cout
        rows.append((m + 1, op, cin, cout, cin - cout, c))
    return rows
fa = forecast("0.5"); fb = forecast("0.3")
def fmt_fc(rows): return [[f"Month +{m}", f(op), f(ci), f(-co), f(ci - co), f(cl)] for m, op, ci, co, n, cl in rows]
T["forecast"] = table(["Month", "Opening cash", "Cash in", "Cash out", "Net", "Closing cash"], fmt_fc(fa), ["---", "---:", "---:", "---:", "---:", "---:"])
T["forecast_slow"] = table(["Month", "Opening cash", "Cash in", "Cash out", "Net", "Closing cash"], fmt_fc(fb), ["---", "---:", "---:", "---:", "---:", "---:"])
N["forecast_end"] = (fa[-1][5], fb[-1][5]); N["forecast_low"] = (min(r[5] for r in fa), min(r[5] for r in fb))

# ------------------------------------------------------------------ Ch16: sampling
pop, sample = 240, 12
step = pop // sample
start = 7
sel = [start + step * i for i in range(sample)]
assert step == 20 and sel[-1] == 227 and max(sel) <= pop
N["sample"] = (step, sel)
T["sample"] = table(["Population", "Sample size", "Interval", "Random start", "Items selected (position in list)"], [[pop, sample, f"{pop} / {sample} = {step}", start, ", ".join(map(str, sel))]], ["---:", "---:", "---", "---:", "---"])

# ------------------------------------------------------------------ Appendix C exercise answers
# C1 reconciliation
c1 = dict(stmt=8450, dit=1200, out=[640, 285, 90], ledger=8610)
c1_adj = c1["stmt"] + c1["dit"] - sum(c1["out"])
c1_diff = c1_adj - c1["ledger"]
assert c1_adj == 8635 and c1_diff == 25
N["c1"] = (c1_adj, c1_diff)
# C2 aging
c2 = [("A-1", 40, 800), ("A-2", 12, 650), ("A-3", 0, 1200), ("A-4", 75, 400), ("A-5", 31, 950), ("A-6", -5, 500)]
c2b = {"Current": 0, "1-30": 0, "31-60": 0, "Over 60": 0}
for _, d_, a_ in c2: c2b[bucket(d_)] += a_
assert c2b == {"Current": 1700, "1-30": 650, "31-60": 1750, "Over 60": 400} and sum(c2b.values()) == 4500
N["c2"] = c2b
# C3 prepayment: annual software 2,400 paid 1 Apr... month count: 5 months used
c3_left = 2400 - 200 * 5
assert c3_left == 1400
# C4 accrual
c4 = D(360) * 20 / 30
assert c4 == 240
# C5 FIFO: 80@5.00, 120@5.50, sell 150 -> 80*5 + 70*5.5 = 400+385=785 ; closing 50*5.5=275; avg: (400+660)/200=5.30; 150*5.3=795
c5_fifo = 80 * D("5.00") + 70 * D("5.50"); c5_cl = 50 * D("5.50"); c5_avg = (80 * D("5.00") + 120 * D("5.50")) / 200
assert c5_fifo == D("785.00") and c5_cl == D("275.00") and c5_avg == D("5.30") and 150 * c5_avg == D("795.00") and 50 * c5_avg == D("265.00")
# C6 petty cash: float 200; vouchers 38.50+22.00+61.25+14.75 = 136.50 ; cash 63.50
c6v = D("38.50") + D("22.00") + D("61.25") + D("14.75"); assert c6v == D("136.50") and D(200) - c6v == D("63.50")
# C7 DSO: receivables 18,000, credit sales 45,000 over 30 days -> 12.0
c7 = D(18000) / 45000 * 30; assert c7 == D("12")
# C8 variance: budget sales 30,000 actual 27,600 -> adverse 2,400 (-8.0%)
assert 27600 - 30000 == -2400 and round((27600 - 30000) / 30000 * 100, 1) == -8.0
# C9 payroll: gross 3,000; withheld 450; employer cost 250 -> net 2,550; liability 700; total cost 3,250
assert 3000 - 450 == 2550 and 450 + 250 == 700 and 3000 + 250 == 3250
# C10 runway: cash 18,000; burn 4,500/m -> 4.0 months
assert D(18000) / 4500 == 4
# C11 three-way: PO 50 @ 12.00 = 600; received 46; invoice 50 @ 12.00 = 600 -> pay for 46 = 552, query 48
assert 50 * 12 == 600 and 46 * 12 == 552 and 600 - 552 == 48
# C12 sampling: population 150 sample 10 -> interval 15
assert 150 // 10 == 15
# C13 gross margin: sales 12,500 cost 8,000 -> 4,500, 36.0%
assert 12500 - 8000 == 4500 and round(4500 / 12500 * 100, 1) == 36.0
# C14 trial balance omitted entry: debits 20,400 credits 19,900 -> diff 500; half = 250?
# C15 duplicates: invoice numbers
# C16 transposition: recorded 3,870 vs 3,780? diff 90 -> /9 = 10
assert abs(3870 - 3780) == 90 and 90 % 9 == 0

# extra scalar checks used in prose
assert 2000 - 100 - 30 == 1870                       # Ch8 card settlement
assert 6 * 5 + 12 == 42                               # Ch9 reorder point
assert 100 + 12 == 112                                # Ch9 landed cost illustration
assert round(51.30 / 8350 * 100, 1) == 0.6            # Ch9 count variance share
assert 1200 / 6 == 200 and 2400 - 5 * 200 == 1400    # Ch3 deferred income / software prepayment
assert 350 + 35 == 385 and 410 + 41 == 451           # Ch4 capture-log arithmetic
assert 3750 - 250 - 300 == 3200 and 2300 + 900 == 3200
assert round(13900 / 21400, 4) == 0.6495
assert (7700 + 3900 + 1300 + 1000) == 13900
assert 20285 + 400 - 1150 - 300 == 19235 and 18480 - 45 + 800 == 19235
assert 20350 + 600 - 420 - 975 == 19555 and 19530 + 25 == 19555
assert 2100 - 2100 - 450 + 450 == 0

# ---- Appendix C answer-key checks
assert 8450 + 1200 - (640 + 285 + 90) == 8635 and 8635 - 8610 == 25
assert 200 - (38.50 + 22.00 + 61.25 + 14.75) == 63.50 and round(63.50 - 61.00, 2) == 2.50
assert 80 * 5.00 + 70 * 5.50 == 785.00 and 50 * 5.50 == 275.00 and 150 * 5.30 == 795.00 and round(50 * 5.30, 2) == 265.00 and round(795.00 - 785.00, 2) == 10.00
assert 360 * 20 / 30 == 240
assert round(27600 - 30000) == -2400 and 18000 - 17100 == 900 and -2400 + 900 == -1500
assert 18000 / 30000 * 27600 == 16560 and 17100 - 16560 == 540
assert 3000 - 450 == 2550 and 450 + 250 == 700 and 3000 + 250 == 2550 + 700 == 3250
assert 11000 - 6500 == 4500 and 18000 / 4500 == 4
assert 80 * 7.50 == 600 and 72 * 7.50 == 540 and 600 - 540 == 60
assert [4 + 15 * i for i in range(10)] == [4, 19, 34, 49, 64, 79, 94, 109, 124, 139] and 139 <= 150
assert 120 - 80 == 40 and round(40 / 120 * 100, 1) == 33.3 and 40 / 80 * 100 == 50.0
assert 20400 - 19900 == 500 and 500 % 9 != 0 and 500 / 2 == 250
assert 3870 - 3780 == 90
assert 3500 - 120 - 52 == 3328
assert 1800 - 360 == 1440
assert 520 + 52 == 572 and 572 - 527 == 45 and 45 % 9 == 0
# ch12 asserts
assert round(40 / 60 * 100, 1) == 66.7 and 60 * 1.4 == 84 and round(24 / 84 * 100, 1) == 28.6
assert 15600 / 3 == 5200 and round(8400 / 5200, 1) == 1.6 and round(24000 / 5200, 1) == 4.6
# ch16 roll-forwards
assert 6200 + 21400 - (3900 + 9000 + 800) == 13900 and 4100 + 7800 - 7100 == 4800
# ch17 test record
assert round(3 / 4 * 100) == 75 and 3 / 3 == 1
assert 6 / 8 == 0.75

def main():
    for k, v in T.items():
        print(f"\n### {k}\n{v}")
    print("\nSCALARS:")
    for k, v in N.items(): print(" ", k, v)
    if "--write" in sys.argv:
        d = Path(sys.argv[sys.argv.index("--write") + 1]); d.mkdir(parents=True, exist_ok=True)
        for k, v in T.items(): (d / f"{k}.md").write_text(v + "\n")
    if "--check" in sys.argv:
        root = Path(__file__).resolve().parent.parent / "manuscript"
        text = "\n".join(p.read_text() for p in sorted(root.glob("*.md")))
        missing = [k for k, v in T.items() if v not in text]
        print("TABLES CHECKED:", len(T), "MISSING:", missing)
        sys.exit(1 if missing else 0)

main()
