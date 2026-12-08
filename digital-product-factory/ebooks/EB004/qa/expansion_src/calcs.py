"""EB004 expansion: every number used in the new worked examples is computed and asserted here (fictional data, one unspecified currency).
Imported by gen.py. Run directly (python3 -I) to execute all assertions and print the tables."""
import math, random, importlib.util
from decimal import Decimal as D, ROUND_HALF_UP
from pathlib import Path
from statistics import NormalDist, stdev, mean

_spec = importlib.util.spec_from_file_location("tt", str(Path(__file__).resolve().parent.parent / "eb004_table_tune.py"))
_tt = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(_tt)
T = {}; N = {}

def r(x, dp=0):
    q = D(str(x)).quantize(D(1) if dp == 0 else D(1).scaleb(-dp), rounding=ROUND_HALF_UP)
    return q
def f(x, dp=0):
    q = r(x, dp); s = f"{abs(q):,.{dp}f}"
    return f"-{s}" if q < 0 else s
def pct(num, den, dp=1): return f(D(num) * 100 / D(den), dp) + "%"
def table(head, rows, align=None):
    align = align or ["---"] * len(head)
    out = ["| " + " | ".join(head) + " |", "|" + "|".join(a for a in align) + "|"]
    out += ["| " + " | ".join(str(c) for c in row) + " |" for row in rows]
    return _tt.process("\n".join(out))

# ============ A. Funnel (workbook synthetic data, weeks 1-8) ============
V = [400, 420, 380, 410, 450, 440, 460, 430]; E = [20, 22, 18, 21, 25, 24, 26, 23]
Q = [8, 9, 7, 8, 10, 9, 11, 10]; A = [3, 3, 2, 4, 4, 5, 5, 4]
rates = [D(e) / D(v) for e, v in zip(E, V)]
h1 = slice(0, 4); h2 = slice(4, 8)
avg1 = sum(rates[h1]) / 4; avg2 = sum(rates[h2]) / 4
pool1 = D(sum(E[h1])) / sum(V[h1]); pool2 = D(sum(E[h2])) / sum(V[h2])
assert (sum(V[h1]), sum(E[h1]), sum(Q[h1]), sum(A[h1])) == (1610, 81, 32, 12)
assert (sum(V[h2]), sum(E[h2]), sum(Q[h2]), sum(A[h2])) == (1780, 98, 40, 18)
assert f(avg1 * 100, 2) == "5.02" and f(avg2 * 100, 2) == "5.50" and f((avg2 - avg1) * 100, 2) == "0.48"   # matches the tested workbook (F12, F13, F14)
assert f(pool1 * 100, 2) == "5.03" and f(pool2 * 100, 2) == "5.51" and f((pool2 - pool1) * 100, 2) == "0.47"
T["fun_both"] = table(["Weeks", "Visits", "Enquiries", "Average of weekly rates", "Total enquiries / total visits"],
    [["1 to 4", "1,610", "81", f(avg1 * 100, 2) + "%", f(pool1 * 100, 2) + "%"], ["5 to 8", "1,780", "98", f(avg2 * 100, 2) + "%", f(pool2 * 100, 2) + "%"],
     ["Change (points)", "", "", f((avg2 - avg1) * 100, 2), f((pool2 - pool1) * 100, 2)]])
T["fun_weekly"] = table(["Week", "Visits", "Enquiries", "Quotes sent", "Accepted", "Enquiry rate", "Quote rate", "Acceptance"],
    [[i + 1, V[i], E[i], Q[i], A[i], pct(E[i], V[i], 2), pct(Q[i], E[i], 1), pct(A[i], Q[i], 1)] for i in range(8)])
