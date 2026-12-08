from h import *
import datetime as dt
from gen_a import check

def ch22():
    # 1 scoring
    runs, mins, F, R, Dd, S = 12, 30, 2, 4, 3, 4
    tm = runs * mins; assert tm == 360
    V = 3; sc = F + 2*R + 2*Dd + 2*S + V; assert sc == 27
    # 2 map
    st = [(3, 0), (5, 30), (2, 120), (6, 0), (1, 240)]
    touch = sum(a for a, b in st); wait = sum(b for a, b in st); cyc = touch + wait
    assert (touch, wait, cyc) == (17, 390, 407) and round(touch / cyc * 100, 1) == 4.2
    # 3 dedupe
    ids = "A1 A2 A1 A3 A2 A4 A4 A4".split(); u = len(set(ids)); assert (len(ids), u, len(ids) - u) == (8, 4, 4)
    # 4 validate
    recs = [dict(id="Q1", name="Sample P", phone="9000000001", email="p@example.com", date="2026-12-20", qty="10", band="A"),
            dict(id="Q2", name="Sample Q", phone="900000002", email="q@example.com", date="2026-12-21", qty="10", band="B"),
            dict(id="Q3", name="Sample R", phone="9000000003", email="r.example.com", date="2026-12-22", qty="501", band="C"),
            dict(id="Q4", name="  ", phone="9000000004", email="s@example.com", date="2026-12-23", qty="3", band="D"),
            dict(id="Q5", name="Sample T", phone="9000000005", email="t@example.com", date="2026-11-01", qty="500", band="D")]
    res = {r["id"]: check(r) for r in recs}
    assert res == {"Q1": [], "Q2": ["Phone not 10 digits"], "Q3": ["Email shape wrong", "Quantity not 1 to 500"], "Q4": ["Name missing"], "Q5": []}
    # 5 retry
    w = [2 * 3 ** i for i in range(4)]; cw = [min(x, 30) for x in w]
    assert (w, cw, sum(w), sum(cw)) == ([2, 6, 18, 54], [2, 6, 18, 30], 80, 56)
    # 6 alert threshold
    d = [1, 2, 2, 3, 1, 2, 9, 2, 1, 2]
    import statistics
    assert statistics.median(d) == 2 and sum(d) == 25
    a4 = sum(1 for x in d if x > 4); a2 = sum(1 for x in d if x > 2); assert (a4, a2) == (1, 2)
    # 7 cost
    units = 30 * 20 * 3; over = units - 1500; fee = D(900) + D(over) * D("1.20")
    assert (units, over, fee) == (1800, 300, D("1260.00"))
    # 8 weekly
    def wk(exp, runs, s, e, r, f):
        assert s + e + r + f == runs
        return round(e / runs * 100, 1), round(f / runs * 100, 2), exp - runs
    w1 = wk(80, 80, 70, 6, 3, 1); w2 = wk(80, 75, 60, 12, 1, 2)
    assert w1 == (7.5, 1.25, 0) and w2 == (16.0, 2.67, 5)
    # 9 bound
    b = 1 - 0.05 ** (1 / 40); assert f"{b*100:.1f}" == "7.2" and 300 / 40 == 7.5
    # 10 break-even minutes
    bem = 2000 / 200 / 5; assert bem == 2.0
    return f"""# Chapter 22: Exercises with Answer Keys

Work each exercise on paper first, then check against the key. All data is invented. Every answer was computed by a script, and the working is shown so you can find where a difference comes from. Exercises 11 and 12 ask for judgement and have a model answer rather than one number.

## The exercises

**1. Score a process (Chapter 11).** A monthly stock-count sheet is done 12 times a month and takes 30 minutes each time. F = 2, R = 4, D = 3, S = 4. Use the book's weights (F x 1, R x 2, D x 2, S x 2, V x 1), the value bands of Chapter 11 and the 33-point line. What is the verdict?

**2. Map totals (Chapter 12).** A process has five steps with touch and wait-before times in minutes: (3, 0), (5, 30), (2, 120), (6, 0), (1, 240). Find total touch time, total waiting, cycle time and the touch share of the cycle.

**3. Duplicates (Chapter 13).** Eight requests arrive with these IDs: A1, A2, A1, A3, A2, A4, A4, A4. How many rows should be created and how many duplicates logged?

**4. Validation (Chapter 14).** Using the form rules of Chapter 14, give the rule results for these records. Q1: phone 9000000001, email p@example.com, date 2026-12-20, quantity 10, band A. Q2: phone 900000002 (nine digits), otherwise valid. Q3: email r.example.com, quantity 501. Q4: name is two spaces. Q5: date 2026-11-01, quantity 500, band D, otherwise valid.

**5. Retries (Chapter 15).** Base wait 2 minutes, multiplied by 3 after each failure, cap 30 minutes, four attempts. Give each wait and the total, with and without the cap.

**6. Alerts (Chapter 15).** Ten days of exception counts: 1, 2, 2, 3, 1, 2, 9, 2, 1, 2. How many days would alert at "more than 4", and at "more than 2"? Which would you choose, and what would you check next?

**7. Running cost (Chapter 20).** 30 runs a day, 20 days a month, 3 billable steps per run. Plan: 1,500 units included, base price Rs 900, overage Rs 1.20 a unit. Find units, units above, overage and monthly cost.

**8. Weekly check (Chapter 19).** Week A expected 80 runs; logged 80: 70 success, 6 exception, 3 retried, 1 failed. Week B expected 80; logged 75: 60 success, 12 exception, 1 retried, 2 failed. Limits: exceptions 10%, failures 2%, no missing runs. Do the row check, rates and flags.

**9. A clean test (Chapter 16).** An AI step got all 40 of 40 test cases right. What does the 95% upper-bound calculation say about the true error rate, and what does the "3 / n" shortcut say?

**10. Break-even minutes (Chapter 20).** Fixed monthly cost Rs 2,000, 200 runs a month, staff time valued at Rs 300 an hour. How many net minutes must be saved per run to break even?

**11. Judgement (Chapters 13 and 15).** After a temporary outage, a flow was set to retry. Customers then received two confirmation emails each. What was missing from the design, and what is the fix?

**12. Judgement (Chapter 17).** A helper posts a screenshot of an error to a group chat. You notice that it shows part of a key. List your first three actions in order.

## Answer key

**1.** Minutes a month: 12 x 30 = {tm}, value band 3 (180 to 479). Score: 2 + 4x2 + 3x2 + 4x2 + 3 = 2 + 8 + 6 + 8 + 3 = **{sc}**. S is 4 (not 2 or less) and R and D are 3 or more, so no gate stops it, but {sc} is under 33: **Later**.

**2.** Touch: 3 + 5 + 2 + 6 + 1 = **{touch}** minutes. Waiting: 0 + 30 + 120 + 0 + 240 = **{wait}** minutes. Cycle: {touch} + {wait} = **{cyc}** minutes. Touch share: {touch} / {cyc} = **{touch / cyc * 100:.1f}%**. The work waits about 96% of the time.

**3.** Distinct IDs: A1, A2, A3, A4 = 4 rows created. Duplicates: 8 - 4 = **4** logged (second A1, second A2, second and third A4).

**4.** Q1: no failures, accepted. Q2: phone is not 10 digits. Q3: email shape wrong; quantity not 1 to 500 (two results). Q4: name missing, because trimmed it is empty. Q5: no failures: the date is the first day of the window and 500 is the upper limit of the quantity rule, both included. Accepted: Q1 and Q5; to the exception queue: Q2, Q3, Q4.

**5.** Without the cap: 2, 6, 18, 54 minutes, total 2 + 6 + 18 + 54 = **{sum(w)}**. With the cap of 30: 2, 6, 18, 30, total **{sum(cw)}**. The fourth wait is limited from 54 to 30.

**6.** At "more than 4": **{a4}** day (the count of 9). At "more than 2": **{a2}** days (the 3 and the 9). The median is 2 and the total 25. The higher threshold fires only for the unusual day; the lower fires on an ordinary 3 as well. Choose "more than 4" provisionally and check the history for what a count of 5 to 8 would mean. Ten days is a short history: review after a month.

**7.** Units: 30 x 20 x 3 = **{units:,}**. Above included: 1,800 - 1,500 = **{over}**. Overage: 300 x 1.20 = Rs 360.00. Monthly cost: Rs 900 + Rs 360 = **Rs {fee:,.2f}**.

**8.** Week A: 70 + 6 + 3 + 1 = 80, row check OK. Exception rate 6 / 80 = **7.5%**; failure rate 1 / 80 = **1.25%**; none missing. No flags. Week B: 60 + 12 + 1 + 2 = 75, row check OK. Exception rate 12 / 75 = **16.0%**; failure rate 2 / 75 = **2.7%**; 80 - 75 = **5** runs missing. Flags: exceptions, failures, missing runs. If week B follows a flagged week, it is a change request under the two-week rule.

**9.** 1 - 0.05^(1/40) = **{b*100:.1f}%**. The shortcut gives 3 / 40 = **7.5%**. The statement is not "the step is 100% right". It is "if the 40 cases were independent and representative, 40 clean cases are still consistent with a true error rate of up to about 7%". That is why an approval point stays.

**10.** Fixed cost per run: Rs 2,000 / 200 = Rs 10. Value of a minute: Rs 300 / 60 = Rs 5. Break-even: 10 / 5 = **{bem:.0f} minutes** net per run. Below two net minutes, time alone does not cover the fixed cost.

**11.** The retry repeated a step with a side effect (sending) with no key and no "already sent" check, so a first attempt that had in fact worked was sent again. Fix: write the key and a "confirmation sent" status in the record and check them before sending (Chapter 13), test case 4 with a forced retry, and enable retries only on steps where a repeat is safe.

**12.** (1) Replace the key in the service that issued it, then update the stored connection, so the exposed one no longer works. (2) Delete the screenshot where you can and ask the group who saw it. (3) Check the service's own activity view for use you do not recognise, and write the date, what happened and what was changed in the incident log. Investigation follows replacement, not the other way round. If personal data may have been exposed, take advice from a qualified person; this book does not tell you which duties apply.
"""

