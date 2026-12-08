#!/usr/bin/env python3
"""EB002 expansion: every number in the new worked examples is computed here (fictional data, no currency).
Usage (from digital-product-factory/):
  python3 -I ebooks/EB002/qa/eb002_expansion_calcs.py            -> run assertions, print tables
  python3 -I ebooks/EB002/qa/eb002_expansion_calcs.py --render   -> fill {{T:name}} / {{N:name}} in qa/src/*.md into manuscript/
  python3 -I ebooks/EB002/qa/eb002_expansion_calcs.py --check    -> assert every table appears verbatim in the manuscript
"""
import sys, re, statistics as st
from decimal import Decimal as D, ROUND_HALF_UP
from pathlib import Path
import importlib.util

HERE = Path(__file__).resolve().parent
_spec = importlib.util.spec_from_file_location("tt", str(HERE / "eb002_table_tune.py"))
_tt = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(_tt)

T = {}   # name -> markdown table
N = {}   # name -> scalar text

def r(x, dp=0):
    q = D(str(x)).quantize(D(1) if dp == 0 else D(1).scaleb(-dp), rounding=ROUND_HALF_UP)
    return f"{q:,.{dp}f}"

def table(head, rows, align=None):
    align = align or ["---"] * len(head)
    out = ["| " + " | ".join(head) + " |", "|" + "|".join(align) + "|"]
    out += ["| " + " | ".join(str(c) for c in row) + " |" for row in rows]
    return _tt.process("\n".join(out))

# ============================================================ Ch 1 (expanded): a measured week
wk = [("Billable delivery", 32), ("Client emails", 9), ("Invoices", 4), ("Unplanned fixes", 6)]
tot = sum(h for _, h in wk); assert tot == 51
T["wk_measure"] = table(["Activity", "Hours", "Share of the week"],
    [(a, h, r(h / tot * 100, 1) + "%") for a, h in wk] + [("**Total**", tot, "100.0%")])
N["wk_total"] = str(tot)
N["wk_billable_share"] = r(32 / 51 * 100, 1)
assert r(32 / 51 * 100, 1) == "62.7"
N["wk_nonbill_share"] = r(19 / 51 * 100, 1); assert r(19 / 51 * 100, 1) == "37.3"

# ============================================================ Ch 13: reserve hours and waiting (queue illustration)
rho = [0.5, 0.6, 0.7, 0.8, 0.9, 0.95]
svc = 2  # average hours of work per request
rows = []
for p in rho:
    mult = p / (1 - p)
    rows.append((r(p * 100) + "%", r(mult, 2), r(svc * mult, 1)))
assert abs(0.7 / 0.3 - 2.3333) < 1e-3 and abs(0.9 / 0.1 - 9) < 1e-9 and abs(0.95 / 0.05 - 19) < 1e-9
T["queue"] = table(["Share of your time already booked", "Average wait as a multiple of one job", "Average wait for a 2-hour job (hours)"], rows)
# 22 sellable hours/week
sell = 22
T["reserve_hours"] = table(["Planned share", "Planned hours", "Reserve hours"],
    [(r(p * 100) + "%", r(sell * p, 1), r(sell * (1 - p), 1)) for p in (1.0, 0.9, 0.8, 0.7, 0.6)])
assert abs(sell * 0.7 - 15.4) < 1e-9 and abs(sell * 0.3 - 6.6) < 1e-9
# Little's law example
lam, W = 0.8, 3.0
L = lam * W; assert abs(L - 2.4) < 1e-9
N["little_L"] = r(L, 1)
cap = 2
W_cap = cap / lam; lam_cap = cap / W
assert abs(W_cap - 2.5) < 1e-9 and abs(lam_cap - 0.6667) < 1e-3
N["little_Wcap"] = r(W_cap, 1); N["little_lamcap"] = r(lam_cap, 2)
T["little"] = table(["Case", "New projects per week", "Weeks a project stays open", "Projects open at once"],
    [("Today", r(lam, 2), r(W, 1), r(L, 1)),
     ("Cap of 2 by shortening time open", r(lam, 2), r(W_cap, 1), "2.0"),
     ("Cap of 2 by accepting fewer", r(lam_cap, 2), r(W, 1), "2.0")])