sd_rate = D(str(stdev([float(x) for x in rates]))) * 100
lo, hi = min(rates) * 100, max(rates) * 100
assert f(lo, 2) == "4.74" and f(hi, 2) == "5.65" and f(sd_rate, 2) == "0.30", (f(lo, 2), f(hi, 2), f(sd_rate, 2))
assert min(rates[4:]) > max(rates[:4]) and f(min(rates[4:]) * 100, 2) == '5.35' and f(max(rates[:4]) * 100, 2) == '5.24'
N.update(rate_lo=f(lo, 2), rate_hi=f(hi, 2), rate_sd=f(sd_rate, 2), h2_min='5.35', h1_max='5.24')
# stage conversion weeks 5-8
v, e, q, a = sum(V[h2]), sum(E[h2]), sum(Q[h2]), sum(A[h2])
assert (pct(e, v, 1), pct(q, e, 1), pct(a, q, 1)) == ("5.5%", "40.8%", "45.0%")
T["fun_stages"] = table(["Step", "From", "To", "Rate"], [["Visit to enquiry", f(v), e, pct(e, v)], ["Enquiry to quote", e, q, pct(q, e)], ["Quote to accepted", q, a, pct(a, q)], ["Visit to accepted (whole chain)", f(v), a, pct(a, v, 2)]])
assert pct(a, v, 2) == "1.01%"
# economics (fictional)
AOV, MARGIN = D(180), D("0.45"); contrib = AOV * MARGIN
assert contrib == D("81")
tool, paid, hours, hourly = 40, 150, 16, 15
cost2 = tool + paid + hours * hourly; cost1 = tool + 0 + hours * hourly
assert (cost1, cost2) == (280, 430)
ret1 = sum(A[h1]) * contrib - cost1; ret2 = sum(A[h2]) * contrib - cost2
assert (ret1, ret2) == (692, 1028)
T["fun_econ"] = table(["Line", "Weeks 1 to 4", "Weeks 5 to 8"],
    [["Email tool", f(tool), f(tool)], ["Paid test (spend cap)", "0", f(paid)], ["Owner time: 16 hours at 15", f(hours * hourly), f(hours * hourly)], ["Total marketing cost", f(cost1), f(cost2)],
     ["Accepted quotes", sum(A[h1]), sum(A[h2])], ["Contribution at 81 each", f(sum(A[h1]) * contrib), f(sum(A[h2]) * contrib)],
     ["Contribution minus marketing cost", f(ret1), f(ret2)], ["Marketing cost per enquiry", f(D(cost1) / sum(E[h1]), 2), f(D(cost2) / sum(E[h2]), 2)],
     ["Marketing cost per accepted quote", f(D(cost1) / sum(A[h1]), 2), f(D(cost2) / sum(A[h2]), 2)]])
assert f(D(cost1) / 81, 2) == "3.46" and math.ceil(D(cost2) / contrib) == 6 and math.ceil(D(cost1) / contrib) == 4
assert (f(D(430) / 98, 2), f(D(430) / 18, 2), f(D(280) / 81, 2), f(D(280) / 12, 2)) == ("4.39", "23.89", "3.46", "23.33")
N.update(contrib=f(contrib), be1=4, be2=6)
assert f(D(430) / 81, 2) == '5.31'
# one stage at a time +10 percent relative
base = D(18)
T["fun_whatif"] = table(["If this stage improves by 10% (relative)", "Accepted quotes in four weeks"],
    [["Nothing changes", f(base, 1)], ["Visits", f(base * D("1.1"), 1)], ["Visit-to-enquiry rate", f(base * D("1.1"), 1)], ["Enquiry-to-quote rate", f(base * D("1.1"), 1)], ["Quote-to-accepted rate", f(base * D("1.1"), 1)]])
assert base * D("1.1") == D("19.8")
# reply-step improvement: raising enquiry-to-quote from 39.8% to 50%
newq = D(98) * D("0.5"); assert newq == 49 and f(newq * D(18) / 40, 1) == "22.1"
# stage that is "cheaper" to move: points needed
N.update(reply_gain=f(newq * D(18) / 40, 1))
# weighted blend caution
assert D(sum(A)) / D(sum(Q)) * 100 > 0

# ============ B. Capacity plan ============
FORMATS = [("Short guide (about 600 words)", D("0.5"), D("0.5"), D("0.75"), D("0.75"), D("0.25"), D("0.25")),
           ("Email (one topic, one link)", D("0.25"), D("0.25"), D("0.25"), D("0.5"), D("0.25"), D("0.25")),
           ("Social post with image", D("0.25"), D("0.25"), D("0.25"), D("0.25"), D("0.25"), D("0.25")),
           ("Short video script and edit", D("0.5"), D("0.5"), D("0.5"), D("0.5"), D("0.25"), D("0.75"))]
hrs = {}
rows = []
for n_, *p in FORMATS:
    tot = sum(p); hrs[n_] = tot; rows.append([n_] + [f(x, 2) for x in p] + [f(tot, 2)])