def apC():
    return """# Appendix C: Templates You Can Copy

Plain templates for the routines in this book. C1 and C8 are forms to copy; C2 to C7 list the columns of a sheet to set up, one row per item. They hold no example figures or recommendations, and none is a tested workbook. Record the date and initials on every use.

## C1. Design card

| Field | Entry |
|---|---|
| Name and purpose | |
| Owner and a second person | |
| Trigger and how fast it reacts (source and date read) | |
| Steps, each: when [condition], [action] using [data], record [result] in [log] | |
| Data map location | |
| AI step: task, fixed output, validation, approval point | |
| Human approval points | |
| Errors: exception, retry (count, waits, total), alert (who, one-line text) | |
| Expected runs and limits (exception rate, failure rate, oldest exception) | |
| Switch-off step (first switch; tested on) | |
| Version, last review date | |

## C2. Test plan

One row per test. Columns, in order:

| Column | What goes in it |
|---|---|
| Test | An ID such as T1 |
| Std case | Which of the eight standard cases it extends |
| What is tried | The synthetic input, with exact values |
| Expected | Written before Run 1 |
| Run 1, Run 2 | PASS or FAIL for each run |
| Evidence | A screenshot name, log line or row export |
| Date, initials | Who ran it and when |

## C3. Defect log

One row per failed test. Columns: ID; found by (test ID); what happened; cause; fix; date re-tested and result of the whole plan.

## C4. Change log

One row per change, written before the change. Columns: number; date; change and reason; version before and after; test result; approved by (name and date); outcome (done, rolled back, withdrawn).

## C5. Run log

One row per run. Columns: run number; date and time; automation and version; record ID (never a name); outcome (success, exception, retried, failed or duplicate); step that failed; message. The outcome counts must add up to the number of rows.

## C6. Connection register

One row per connection. Columns: ID; connection; access level granted; owner (role); last used; days idle at the review date; decision (keep, narrow, remove) with its date.

## C7. Weekly review line

One line per automation per week. Columns: week; runs expected; runs logged; outcomes as success / exception / retried / failed; row check (OK or does not add up); exception rate; failure rate; oldest open exception in days; flags; decision; initials.

## C8. Incident note

| Item | Entry |
|---|---|
| What happened, in one sentence | |
| First failed run and time | |
| Time found, and by what | |
| Items affected (list of identifiers) | |
| Switch used and time | |
| Fix and version | |
| Clean-up done, by whom, checked by | |
| One change to the design card | |
"""