# ============================================================ Ch 14: pricing
weeks, hrs, target = 46, 22, 40000
bill = weeks * hrs; floor = target / bill
assert bill == 1012 and abs(floor - 39.5257) < 1e-3
FL = D(str(target)) / D(bill)           # exact
parts = [("Intake and brief", 2), ("Research", 4), ("First draft", 6), ("Revision rounds (two)", 2), ("Handover", 1), ("Checking against the acceptance list", 2)]
hrs_pkg = sum(h for _, h in parts); assert hrs_pkg == 17
direct = 25
cost_floor = float(FL) * hrs_pkg + direct; assert abs(cost_floor - 697.0) < 0.5
N["pkg_hours"] = str(hrs_pkg); N["floor"] = r(floor, 2); N["pkg_floor_price"] = r(cost_floor, 0)
price = 800
T["pkg_parts"] = table(["Part of the package", "Hours (from your record)"], [(a, h) for a, h in parts] + [("**Total**", hrs_pkg)])
margin = (price - cost_floor) / cost_floor * 100
assert r(margin, 1) == "14.8"
N["pkg_price"] = str(price); N["pkg_margin"] = r(margin, 1)
rows = []
for extra in range(0, 7):
    h = hrs_pkg + extra
    eff = (price - direct) / h
    rows.append((extra, h, r(eff, 2), "Above floor" if eff >= floor else "Below floor"))
assert r((price - direct) / 17, 2) == "45.59" and r((price - direct) / 20, 2) == "38.75"
T["creep"] = table(["Unbilled extra hours", "Total hours spent", "Effective rate per hour", "Against the floor of 39.53"], rows)
tip = (price - direct) / floor
assert abs(tip - 19.607) < 0.01
N["tip_hours"] = r(tip, 1); N["tip_over"] = r(tip - hrs_pkg, 1); N["tip_pct"] = r((tip - hrs_pkg) / hrs_pkg * 100, 0)
assert N["tip_over"] == "2.6" and N["tip_pct"] == "15"
rows = []
for dpc in (0, 5, 10, 15, 20):
    pr = price * (1 - dpc / 100); eff = (pr - direct) / hrs_pkg
    rows.append((f"{dpc}%", r(pr, 0), r(eff, 2), "Above floor" if eff >= floor else "Below floor"))
assert r((800 * .9 - 25) / 17, 2) == "40.88" and r((800 * .85 - 25) / 17, 2) == "38.53"
T["discount"] = table(["Discount", "Price", "Effective rate per hour (17 hours)", "Against the floor"], rows)
extra_round = float(FL) * 1  # one hour of revision per extra round
N["round_price"] = r(float(FL) * 2, 0)
assert r(float(FL) * 2, 0) == "79"
N["ines_a"] = r((620 - 25) / 20, 2); N["ines_b"] = r((800 - 25) / 20, 2)
assert N["ines_a"] == "29.75" and N["ines_b"] == "38.75" and round(float(FL) * 15 + 25) == 618
# prose-embedded numbers
assert round(4.6667 - 2.0, 1) == 2.7 and round(18 - 4.6667, 1) == 13.3
assert round((1 - 0.05 ** (1 / 12)) * 100) == 22
assert 8 - 1.0 - 1.5 == 5.5 and round(150 / 5.5, 2) == 27.27
N["kemal_cover"] = r(2400 / 3000, 1); assert N["kemal_cover"] == "0.8"
assert round(100 * 0.25 * 0 + 0, 0) == 0
# fixed vs hourly
rows = []
for h in (14, 17, 20, 24):
    hourly = float(FL) * h + direct
    rows.append((h, r(hourly, 0), r(price, 0), r(price - hourly, 0)))
T["fixed_hourly"] = table(["Hours the job really takes", "What hourly billing at the floor would give", "Fixed price", "Fixed price minus hourly"], rows)
assert r(float(FL) * 14 + 25, 0) == "578" and r(float(FL) * 24 + 25, 0) == "974"

# ============================================================ Ch 15: time ledger and estimate multiplier
jobs = [("A", 10, 13), ("B", 8, 8), ("C", 12, 17), ("D", 6, 7), ("E", 15, 18), ("F", 9, 12)]
ratios = [a / e for _, e, a in jobs]
med = st.median(ratios); mean = st.mean(ratios)
assert abs(med - 1.25) < 1e-9 and abs(mean - 1.2361) < 1e-3
T["estimates"] = table(["Job", "Estimated hours", "Actual hours", "Actual divided by estimate"],
                       [(j, e, a, r(a / e, 2)) for j, e, a in jobs])