assert [float(v) for v in hrs.values()] == [3.0, 1.75, 1.5, 3.0]
T["cap_formats"] = table(["Format", "Brief", "AI draft and prompt", "Claims check", "Edit", "Approve", "Publish and log", "Total hours"], rows)
G, EM, SO, VI = [hrs[k] for k in hrs]
week_hours = D(6); reserve = week_hours * D("0.2"); usable = week_hours - reserve
assert reserve == D("1.2") and usable == D("4.8")
plans = [("A", 1, 1, 2, 0), ("B", 1, 0, 3, 0), ("C", 0, 1, 3, 1), ("D", 1, 1, 1, 0)]
rows = []; N["plan_ok"] = []
for nm, g, e_, s_, v_ in plans:
    tot = g * G + e_ * EM + s_ * SO + v_ * VI
    rows.append([nm, g, e_, s_, v_, f(tot, 2), f(usable, 1), "Fits" if tot <= usable else "Over by " + f(tot - usable, 2)])
    if tot <= usable: N["plan_ok"].append(nm)
assert [x[5] for x in rows] == ["7.75", "7.50", "9.25", "6.25"], [x[5] for x in rows]
# plan E: lighter plans that fit
T["cap_plans"] = table(["Plan", "Guides", "Emails", "Social posts", "Videos", "Hours needed per week", "Hours available", "Result"], rows)
# fit: what fits in 4.8 h?  1 guide (3.0) + 1 email (1.75) = 4.75
assert G + EM == D("4.75") and G + EM <= usable
assert G + SO == D("4.5") and EM + 2 * SO == D("4.75") and G + EM + SO > usable
T["cap_fit"] = table(["Option", "Hours", "Fits in 4.8?"],
    [["1 guide + 1 email", f(G + EM, 2), "Yes (0.05 left)"], ["1 guide + 1 social post", f(G + SO, 2), "Yes (0.30 left)"], ["1 email + 2 social posts", f(EM + 2 * SO, 2), "Yes (0.05 left)"],
     ["1 guide + 1 email + 1 social post", f(G + EM + SO, 2), "No (over by 1.45)"], ["1 email + 1 video", f(EM + VI, 2), "Yes (0.05 left)"]])
assert G + EM + SO - usable == D("1.45") and usable - (G + EM) == D("0.05") and usable - (G + SO) == D("0.3") and EM + VI == D("4.75")
# batching: setup time saved
sw = D("0.25"); n_posts = 4
sep = n_posts * SO; batch = n_posts * SO - (n_posts - 1) * sw
assert (sep, batch) == (6, D("5.25"))
N.update(batch=f(batch, 2), sep=f(sep, 1), batch_saved=f(sep - batch, 2))
# four-week calendar from plan "1 guide + 1 email" with hours per week
hold_weeks = 4; T["cap_month"] = table(["Week", "Tue", "Thu", "Hours planned", "Reserve (measure, review, log)"],
    [[1, "Guide: delivery times", "", "3.00", "1.2"], [2, "", "Email: delivery-times guide", "1.75", "1.2"], [3, "Guide: personalising a card", "", "3.00", "1.2"], [4, "", "Email: personalising guide", "1.75", "1.2"]])
assert 3 + 1.75 + 3 + 1.75 == 9.5
assert D('19.2') - D('9.5') == D('9.7') and 4 * usable == D('19.2')
# cadence promise check: 13 weeks x 1 piece
N["thirteen_weeks_hours"] = f(13 * (G + EM) / 2 * 1, 2)   # alternating
assert N["thirteen_weeks_hours"] == "30.88"
# missed cadence: planned 26 pieces, published 21
assert f(D(21) * 100 / 26, 1) == "80.8"

# ============ C. Experiments ============
nd = NormalDist(); za = nd.inv_cdf(1 - D("0.05") / 2 if False else 0.975); zb = nd.inv_cdf(0.8)
def n_per_arm(p1, p2):
    p1 = float(p1); p2 = float(p2)
    return math.ceil((za + zb) ** 2 * (p1 * (1 - p1) + p2 * (1 - p2)) / (p1 - p2) ** 2)
def rule16(p1, p2):
    p1 = float(p1); p2 = float(p2); pb = (p1 + p2) / 2
    return math.ceil(16 * pb * (1 - pb) / (p1 - p2) ** 2)
