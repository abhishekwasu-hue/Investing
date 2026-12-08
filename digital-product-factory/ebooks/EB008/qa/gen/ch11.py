from h import *
SLUG = "ch11-weekly-planning-with-a-capacity-budget.md"

def build():
    # ---- capacity budget (fictional solo designer) ----
    days, hours_day = 5, Dm(8)
    base = days * hours_day
    meetings, admin = Dm("6.0"), Dm("3.0")
    msg = Dm(2) * Dm("0.5") * days          # two 30-minute windows a day
    fixed = meetings + admin + msg
    remaining = base - fixed
    buffer = remaining * Dm("0.20")
    plannable = remaining - buffer
    assert (base, msg, fixed, remaining, buffer, plannable) == (40, 5, 14, 26, Dm("5.2"), Dm("20.8"))
    # ---- calibration from four finished tasks ----
    est = [Dm(2), Dm(4), Dm(3), Dm(6)]; act = [Dm(3), Dm(5), Dm("4.5"), Dm(8)]
    ratio = sum(act) / sum(est)
    assert sum(est) == 15 and sum(act) == Dm("20.5")
    ratio2 = q(ratio, 2); assert ratio2 == Dm("1.37")
    # ---- fit new tasks, in priority order ----
    tasks = [("A. Client proposal", 4), ("B. Website fix", 3), ("C. Invoice batch", 2),
             ("D. Workshop slides", 6), ("E. Market research", 5), ("F. Portfolio update", 3)]
    rows = []; cum = Dm(0); committed = []; raw_total = Dm(0)
    for name, e in tasks:
        adj = q(Dm(e) * ratio2, 1); raw_total += e
        if cum + adj <= plannable:
            cum += adj; committed.append(name); status = "Commit"
        else:
            status = "Defer"
        rows.append([name, e, adj, cum if status == "Commit" else "-", status])
    assert committed == ["A. Client proposal", "B. Website fix", "C. Invoice batch", "D. Workshop slides"]
    assert cum == Dm("20.5") and plannable - cum == Dm("0.3")
    assert [r[2] for r in rows] == [Dm("5.5"), Dm("4.1"), Dm("2.7"), Dm("8.2"), Dm("6.9"), Dm("4.1")]
    adj_all = sum(r[2] for r in rows); assert adj_all == Dm("31.5")
    # what happens if the raw estimates are used
    raw_fit = Dm(0); n_raw = 0
    for _, e in tasks:
        if raw_fit + e <= plannable: raw_fit += e; n_raw += 1
    assert (raw_fit, n_raw) == (20, 5)       # A-E look like they fit
    adj_AE = sum(r[2] for r in rows[:5]); assert adj_AE == Dm("27.4")
    over = adj_AE - plannable; assert over == Dm("6.6")
    over_pct = q(over / plannable * 100, 1); assert over_pct == Dm("31.7")
    t1 = tbl(["Line", "Hours", "How it is worked out"], [
        ["Scheduled working hours", f(base), "5 days x 8 hours"],
        ["Meetings and calls", f(meetings), "From the calendar"],
        ["Admin and finance", f(admin), "Fixed weekly slot"],
        ["Message windows", f(msg), "2 windows x 0.5 hour x 5 days"],
        ["Left after fixed items", f(remaining), f"{f(base)} - {f(fixed)}"],
        ["Buffer (20%)", f(buffer), f"20% of {f(remaining)}"],
        ["**Plannable hours**", f"**{f(plannable)}**", f"{f(remaining)} - {f(buffer)}"]], [5, 2, 5])
    t2 = tbl(["Task", "Estimate (h)", "x 1.37 (h)", "Running total (h)", "Decision"],
             [[r[0], r[1], r[2], r[3], r[4]] for r in rows], [5, 3, 3, 4, 3])
    return f"""# Chapter 11: Weekly Planning with a Capacity Budget

A daily list answers "what next?". A weekly plan answers a harder question: "how much can I honestly promise?" Most plans fail on arithmetic before they fail on discipline. The tasks add up to more hours than the week contains, and the plan hides it. This chapter shows a capacity budget you can build in fifteen minutes, a way to correct your own estimates using your own record, and a rule for deciding what to defer. All numbers are from a fictional example and are worked out in full so you can repeat the method with your own figures.

## Step 1: Count the hours you really have

Start with the scheduled working hours, then subtract what is already fixed. Fixed items are the ones you will do whatever else happens: meetings on the calendar, a weekly admin slot, and your message windows (Chapter 5). What remains is the pool for project work.

Then take a buffer. A buffer is not slack to be spent; it is the allowance for overruns and interruptions that your time audit (Chapter 2) already shows exist. Twenty percent of the remaining pool is a starting value in this chapter, not a rule. Set your own after you have three weeks of data.

### Worked example: a solo designer's week

A fictional solo designer, Kavya, works five days of eight scheduled hours.

{t1}

Her real capacity for project work is {f(plannable)} hours, not 40.

## Step 2: Correct your estimates with your own record

People tend to estimate the task as it would go if nothing went wrong. You can measure your own gap without any theory. For the last few finished tasks, write the estimate and the actual hours, then divide the total actual by the total estimated.

Kavya's last four tasks: estimates {", ".join(str(int(x)) for x in est)} hours (total {int(sum(est))}); actuals {", ".join(str(x) for x in act)} hours (total {sum(act)}). The ratio is {sum(act)} divided by {int(sum(est))}, which is {ratio2} when rounded to two places. Multiply each new estimate by 1.37 before planning.

Four tasks is a very small sample. Treat the ratio as a working figure, update it every month, and do not apply it to a kind of work you have never done before. Use a separate ratio for each kind of task once you have enough records.

## Step 3: Fit the tasks in priority order

List tasks in the order Chapter 4 and Chapter 12 give them. Add each one's corrected hours to a running total. Commit the task if the total stays within the plannable hours; otherwise defer it. Do not skip ahead to a smaller task further down to fill the gap; that quietly reorders your priorities.

{t2}

She commits A to D for {f(cum)} hours, with {f(plannable - cum)} hours spare, and defers E and F to next week's list. This is a decision made in advance, on paper, instead of a failure discovered on Friday.

### What the raw estimates would have said

With the unadjusted estimates the first five tasks total {int(raw_fit)} hours, and {f(plannable)} are available, so task E looks as if it fits. Corrected, tasks A to E need {f(adj_AE)} hours. That is {f(over)} hours more than the plannable total, an overcommitment of {f(over_pct)}% of the week's project capacity. The correction changes the decision, not only the numbers.

## Step 4: Write the Monday plan

Write the plan on one page, in this order:

1. The plannable hours and the corrected total.
2. The committed tasks, each with a day and a focus block (Chapter 5).
3. The deferred tasks, each with the reason, so nobody is surprised.
4. One person (or one note to yourself) who must be told about any deferral that affects a promise.

## Step 5: Friday check

On Friday, write the actual hours beside each estimate. Add them to your estimate record. The record is the only thing that makes next week's ratio better than a guess. If the actual total is within five percent of the plan, leave the buffer alone; if you used the whole buffer and more, raise it by five points next week and write the reason down.

**Prompt (untested in this environment):**

```
{SAFE}
Check the arithmetic of this weekly capacity plan. Scheduled hours: [number]. Fixed items with hours: [list]. Buffer percentage: [number]. Tasks with estimates and my estimate ratio: [list]. Return a table of plannable hours, each task's corrected hours, the running total and a commit or defer label. Show every calculation, and mark any number you cannot reproduce from my input as NOT IN INPUT. Do not add tasks or change my order.
```

Check the table yourself with a calculator. The tool is useful for spotting a missed line, not as the source of the figures.

## Hypothetical example

*A fictional consultant ("Bram Visser") planned 38 hours of project work every week and finished about 26 in his own log. After he built a capacity budget, his plannable hours came to far fewer than 38. He now promises clients at most the plannable number of hours per week and keeps a short deferred list. Numbers belong to the example only.*

## Checklist

- [ ] The plan starts from plannable hours, not from scheduled hours.
- [ ] Estimates are multiplied by a ratio from my own recent tasks.
- [ ] Tasks are committed in priority order until the hours run out.
- [ ] Deferred tasks are written down with a reason.
- [ ] Actual hours are recorded every Friday.

## Common mistakes

- **Using the same ratio for every kind of work.**
- **Filling the gap with a small task further down the list.**
- **Spending the buffer on planned tasks.**
"""