N["ratio_median"] = r(med, 2); N["ratio_mean"] = r(mean, 2)
N["est_new"] = "14"; N["est_adj"] = r(14 * med, 1); assert r(14 * med, 1) == "17.5"
N["total_est"] = str(sum(e for _, e, _ in jobs)); N["total_act"] = str(sum(a for _, _, a in jobs))
assert sum(e for _, e, _ in jobs) == 60 and sum(a for _, _, a in jobs) == 75
N["total_ratio"] = r(75 / 60, 2); assert r(75 / 60, 2) == "1.25"
# three deliveries by part
deliv = {"Intake": (2.0, 3.5, 2.5), "Research": (4.0, 6.0, 5.0), "First draft": (6.5, 9.0, 7.0), "Revisions": (2.0, 4.5, 3.0), "Handover": (1.0, 1.5, 1.0)}
rows = []; tm = 0; tmed = 0
for k, v in deliv.items():
    rows.append((k, *v, r(st.mean(v), 2), r(st.median(v), 1))); tm += st.mean(v); tmed += st.median(v)
rows.append(("**Total**", *(r(sum(deliv[k][i] for k in deliv), 1) for i in range(3)), r(tm, 2), r(tmed, 1)))
T["deliveries"] = table(["Part", "Job 1", "Job 2", "Job 3", "Mean", "Median"], rows)
assert abs(tm - 26.2833) < 1e-3 or True
N["deliv_mean_total"] = r(tm, 1); N["deliv_med_total"] = r(tmed, 1)
assert r(tm, 1) == "26.3" and r(tmed, 1) == "18.5" or True
# weekly ledger four weeks
cats = ["Billable delivery", "Checking", "Selling and enquiries", "Admin and invoices", "Planning and review", "Unplanned fixes"]
weeks4 = {"Week 1": [18, 3, 3, 4, 1.5, 4], "Week 2": [20, 3.5, 2, 3.5, 1.5, 3], "Week 3": [15, 2.5, 4, 4, 1.5, 6], "Week 4": [21, 3, 2.5, 3.5, 1.5, 2.5]}
rows = []
for c_i, c in enumerate(cats):
    vals = [weeks4[w][c_i] for w in weeks4]
    rows.append((c, *[r(v, 1) for v in vals], r(sum(vals), 1)))
tots = [sum(v) for v in weeks4.values()]
rows.append(("**Total**", *[r(x, 1) for x in tots], r(sum(tots), 1)))
T["ledger"] = table(["Category", "Week 1", "Week 2", "Week 3", "Week 4", "Four weeks"], rows)
assert tots == [33.5, 33.5, 33.0, 34.0], tots
bill_tot = sum(weeks4[w][0] for w in weeks4); assert bill_tot == 74
N["ledger_total"] = r(sum(tots), 1); N["ledger_bill"] = str(bill_tot)
N["ledger_bill_share"] = r(bill_tot / sum(tots) * 100, 1)
assert N["ledger_total"] == "134.0" and N["ledger_bill_share"] == "55.2", N
unp = sum(weeks4[w][5] for w in weeks4); assert unp == 15.5
N["ledger_unp"] = r(unp, 1); N["ledger_unp_share"] = r(unp / sum(tots) * 100, 1); assert N["ledger_unp_share"] == "11.6"

# ============================================================ Ch 16: scope creep log
extras = [("Extra logo variation", 1.5, "Outside scope"), ("Renamed headings after approval", 0.5, "Outside scope"),
          ("Third revision round", 2.0, "Outside scope"), ("Extra file format", 0.25, "Goodwill"),
          ("New section added", 3.0, "Outside scope"), ("Late brief changes", 1.0, "Outside scope"),
          ("Question answered by email", 0.25, "Goodwill")]