assert abs(za - 1.95996) < 1e-4 and abs(zb - 0.84162) < 1e-4
rows = []; SS = {}
for base_ in (D("0.05"), D("0.10"), D("0.40")):
    for lift in (D("0.10"), D("0.20"), D("0.50")):
        p2 = base_ * (1 + lift); n_ = n_per_arm(base_, p2); SS[(base_, lift)] = n_
        rows.append([pct(base_ * 100, 100, 0), "+" + f(lift * 100) + "%", pct(p2 * 100, 100, 1), f(n_), f(rule16(base_, p2))])
T["exp_ss"] = table(["Baseline rate", "Relative lift to detect", "Target rate", "Visitors needed per version (exact formula)", "Rule of thumb"], rows)
assert SS[(D("0.05"), D("0.20"))] == 8155 and SS[(D("0.40"), D("0.50"))] == 95 and SS[(D("0.05"), D("0.10"))] == 31231, SS
for k, v_ in SS.items():
    assert abs(rule16(k[0], k[0] * (1 + k[1])) - v_) / v_ < 0.10
N.update(ss_5_20=f(SS[(D("0.05"), D("0.20"))]), ss_5_10=f(SS[(D("0.05"), D("0.10"))]), ss_40_50=f(SS[(D("0.40"), D("0.50"))]))
# affordability
cpv = D("0.60"); budget_need = SS[(D("0.05"), D("0.20"))] * 2 * cpv
assert budget_need == D("9786.0"), budget_need
cap = D(150); visitors_afford = cap / cpv
assert visitors_afford == 250
T["exp_afford"] = table(["Item", "Value"], [["Baseline visit-to-enquiry rate", "5%"], ["Lift to detect", "+20% relative (5% to 6%)"], ["Visitors per version", f(SS[(D("0.05"), D("0.20"))])], ["Both versions", f(SS[(D("0.05"), D("0.20"))] * 2)],
    ["Assumed cost per visitor (fictional)", "0.60"], ["Spend needed", f(budget_need)], ["Spend cap", f(cap)], ["Visitors the cap buys", f(visitors_afford)], ["Share of the needed volume", pct(visitors_afford, SS[(D("0.05"), D("0.20"))] * 2, 1)]])
assert pct(250, 16310, 1) == "1.5%"
# A/A simulation
random.seed(2026)
def sim(trials=2000, n=400, p=0.05):
    big = 0; sig = 0
    for _ in range(trials):
        a = sum(1 for _ in range(n) if random.random() < p); b = sum(1 for _ in range(n) if random.random() < p)
        lo_, hi_ = min(a, b), max(a, b)
        if lo_ > 0 and hi_ / lo_ >= 1.2: big += 1
        if lo_ == 0 and hi_ > 0: big += 1
        pp = (a + b) / (2 * n); se = math.sqrt(pp * (1 - pp) * 2 / n) if 0 < pp < 1 else 0
        if se and abs(a - b) / n / se > 1.96: sig += 1
    return big, sig, trials
big, sig, trials = sim()
N.update(sim_big=big, sim_sig=sig, sim_trials=trials, sim_big_pct=pct(big, trials, 1), sim_sig_pct=pct(sig, trials, 1))
assert 0.4 < big / trials < 0.6 and 0.02 < sig / trials < 0.09, (big, sig)
# power check of the sample-size formula by simulation (5 percent vs 6 percent, exact formula n per version)
random.seed(4004)
_n = SS[(D("0.05"), D("0.20"))]; _hits = 0; _T = 600
for _ in range(_T):
    _a = random.binomialvariate(_n, 0.05); _b = random.binomialvariate(_n, 0.06)
    _pp = (_a + _b) / (2 * _n); _se = math.sqrt(_pp * (1 - _pp) * 2 / _n)
    if abs(_a - _b) / _n / _se > 1.96: _hits += 1
N.update(power_hits=_hits, power_trials=_T)
assert 0.74 < _hits / _T < 0.86, _hits
# Fisher exact for the reply test
def fisher(a1, n1, a2, n2):
    k = a1 + a2; tot = n1 + n2
    def pm(x): return math.comb(n1, x) * math.comb(n2, k - x) / math.comb(tot, k)
    p_obs = pm(a1)
    return sum(pm(x) for x in range(max(0, k - n2), min(n1, k) + 1) if pm(x) <= p_obs + 1e-12)
pf = fisher(6, 30, 11, 30)
assert 0.24 < pf < 0.27, pf
assert pct(6, 30, 1) == "20.0%" and pct(11, 30, 1) == "36.7%" and pct(18, 98, 1) == "18.4%"
n_reply = n_per_arm(D("0.184"), D("0.30")); assert n_reply == 211
weeks_reply = math.ceil(2 * n_reply / (98 / 4)); assert weeks_reply == 18, weeks_reply
N.update(fisher=f(pf, 2), fisher_p=f(pf, 2), n_reply=n_reply, weeks_reply=weeks_reply, fisher_in100=round(pf * 100))
assert round(pf * 100) == 25
T["exp_reply"] = table(["Version", "Enquiries", "Quotes accepted", "Rate"], [["Template reply", 30, 6, "20.0%"], ["Same-day call", 30, 11, "36.7%"], ["Difference (points)", "", "", "16.7"]])
assert f(D(11) * 100 / 30 - D(6) * 100 / 30, 1) == "16.7"

# ============ D. Email and messaging ============
start = 400; adds = 35; unsub = D("0.012"); L = [start]; rows = []
for m in range(1, 7):
    un = int((D(L[-1]) * unsub).to_integral_value(rounding=ROUND_HALF_UP)); new = L[-1] + adds - un
    rows.append([m, f(L[-1]), "+" + str(adds), "-" + str(un), f(new)]); L.append(new)
assert L == [400, 430, 460, 489, 518, 547, 575], L
T["em_list"] = table(["Month", "Start", "New", "Unsubscribed (1.2% of start)", "End"], rows)
N["list6"] = f(L[-1])
sends = [("Welcome 1: what to expect", 380, 19, 1), ("Welcome 2: the delivery guide", 372, 22, 0), ("Welcome 3: how orders work", 365, 14, 2), ("Newsletter: personalising guide", 520, 31, 3)]
T["em_sends"] = table(["Send", "Delivered", "Unique clickers", "Click rate (clickers / delivered)", "Unsubscribes", "Unsubscribe rate"],
    [[s[0], s[1], s[2], pct(s[2], s[1], 1), s[3], pct(s[3], s[1], 2)] for s in sends])
assert [pct(s[2], s[1], 1) for s in sends] == ["5.0%", "5.9%", "3.8%", "6.0%"], [pct(s[2], s[1], 1) for s in sends]
assert [pct(s[3], s[1], 2) for s in sends] == ["0.26%", "0.00%", "0.55%", "0.58%"]
inactive, listn = 120, 640; assert pct(inactive, listn, 1) == "18.8%"
N.update(inactive_pct=pct(inactive, listn, 1), after_clean=f(listn - inactive), click_clean=pct(31, 520, 1))
# click rate on active-only list
assert pct(31, 520 - 100, 1) == "7.4%"
# consent log sample row count
T["em_seg"] = table(["Segment", "People", "Share of list"], [["Bought once", 210, pct(210, 640)], ["Bought twice or more", 95, pct(95, 640)], ["Asked about stationery for events", 60, pct(60, 640)], ["Subscribed, never bought", 275, pct(275, 640)]])
assert 210 + 95 + 60 + 275 == 640 and pct(210, 640) == "32.8%" and pct(95, 640) == "14.8%" and pct(60, 640) == "9.4%" and pct(275, 640) == "43.0%"

assert L[-1] - L[0] == 175 and sum(int((D(x) * unsub).to_integral_value(rounding=ROUND_HALF_UP)) for x in L[:-1]) == 35 and f(D(1) * 100 / 380, 2) == '0.26' and f(D(1) * 100 / 520, 2) == '0.19'
# ============ E. Question coverage (audience) ============
QUESTIONS = {"Delivery time and cost": 7, "Personalisation options": 5, "Paper and print quality": 3, "Ordering for an event": 3, "Returns and mistakes": 2}
assert sum(QUESTIONS.values()) == 20
T["aud_q"] = table(["Theme", "Questions", "Share"], [[k, v_, pct(v_, 20, 0)] for k, v_ in QUESTIONS.items()] + [["Total", 20, "100%"]])
assert [pct(v_, 20, 0) for v_ in QUESTIONS.values()] == ["35%", "25%", "15%", "15%", "10%"]
# audience scoring
CR = [("Margin on what they buy", 3), ("Reachable through a channel we can sustain", 3), ("Evidence of their questions", 2), ("Ready to serve now", 2)]
CAND = {"Gift buyers": [3, 4, 5, 5], "Event and wedding planners": [5, 2, 2, 3], "Small-business stationery buyers": [4, 3, 3, 2]}
def score(w):
    return {k: sum(s * x for s, x in zip(v_, w)) for k, v_ in CAND.items()}