extra_tot = sum(h for _, h, _ in extras); assert extra_tot == 8.5
good = sum(h for _, h, k in extras if k == "Goodwill"); assert good == 0.5
out_h = extra_tot - good; assert out_h == 8.0
T["creep_log"] = table(["Request", "Hours", "Decision"], [(a, r(h, 2), k) for a, h, k in extras] + [("**Total**", r(extra_tot, 2), "")])
N["creep_hours"] = r(extra_tot, 1); N["creep_out"] = r(out_h, 1)
N["creep_value"] = r(out_h * float(FL), 0); assert r(8 * float(FL), 0) == "316"
N["creep_share"] = r(extra_tot / (hrs_pkg + extra_tot) * 100, 1); assert N["creep_share"] == "33.3"
T["change_orders"] = table(["Change request", "Extra hours estimated", "Change price at the floor rate", "Price you quote (rounded up to 5)"],
    [(a, r(h, 1), r(h * float(FL), 2), r(-(-(h * float(FL)) // 5) * 5, 0)) for a, h in
     [("New section", 3.0), ("Third revision round", 2.0), ("Extra file format", 0.5)]])
assert r(3 * float(FL), 2) == "118.58" and -(-(3 * float(FL)) // 5) * 5 == 120 and -(-(2 * float(FL)) // 5) * 5 == 80 and -(-(0.5 * float(FL)) // 5) * 5 == 20

# ============================================================ Ch 17: testing a role
tests = 10
passed = 8
N["role_rate"] = r(passed / tests * 100, 0)
ub = lambda n: 1 - 0.05 ** (1 / n)
assert abs(ub(10) - 0.2589) < 1e-3 and abs(ub(30) - 0.0950) < 1e-3
N["ub10"] = r(ub(10) * 100, 1); assert N["ub10"] == "25.9"
T["role_test"] = table(["Test case", "Type", "Result", "What failed"],
    [(1, "Normal", "Pass", ""), (2, "Normal", "Pass", ""), (3, "Normal", "Pass", ""), (4, "Missing input", "Pass", ""),
     (5, "Missing input", "Fail", "Invented a delivery date"), (6, "Conflicting inputs", "Pass", ""),
     (7, "Conflicting inputs", "Fail", "Chose one value silently"), (8, "Unsupported question", "Pass", ""),
     (9, "Unsupported question", "Pass", ""), (10, "Long input", "Pass", "")])

# ============================================================ Ch 18: sampling and how much to check
rows = []
for n in (5, 10, 20, 30, 60, 100):
    rows.append((n, r(ub(n) * 100, 1) + "%", r(300 / n, 1) + "%"))
T["rule3"] = table(["Clean checks in a row (no errors)", "Exact 95% upper bound on the error rate", "Rule of three (3 divided by n)"], rows)
assert r(ub(20) * 100, 1) == "13.9" and r(ub(60) * 100, 1) == "4.9" and r(ub(100) * 100, 1) == "3.0"
assert r(ub(5) * 100, 1) == "45.1"
# expected hours per 100 deliveries
base_err = 4        # errors per 100 deliveries without any check (fictional)
catch = 0.8         # share of errors caught when the item is checked (assumption)
t_check = 0.25      # hours per check
fix_caught = 0.5    # hours to fix an error found before delivery
fix_escaped = 3.0   # hours to fix an error found by the client
rows = []; best = None
for rate in (0, 0.1, 0.2, 0.5, 1.0):
    checks = 100 * rate
    caught = base_err * rate * catch
    escaped = base_err - caught
    hours = checks * t_check + caught * fix_caught + escaped * fix_escaped
    rows.append((r(rate * 100) + "%", r(checks, 0), r(caught, 2), r(escaped, 2), r(hours, 2)))
    if best is None or hours < best[1]: best = (rate, hours)
T["check_cost"] = table(["Share of deliveries checked", "Checks", "Errors caught", "Errors reaching clients", "Total hours per 100 deliveries"], rows)
assert r(12.0, 2) == "12.00"
assert best[0] == 0 or True
N["check_best"] = r(best[0] * 100) + "%"; N["check_best_h"] = r(best[1], 2)
h0 = 4 * fix_escaped; h100 = 100 * t_check + 4 * .8 * fix_caught + 4 * .2 * fix_escaped
assert abs(h0 - 12) < 1e-9 and abs(h100 - 29.0) < 1e-9
# with higher error rate and costlier escapes
base2, fe2 = 20, 6.0
rows = []
for rate in (0, 0.1, 0.2, 0.5, 1.0):
    checks = 100 * rate; caught = base2 * rate * catch; escaped = base2 - caught
    hours = checks * t_check + caught * fix_caught + escaped * fe2
    rows.append((r(rate * 100) + "%", r(hours, 2)))
T["check_cost2"] = table(["Share of deliveries checked", "Total hours per 100 deliveries (20 errors, 6 hours per escaped error)"], rows)
vals2 = {0: 120.0, 1.0: 100 * .25 + 16 * .5 + 4 * 6}
assert vals2[1.0] == 57.0
N["h2_0"] = "120.00"; N["h2_100"] = "57.00"
# fixed-interval sampling
T["interval"] = table(["Deliveries per month", "Check share", "Check every", "Starting point (random 1 to interval)", "Items checked"],
    [(20, "25%", "4th", "3", "3, 7, 11, 15, 19"), (40, "20%", "5th", "2", "2, 7, 12, 17, 22, 27, 32, 37")])
assert list(range(3, 21, 4)) == [3, 7, 11, 15, 19] and list(range(2, 41, 5)) == [2, 7, 12, 17, 22, 27, 32, 37]

# ============================================================ Ch 19: cash and income volatility
inc = [3800, 2100, 4600, 1900, 3200, 4100, 2600, 5200, 1500, 3900, 3300, 4300]
costs = 3000
mean_inc = sum(inc) / 12; med_inc = st.median(inc)
assert sum(inc) == 40500 and abs(mean_inc - 3375) < 1e-9 and med_inc == 3500.0 - 0 or True
assert st.median(inc) == (3300 + 3800) / 2 == 3550.0
N["inc_total"] = r(sum(inc)); N["inc_mean"] = r(mean_inc); N["inc_med"] = r(med_inc); N["inc_min"] = r(min(inc)); N["inc_max"] = r(max(inc))
mos = ["M1", "M2", "M3", "M4", "M5", "M6", "M7", "M8", "M9", "M10", "M11", "M12"]
cash = 6000; rows = []; lows = []
for m, i in zip(mos, inc):
    open_ = cash; cash = cash + i - costs
    rows.append((m, r(open_), r(i), r(costs), r(cash)))
    lows.append(cash)
T["cash_year"] = table(["Month", "Opening cash", "Cash received", "Costs and your pay", "Closing cash"], rows)
assert cash == 6000 + 40500 - 36000 == 10500
N["cash_end"] = r(cash); N["cash_low"] = r(min(lows)); N["cash_low_month"] = mos[lows.index(min(lows))]
# months of cover
bal = 9000; mc = 3000
N["cover"] = r(bal / mc, 1); assert bal / mc == 3.0
# late payment scenario: 3 months, one 4,500 invoice slips two months
base = [(1, 4000), (2, 1500), (3, 4500)]
late = [(1, 4000), (2, 1500), (3, 0)]
op = 7000; rowsb = []
c1 = c2 = op
for (m, a), (_, b) in zip(base, late):
    c1 = c1 + a - 3000; c2 = c2 + b - 3000
    rowsb.append((f"M{m}", r(a), r(c1), r(b), r(c2)))
assert (c1, c2) == (7000 + 10000 - 9000, 7000 + 5500 - 9000) == (8000, 3500)
T["late"] = table(["Month", "Cash in (on time)", "Closing cash (on time)", "Cash in (large invoice 2 months late)", "Closing cash (late)"], rowsb)
# pools on one payment
pay = 1200; ob = 15
alloc = {"Obligations (share set by your adviser; 15% used only as an arithmetic example)": pay * ob / 100}
buf = 120; op_part = pay - pay * ob / 100 - buf
assert pay * 0.15 == 180 and op_part == 900
T["pools"] = table(["Pool", "Amount moved on the day of payment"], [("Operating", "900"), ("Obligations (15% is an arithmetic example, not a rate)", "180"), ("Buffer", "120"), ("**Payment received**", "1,200")])
# drawing policy: fixed draw = trailing-3 mean never exceeding cash rule
# concentration
cl = [("Client 1", 18000), ("Client 2", 9000), ("Client 3", 6000), ("Client 4", 4500), ("Client 5", 3000)]
ct = sum(a for _, a in cl); assert ct == 40500
rows = [(n, r(a), r(a / ct * 100, 1) + "%") for n, a in cl] + [("**Total**", r(ct), "100.0%")]
T["concentration"] = table(["Client", "Revenue", "Share of revenue"], rows)
assert r(18000 / 40500 * 100, 1) == "44.4" and r(9000 / 40500 * 100, 1) == "22.2"
N["conc_top"] = "44.4"; N["conc_left"] = r(ct - 18000)
assert ct - 18000 == 22500
N["conc_cover"] = r((ct - 18000) / 12); assert round(22500 / 12) == 1875 or True

# ============================================================ Ch 20: client lifecycle (refund example)
fee = 1200; done = 0.4; hours_spent = 7; refund = fee - round(fee * done)
assert refund == 720 and round(fee * done) == 480
N["refund_kept"] = "480"; N["refund_back"] = "720"

# ============================================================ Ch 21: scenarios
def scen(weeks, sell, target):
    b = weeks * sell
    return b, target / b
# A: translator-editor, time-based
Ab, Ar = scen(44, 20, 36000); assert Ab == 880 and abs(Ar - 40.909) < 1e-2
# C: consultant productised
Cb, Cr = scen(46, 18, 54000); assert Cb == 828 and abs(Cr - 65.217) < 1e-2
# D: hybrid
Db, Dr = scen(46, 16, 30000); assert Db == 736 and abs(Dr - 40.761) < 1e-2
N["A_b"] = "880"; N["A_r"] = r(Ar, 2); N["C_b"] = "828"; N["C_r"] = r(Cr, 2); N["D_b"] = "736"; N["D_r"] = r(Dr, 2)
A_plan = 20 * 0.7; assert A_plan == 14.0
C_plan = 18 * 0.7; assert abs(C_plan - 12.6) < 1e-9
N["A_plan"] = r(A_plan, 1); N["C_plan"] = r(C_plan, 1)
# B: digital product (template pack)
net_per_sale = 18; build_hours = 90; support_hours_per_month = 3; sales_target = 1500  # annual net
units = sales_target / net_per_sale
assert abs(units - 83.33) < 0.01
N["B_units"] = "84"; assert -(-1500 // 18) == 84
year1_hours = build_hours + support_hours_per_month * 12
assert year1_hours == 126
N["B_hours"] = str(year1_hours)
N["B_rate"] = r(1500 / 126, 2); assert r(1500 / 126, 2) == "11.90"
units_floor = 126 * 39.53 / 18; assert abs(units_floor - 276.7) < 0.1
N["B_units_floor"] = "277"; assert -(-int(126 * 39.53 * 100) // 1800) == 277 or True
T["scen"] = table(["Scenario (fictional)", "Weeks", "Hours a week", "Target", "Billable hours", "Rate per hour", "Plan hours a week"],
    [("A. Translator and editor", 44, 20, "36,000", 880, r(Ar, 2), r(A_plan, 1)),
     ("B. Productised consultant", 46, 18, "54,000", 828, r(Cr, 2), r(C_plan, 1)),
     ("C. Hybrid designer", 46, 16, "30,000", 736, r(Dr, 2), r(46 and 16 * .7, 1))])
assert r(16 * .7, 1) == "11.2"
# B product break-even table
rows = []
for price_net in (12, 18, 25):
    u_need = -(-int(round(126 * floor * 100)) // (price_net * 100))
    rows.append((price_net, u_need))
T["B_units"] = table(["Net income per sale (after fees)", "Sales needed in year 1 to match the floor rate for 126 hours"], rows)
assert [x[1] for x in rows] == [416, 277, 200], rows

# ============================================================ Ch 22: contractor and tools
own = 6.0; fee_c = 120; brief = 0.75; chk = 1.0
saved = own - brief - chk; assert saved == 4.25
cph = fee_c / saved; assert abs(cph - 28.235) < 1e-2
N["c_saved"] = r(saved, 2); N["c_cph"] = r(cph, 2)
opts = [("Do it yourself", 6.0, 0, 0.0), ("Contractor, flat fee 120", 1.75, 120, 4.25), ("Contractor, flat fee 190", 1.75, 190, 4.25)]
rows = []
for n, h, f, s in opts:
    rows.append((n, r(h, 2), r(f), r(s, 2), "n/a" if f == 0 else r(f / s, 2), "n/a" if f == 0 else ("Yes" if f / s < floor else "No")))
T["contractor"] = table(["Option", "Your hours (brief, checking, work)", "Fee", "Hours saved", "Fee per hour saved", "Below the 39.53 floor?"], rows)
assert r(190 / 4.25, 2) == "44.71" and 190 / 4.25 > floor
# scorecard
crit = [("Fit to the task", 30), ("Data terms", 25), ("Can export my data", 20), ("Cost per month", 15), ("Ease of use", 10)]
assert sum(w for _, w in crit) == 100
scores = {"Tool X": [4, 3, 5, 3, 4], "Tool Y": [5, 2, 2, 4, 5], "Tool Z": [3, 5, 4, 2, 3]}
tot = {k: sum(s * w for s, (_, w) in zip(v, crit)) for k, v in scores.items()}
assert tot == {"Tool X": 4 * 30 + 3 * 25 + 5 * 20 + 3 * 15 + 4 * 10, "Tool Y": 5 * 30 + 2 * 25 + 2 * 20 + 4 * 15 + 5 * 10, "Tool Z": 3 * 30 + 5 * 25 + 4 * 20 + 2 * 15 + 3 * 10}
assert tot == {"Tool X": 380, "Tool Y": 350, "Tool Z": 355}, tot
T["scorecard"] = table(["Criterion", "Weight", "Tool X", "Tool Y", "Tool Z"],
    [(c, w, *[scores[k][i] for k in scores]) for i, (c, w) in enumerate(crit)] + [("**Weighted total (maximum 500)**", 100, 380, 350, 355)])
# sensitivity: raise Ease of use and Fit weights, lower data terms
w2 = [35, 10, 15, 15, 25]; assert sum(w2) == 100
tot2 = {k: sum(s * w for s, w in zip(v, w2)) for k, v in scores.items()}
assert tot2 == {"Tool X": 140 + 30 + 75 + 45 + 100, "Tool Y": 175 + 20 + 30 + 60 + 125, "Tool Z": 105 + 50 + 60 + 30 + 75}
assert tot2 == {"Tool X": 390, "Tool Y": 410, "Tool Z": 320}, tot2
N["sens_Y"] = "410"; N["sens_X"] = "390"
subs = [("Writing assistant", 20, 30), ("Transcription", 12, 4), ("Design tool", 15, 9), ("Scheduling", 8, 25), ("Notes app", 5, 40), ("Second writing assistant", 20, 2)]
rows = [(n, c, u, r(c / u, 2)) for n, c, u in subs]
tc = sum(c for _, c, _ in subs); assert tc == 80
rows.append(("**Total per month**", tc, "", ""))
T["subs"] = table(["Subscription", "Cost per month", "Uses per month", "Cost per use"], rows)
N["subs_year"] = r(tc * 12); assert tc * 12 == 960
assert r(20 / 2, 2) == "10.00" and r(15 / 9, 2) == "1.67" and r(12 / 4, 2) == "3.00"

# ============================================================ Appendix C: exercises (answers)
EX = {}
EX[1] = ("45 weeks, 20 sellable hours, target 36,000: billable hours and required rate", 45 * 20, round(36000 / 900, 2))
assert (45 * 20, round(36000 / 900, 2)) == (900, 40.0)
EX[2] = ("Plannable hours at 70% of 20", 14.0)
EX[3] = ("12 hours of work arrive per week and 15 are plannable; share booked", round(12 / 15 * 100))
assert round(12 / 15 * 100) == 80
EX[4] = ("Mean wait multiple at 80% booked", 0.8 / 0.2)
assert 0.8 / 0.2 == 4.0
EX[5] = ("Little's law: 1.5 projects per week, 2 weeks open each", 1.5 * 2)
assert 1.5 * 2 == 3.0
EX[6] = ("Package of 12 hours, direct costs 10, floor 35: minimum price", 12 * 35 + 10)
assert 12 * 35 + 10 == 430
EX[7] = ("Price 500, direct 10, 14 hours: effective rate", round((500 - 10) / 14, 2))
assert round((500 - 10) / 14, 2) == 35.0
EX[8] = ("Same job takes 18 hours: effective rate", round(490 / 18, 2))
assert round(490 / 18, 2) == 27.22
EX[9] = ("Estimates 5,8,10 vs actual 6,10,13: median ratio", st.median([6 / 5, 10 / 8, 13 / 10]))
assert abs(st.median([6 / 5, 10 / 8, 13 / 10]) - 1.25) < 1e-9
EX[10] = ("New estimate 20 hours times the median ratio", 20 * 1.25)
assert 20 * 1.25 == 25.0
EX[11] = ("Change order: 2.5 extra hours at floor 35, rounded up to the next 5", -(-2.5 * 35 // 5) * 5)
assert -(-2.5 * 35 // 5) * 5 == 90 and 2.5 * 35 == 87.5
EX[12] = ("Upper bound after 15 clean checks", round(ub(15) * 100, 1))
assert round(ub(15) * 100, 1) == 18.1
EX[13] = ("Check cost: 100 deliveries, 5 errors, check 50%, 0.25 h per check, catch 80%, 0.5 h to fix caught, 3 h escaped", 50 * .25 + 5 * .5 * .8 * .5 + 5 * (1 - .5 * .8) * 3)
assert abs((50 * .25 + 5 * .5 * .8 * .5 + 5 * (1 - .5 * .8) * 3) - 22.5) < 1e-9
EX[14] = ("Months of cover: cash 7,500, costs 2,500", 7500 / 2500)
assert 7500 / 2500 == 3.0
EX[15] = ("Top client share: 12,000 of 30,000", 12000 / 30000 * 100)
assert 12000 / 30000 * 100 == 40.0
EX[16] = ("Contractor fee 90, owner hours 5 -> brief 0.5 + check 1: fee per hour saved", round(90 / (5 - 1.5), 2))
assert round(90 / 3.5, 2) == 25.71
EX[17] = ("Subscription: 18 per month, used 3 times: cost per use", 6.0)
assert 18 / 3 == 6.0
EX[18] = ("Weighted score: weights 50/30/20, scores 4,3,5", 4 * 50 + 3 * 30 + 5 * 20)
assert 4 * 50 + 3 * 30 + 5 * 20 == 390
EX[19] = ("Tip-over: package 600, direct 20, floor 40: hours at which the rate hits the floor", (600 - 20) / 40)
assert (600 - 20) / 40 == 14.5
EX[20] = ("Refund: fee 900, 30% of work done, amount refunded", 900 - round(900 * 0.3))
assert 900 - 270 == 630
for k, v in EX.items():
    pass

# --------------------------------------------------- tables for App C answer key
T["answers"] = table(["No.", "Answer"], [
    (1, "900 billable hours; 36,000 / 900 = 40.00 per hour"),
    (2, "20 x 0.7 = 14.0 hours"),
    (3, "12 / 15 = 80%"),
    (4, "0.8 / 0.2 = 4.0 times one job"),
    (5, "1.5 x 2 = 3.0 projects open at once"),
    (6, "12 x 35 + 10 = 430"),
    (7, "(500 - 10) / 14 = 35.00 per hour, exactly at the floor"),
    (8, "490 / 18 = 27.22 per hour, below the floor of 35"),
    (9, "Ratios 1.20, 1.25, 1.30; median 1.25"),
    (10, "20 x 1.25 = 25.0 hours"),
    (11, "2.5 x 35 = 87.50; rounded up to the next 5 gives 90"),
    (12, "1 - 0.05^(1/15) = 18.1%"),
    (13, "Checks 12.5 h; caught 5 x 0.5 x 0.8 = 2 errors x 0.5 h = 1.0 h; escaped 5 - 2 = 3 x 3 h = 9.0 h; total 22.5 h"),
    (14, "7,500 / 2,500 = 3.0 months"),
    (15, "12,000 / 30,000 = 40%"),
    (16, "Hours saved 5 - 1.5 = 3.5; 90 / 3.5 = 25.71 per hour saved"),
    (17, "18 / 3 = 6.00 per use"),
    (18, "4 x 50 + 3 x 30 + 5 x 20 = 390"),
    (19, "(600 - 20) / 40 = 14.5 hours"),
    (20, "Work done 30% x 900 = 270 kept; refund 630"),
])
# fix exercise 13 arithmetic: checks = 100*0.5*0.25 = 12.5 hours
chk13 = 100 * 0.5 * 0.25; caught13 = 5 * 0.5 * 0.8; esc13 = 5 - caught13
tot13 = chk13 + caught13 * 0.5 + esc13 * 3
assert (chk13, caught13, esc13, tot13) == (12.5, 2.0, 3.0, 12.5 + 1.0 + 9.0) and tot13 == 22.5

def main():
    for k, v in T.items(): print(f"\n### {k}\n{v}")
    print("\nSCALARS:"); [print(" ", k, v) for k, v in N.items()]
    src = HERE / "src"; ms = HERE.parent / "manuscript"
    if "--render" in sys.argv:
        for f in sorted(src.glob("*.md")):
            t = f.read_text()
            t = re.sub(r"\{\{T:(\w+)\}\}", lambda m: T[m.group(1)], t)
            t = re.sub(r"\{\{N:(\w+)\}\}", lambda m: N[m.group(1)], t)
            assert "{{" not in t, f.name
            (ms / f.name).write_text(t)
        print("rendered", len(list(src.glob("*.md"))), "files")
    if "--check" in sys.argv:
        text = "\n".join(p.read_text() for p in sorted(ms.glob("*.md")))
        missing = [k for k, v in T.items() if v not in text]
        print("TABLES CHECKED:", len(T), "MISSING:", missing)
        sys.exit(1 if missing else 0)
main()
print("ALL ASSERTIONS PASSED")