w0 = [c[1] for c in CR]; S0 = score(w0)
assert S0 == {"Gift buyers": 3*3+4*3+5*2+5*2, "Event and wedding planners": 15+6+4+6, "Small-business stationery buyers": 12+9+6+4}
assert S0["Gift buyers"] == 41 and S0["Event and wedding planners"] == 31 and S0["Small-business stationery buyers"] == 31
T["aud_score"] = table(["Candidate", "Margin (w 3)", "Reach (w 3)", "Evidence (w 2)", "Ready (w 2)", "Weighted total"],
    [[k] + v_ + [S0[k]] for k, v_ in CAND.items()])
w1 = [5, 3, 2, 2]; S1 = score(w1)
assert S1["Event and wedding planners"] == 25 + 6 + 4 + 6 == 41 and S1["Gift buyers"] == 15 + 12 + 10 + 10 == 47
w2 = [8, 3, 2, 2]; S2 = score(w2)
assert S2["Event and wedding planners"] == 40 + 6 + 4 + 6 == 56 and S2["Gift buyers"] == 24 + 12 + 10 + 10 == 56
N.update(flip_w=8)
T["aud_sens"] = table(["Margin weight", "Gift buyers", "Event planners", "Result"], [[3, S0["Gift buyers"], S0["Event and wedding planners"], "Gift buyers lead by 10"], [5, S1["Gift buyers"], S1["Event and wedding planners"], "Gift buyers lead by 6"], [8, S2["Gift buyers"], S2["Event and wedding planners"], "Tie at 56"]])

# ============ F. Claims audit coverage ============
AUD = [("Guide: delivery times", 9, 9), ("Email: welcome 2", 5, 5), ("Social: new paper stock", 4, 3), ("Guide: personalising", 8, 7), ("Email: newsletter", 6, 6), ("Social: customer card photo", 3, 2)]
tc = sum(x[1] for x in AUD); tr_ = sum(x[2] for x in AUD)
assert (tc, tr_) == (35, 32)
T["gov_audit"] = table(["Piece", "Factual claims found", "In the register", "Not in the register"], [[a[0], a[1], a[2], a[1] - a[2]] for a in AUD] + [["Total", tc, tr_, tc - tr_]])
assert pct(tr_, tc, 1) == "91.4%" and sum(1 for a in AUD if a[1] > a[2]) == 3
N.update(aud_cov=pct(tr_, tc, 1), aud_missing=tc - tr_, aud_total=tc, aud_in=tr_)
# ============ G. Approval lead times ============
TIERS = [("A: routine, claims already in the register", [("Draft and edit", 1), ("Approver check", 1)]),
         ("B: one new factual claim", [("Draft and edit", 1), ("Trace the new claim to a source", 1), ("Approver check", 1), ("Register update", 1)]),
         ("C: testimonial, comparison, or sensitive subject", [("Draft and edit", 1), ("Trace claims", 1), ("Written permission or second reader", 2), ("Approver check", 1), ("Register update", 1), ("Wait for answer from specialist if asked", 3)])]
rows = []; LT = {}
for nm, st in TIERS:
    d_ = sum(x[1] for x in st); LT[nm[0]] = d_; rows.append([nm, "; ".join(f"{a} {b}" for a, b in st), d_])
assert LT == {"A": 2, "B": 4, "C": 9}
N.update(lt_a=LT['A'], lt_b=LT['B'], lt_c=LT['C']); assert 15 - LT['C'] == 6
T["gov_tiers"] = table(["Tier", "Steps (working days)", "Lead time (working days)"], rows)
# ============ H. Drift review ============
POSTS = ["Elevate your stationery this season with cards made for you. Delivery is 3 to 5 working days on stock designs.",
         "Elevate your gifting with a personalised card. We make each one to order. Delivery is quoted at checkout.",
         "Our new recycled-content paper arrives this week. Ask for a swatch and see the texture yourself.",
         "Elevate your wedding table with printed place cards. Request a quote and we reply the same day.",
         "A card that says what you mean: choose a layout, add your words, and we print it. Elevate every thank-you."]
PH = ["elevate", "perfect", "stunning", "game-changing", "unlock"]
cnt = {p: sum(x.lower().count(p) for x in POSTS) for p in PH}; posts_with = {p: sum(1 for x in POSTS if p in x.lower()) for p in PH}
assert cnt["elevate"] == 4 and posts_with["elevate"] == 4 and cnt["perfect"] == 0
T["voice_drift"] = table(["Phrase", "Posts containing it (of 5)", "Total uses"], [[p, posts_with[p], cnt[p]] for p in PH])
# ============ I. Twelve-week cycle ============
W12 = {  # week: (pieces planned, published, visits, enquiries, quotes, accepted)
 1: (0, 0, 400, 20, 8, 3), 2: (0, 0, 420, 22, 9, 3), 3: (2, 2, 380, 18, 7, 2), 4: (2, 2, 410, 21, 8, 4), 5: (2, 2, 450, 25, 10, 4), 6: (2, 1, 440, 24, 9, 5),
 7: (2, 2, 460, 26, 11, 5), 8: (2, 2, 430, 23, 10, 4), 9: (2, 2, 470, 27, 11, 6), 10: (2, 2, 480, 28, 12, 6), 11: (2, 1, 455, 26, 11, 5), 12: (2, 2, 490, 29, 13, 7)}
assert sum(W12[w][1] for w in range(3, 13)) == 18 and sum(W12[w][0] for w in range(3, 13)) == 20
ph = {"Phase 2 (weeks 3 to 6)": range(3, 7), "Phase 3 (weeks 7 to 10)": range(7, 11), "Phase 4 (weeks 11 to 12)": range(11, 13)}
rows = []
for k, ws in ph.items():
    pl = sum(W12[w][0] for w in ws); pu = sum(W12[w][1] for w in ws); rows.append([k, pl, pu, pct(pu, pl, 0)])
assert [x[3] for x in rows] == ["88%", "100%", "75%"], rows
T["cyc_cad"] = table(["Phase", "Pieces planned", "Pieces published", "Share of plan"], rows)
last4 = range(9, 13); first4 = range(1, 5)
vis_l = sum(W12[w][2] for w in last4); enq_l = sum(W12[w][3] for w in last4); q_l = sum(W12[w][4] for w in last4); acc_l = sum(W12[w][5] for w in last4)
assert (vis_l, enq_l, q_l, acc_l) == (1895, 110, 47, 24)
assert (sum(W12[w][2] for w in first4), sum(W12[w][3] for w in first4), sum(W12[w][5] for w in first4)) == (1610, 81, 12)
T["cyc_meas"] = table(["Measure", "Weeks 1 to 4", "Weeks 9 to 12"], [["Visits", "1,610", f(vis_l)], ["Enquiries", 81, enq_l], ["Enquiry rate (total / total)", pct(81, 1610, 2), pct(enq_l, vis_l, 2)], ["Quotes sent", 32, q_l], ["Accepted", 12, acc_l], ["Accepted per week", "3.0", f(D(acc_l) / 4, 1)]])
assert pct(enq_l, vis_l, 2) == "5.80%" and f(D(acc_l) / 4, 1) == "6.0"

rows = []
for w, (pl, pu, vv, ee, qq, aa) in W12.items():
    rows.append([w, pl, pu, f(vv), ee, qq, aa])
T["cyc_weekly"] = table(["Wk", "Planned", "Published", "Visits", "Enquiries", "Quotes sent", "Accepted"], rows)
acc12 = sum(x[5] for x in W12.values()); assert acc12 == 54
cost12 = 120 + 48 * 15; assert cost12 == 840
ret12 = acc12 * contrib - cost12; assert ret12 == 3534 and f(D(cost12) / acc12, 2) == "15.56"
N.update(acc12=acc12, cost12=cost12, ret12=f(ret12), cpa12=f(D(cost12) / acc12, 2), contrib12=f(acc12 * contrib))
assert acc12 * contrib == 4374
T["cyc_econ"] = table(["Line", "Twelve weeks"], [["Email tool (120)", "120"], ["Owner time: 48 hours at 15", "720"], ["Paid promotion", "0"], ["Total marketing cost", "840"], ["Accepted quotes", acc12], ["Contribution at 81 each", "4,374"], ["Contribution minus marketing cost", "3,534"], ["Marketing cost per accepted quote", "15.56"]])
# decision rule set at start: keep if accepted per week in last 4 weeks >= 4.0 AND cadence >= 80% in phases 2-3
ruleK = D(acc_l) / 4 >= 4 and sum(W12[w][1] for w in range(3, 11)) * 100 / sum(W12[w][0] for w in range(3, 11)) >= 80
assert ruleK is True
N.update(cad23=pct(sum(W12[w][1] for w in range(3, 11)), sum(W12[w][0] for w in range(3, 11)), 1))
assert N["cad23"] == "93.8%"
# the test-period check
N.update(cyc_weeks=12)
# ============ J. exercise answers (all computed) ============
X = {}
X["x1a"] = pct(14, 40, 1); X["x1b"] = pct(9, 40, 1)
assert (X["x1a"], X["x1b"]) == ("35.0%", "22.5%") and 14 + 9 == 23 and pct(23, 40, 1) == "57.5%"; X["x1c"] = pct(23, 40, 1)
vs = [100, 400, 500]; es = [10, 20, 20]
wk = [D(e_) * 100 / v_ for e_, v_ in zip(es, vs)]
X["x2avg"] = f(sum(wk) / 3, 2); X["x2pool"] = f(D(sum(es)) * 100 / sum(vs), 2)
assert (X["x2avg"], X["x2pool"]) == ("6.33", "5.00") and [f(w_, 1) for w_ in wk] == ["10.0", "5.0", "4.0"]
c3 = D(120) * D("0.35"); X["x3c"] = f(c3); X["x3n"] = math.ceil(D(330) / c3); X["x3raw"] = f(D(330) / c3, 2)
assert (X["x3c"], X["x3n"], X["x3raw"]) == ("42", 8, "7.86")
X["x4need"] = f(3 * D("1.5") + D("1.75"), 2); X["x4avail"] = f(D(6) * D("0.75"), 2); X["x4over"] = f(3 * D("1.5") + D("1.75") - D(6) * D("0.75"), 2)
assert (X["x4need"], X["x4avail"], X["x4over"]) == ("6.25", "4.50", "1.75")
X["x4a"] = f(2 * D("1.5") + D("1.75"), 2); X["x4b"] = f(D("1.5") + D("1.75"), 2)
assert (X["x4a"], X["x4b"]) == ("4.75", "3.25") and D("4.75") > D("4.5") and D("3.25") <= D("4.5")
X["x5n"] = n_per_arm(D("0.10"), D("0.15")); X["x5cost"] = f(X["x5n"] * 2 * D("0.60"), 2)
assert (X["x5n"], X["x5cost"]) == (683, "819.60")
X["x6n"] = n_per_arm(D("0.30"), D("0.45")); X["x6pf"] = f(fisher(12, 40, 18, 40), 2)
assert pct(12, 40, 1) == "30.0%" and pct(18, 40, 1) == "45.0%" and X["x6n"] == 160 and 0.24 < fisher(12, 40, 18, 40) < 0.26, (X["x6n"], fisher(12, 40, 18, 40))
Lx = [500]
for m in range(3):
    un = int((D(Lx[-1]) * D("0.015")).to_integral_value(rounding=ROUND_HALF_UP)); Lx.append(Lx[-1] + 40 - un)
assert Lx == [500, 532, 564, 596], Lx
X["x7"] = " then ".join(f(x_) for x_ in Lx)
X["x8cov"] = pct(36, 40, 0); assert X["x8cov"] == "90%"
X["x9start"] = 12 - LT["C"]; assert X["x9start"] == 3 and 12 - LT["B"] == 8 and 12 - LT["A"] == 10
X["x10"] = D(2 + 3 + 3 + 2) / 4; assert X["x10"] == D("2.5")
assert pct(3, 5, 0) == "60%"
X["x11rate"] = f(D(2 * 100) / 40, 1)
for k, v_ in X.items(): N[k] = v_
EX = X

if __name__ == "__main__":
    for k, v_ in T.items(): print(f"--- {k}\n{v_}")
    print(N); print(EX); print("ALL ASSERTIONS PASSED")
