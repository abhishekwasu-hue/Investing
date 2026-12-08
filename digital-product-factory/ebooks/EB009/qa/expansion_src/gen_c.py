from h import *
import datetime as dt, math

# ---------------------------------------------------------------- Chapter 19
def ch19():
    # week: expected, runs, success, exception, retried, failed
    intake = [(1, 60, 60, 52, 5, 2, 1), (2, 60, 58, 50, 4, 3, 1), (3, 60, 60, 41, 14, 3, 2), (4, 60, 60, 51, 6, 2, 1)]
    remind = [(1, 40, 40, 38, 2, 0, 0), (2, 40, 40, 37, 3, 0, 0), (3, 40, 40, 38, 1, 1, 0), (4, 40, 40, 39, 1, 0, 0)]
    EX_LIM, FA_LIM = 10.0, 2.0   # percent limits written on the design card
    def rows(data):
        out = []
        for wk, exp, runs, s, e, r, f in data:
            assert s + e + r + f == runs, (wk, runs)
            exr = e / runs * 100; far = f / runs * 100; miss = exp - runs
            flags = []
            if exr > EX_LIM: flags.append("exceptions")
            if far > FA_LIM: flags.append("failures")
            if miss: flags.append(f"{miss} runs missing")
            out.append((wk, f"{runs} / {exp}", f"{s} / {e} / {r} / {f}", f"{exr:.1f}%", f"{far:.1f}%", "; ".join(flags) or "none"))
        return out
    ri = rows(intake); rr = rows(remind)
    assert [x[3] for x in ri] == ["8.3%", "6.9%", "23.3%", "10.0%"]
    assert [x[4] for x in ri] == ["1.7%", "1.7%", "3.3%", "1.7%"]
    assert [x[5] for x in ri] == ["none", "2 runs missing", "exceptions; failures", "none"]
    assert [x[5] for x in rr] == ["none"] * 4
    hdr = ["Week", "Runs logged / expected", "Success / exception / retried / failed", "Exception rate", "Failure rate", "Flags"]
    al = ["r"] * 5 + ["l"]
    t_i = tbl(hdr, ri, al); t_r = tbl(hdr, rr, al)
    tot_runs = sum(x[2] for x in intake); tot_e = sum(x[4] for x in intake); tot_f = sum(x[6] for x in intake)
    assert (tot_runs, tot_e, tot_f) == (238, 29, 5)
    agg_e = tot_e / tot_runs * 100
    assert round(agg_e, 1) == 12.2
    # excluding week 3
    ex3_runs = tot_runs - 60; ex3_e = tot_e - 14
    assert (ex3_runs, ex3_e) == (178, 15) and round(ex3_e / ex3_runs * 100, 1) == 8.4
    # oldest exception age
    review_day = dt.date(2026, 11, 30)
    exc = [("X-41", "2026-11-12"), ("X-47", "2026-11-18"), ("X-52", "2026-11-25")]
    ages = [(i, d, (review_day - dt.date.fromisoformat(d)).days) for i, d in exc]
    assert [a[2] for a in ages] == [18, 12, 5]
    t_age = tbl(["Exception", "Raised", "Age on 30 Nov (days)"], ages, ["l", "l", "r"])
    return f"""# Chapter 19: Monitoring and the Weekly Review

An automation that nobody looks at is a risk with a delay on it. Chapter 7 asked for a weekly check; this chapter turns it into a 20-minute routine with fixed numbers to read, limits to compare them with, and a rule for what happens when a limit is crossed. The logs, limits and figures are invented.

## The few numbers worth reading

Resist a dashboard of twenty charts. Per automation, per week, read these:

| Number | How it is found | Why it matters |
|---|---|---|
| Runs expected | From the design card (schedule, or the typical weekly volume) | The yardstick for missing runs |
| Runs logged | Count of log lines | A shortfall may mean a silent failure |
| Outcomes | Counts of success, exception, retried, failed | They must add up to the runs logged |
| Exception rate | Exceptions / runs logged | Rising means the data or a rule has changed |
| Failure rate | Failed / runs logged | Failures are where alerts and fixes start |
| Oldest open exception | Age in days of the oldest unresolved item | The real backlog, not the average |
| Cost units | Runs x billable steps | Compare with the plan (Chapter 20) |

Write a **limit** for each rate on the design card, with its reason, before you see the numbers: for the example below, exception rate 10% or less, failure rate 2% or less, no missing runs. The limits are examples. Set your own from what the process can tolerate, not from what the first month's figures happen to be.

## Four weeks of an invented log

The intake automation expects 60 runs a week. The outcome column reads success / exception / retried / failed. The row check from Appendix A comes first: for each week, success + exception + retried + failed must equal the runs logged. It does in every row (for week 1, 52 + 5 + 2 + 1 = 60).

{t_i}
Reading it: week 2 logged 58 runs against 60 expected, so 2 are missing. The log does not say why, so the review writes it as a question for the owner, and the owner finds that the form was offline for one afternoon. Week 3 is the real signal: the exception rate jumped to 23.3% (14 of 60) and failures to 3.3% (2 of 60), both over their limits. The review looks at the exception reasons, not the total. In this example a supplier file format had changed that week; the data map was updated through the change routine in Chapter 9 and week 4 returned to 10.0% (6 of 60), which is on the limit rather than under it, so it is watched, not ignored.

A second automation, the reminder draft, expects 40 runs a week:

{t_r}
It shows no flags in any week. The review still writes one line for it, because "no flags" is itself a recorded result.

**Do not read only the total.** Across the four weeks the intake automation had {tot_e} exceptions in {tot_runs} runs, an exception rate of {agg_e:.1f}%, above the 10% limit. Take out the unusual week 3 and the other three weeks give {ex3_e} in {ex3_runs} runs, {ex3_e / ex3_runs * 100:.1f}%, within the limit. Both numbers are true, and neither is the answer by itself. The aggregate says the month was not clean; the weekly view says why. Keep the weekly rows, and say which weeks you removed when you quote a rate.

## The oldest open exception

An average backlog hides an item that has waited three weeks. List each open exception with the date it was raised and its age on review day:

{t_age}
Eighteen days is the number the owner acts on: the oldest item shows whether the queue is being worked. Write a service rule on the card, for example "no exception older than 5 working days", and treat anything above it as a review item.

## The 20-minute routine

| Minutes | Step |
|---|---|
| 0 to 3 | Open each automation's log for the week; count lines by outcome; check that outcomes add up to the count |
| 3 to 6 | Compare runs logged with runs expected; list missing runs |
| 6 to 10 | Compute the two rates; compare with the limits; mark flags |
| 10 to 14 | Read the oldest open exception and clear or reassign any beyond the service rule |
| 14 to 17 | Read three failed or exception lines in full; note the reasons |
| 17 to 20 | Write the weekly line: date, initials, flags, decision (nothing / investigate / raise a change request) |

Over four weeks that is 80 minutes, against the 3-minute cost of reading a single failed run after the fact. It is also the only routine that shows the silent failure.

**The two-week rule.** A flag in one week is a question. The same flag in two consecutive weeks is a change request (Chapter 9): either the process changed, or the rule did not fit it, or the automation is wrong. A flag that is "explained" three weeks in a row is a defect with a habit.

## Prompt: compute the weekly rates from a count table

**Prompt (untested in this environment):**

```
Input safety: use synthetic or redacted text only. Do not paste names, contact details or account numbers.
Below is a table of weekly counts per automation (expected runs, runs logged, success, exception, retried, failed) and my limits. For each row, check that success + exception + retried + failed equals runs logged and show the arithmetic. Compute the exception rate and failure rate as percentages to one decimal place. Return a table with columns: automation, week, row check (OK or DOES NOT ADD UP), exception rate, failure rate, runs missing, and flags against my limits. Mark any missing number as MISSING and do not estimate it. Limits: [paste] Counts: [paste]
```

## Hypothetical example

*A hypothetical equipment-hire shop ("Gear Shed", a fictional name) found at its weekly check that its reminder automation had logged zero runs for four days. Nothing had failed: a scheduled trigger had been paused during a change and never resumed. The expected-runs line on the design card caught it. The change routine gained a closing step, "confirm the trigger is on and the next run is scheduled", and the weekly check kept its comparison of runs expected with runs logged.*

## Checklist

- [ ] Each automation has expected runs and limits written on its card.
- [ ] The row check (outcomes add up to runs) is done before any rate is read.
- [ ] The oldest open exception and its age are recorded.
- [ ] The weekly line has a date, initials, flags and a decision.
- [ ] A flag in two consecutive weeks becomes a change request.

## Common mistakes

- **Reading only the monthly total.**
- **Leaving limits unwritten, so every number looks acceptable.**
- **Explaining the same flag away week after week.**
"""

# ---------------------------------------------------------------- Chapter 20
def ch20():
    inc, price, over, hour = 2000, 1500, D("0.80"), 300
    days, steps = 22, 4
    def cost(per_day):
        runs = per_day * days; units = runs * steps
        extra = max(0, units - inc); fee = D(price) + D(extra) * over
        return runs, units, extra, fee
    vols = [20, 40, 60, 120]
    rows = []; res = {}
    for v in vols:
        runs, units, extra, fee = cost(v); res[v] = (runs, units, extra, fee)
        rows.append((v, f"{runs:,}", f"{units:,}", f"{extra:,}", rs(D(extra) * over, 2), rs(fee, 2)))
    assert res[20] == (440, 1760, 0, D(1500)) and res[40][1:] == (3520, 1520, D("2716.00"))
    assert res[60][1:] == (5280, 3280, D("4124.00")) and res[120][1:] == (10560, 8560, D("8348.00"))
    t_cost = tbl(["Runs per day", "Runs a month", "Units (runs x 4)", "Units above 2,000", "Overage at Rs 0.80", "Monthly platform cost"], rows, ["r"] * 6)
    # benefit
    net_min = 6; value_run = net_min / 60 * hour
    assert value_run == 30.0
    maint_h, review_h = 2, D("1.5"); fixed_labour = (D(maint_h) + review_h) * hour
    assert fixed_labour == D(1050)
    build_h = 12; build_cost = build_h * hour
    assert build_cost == 3600
    fixed = D(price) + fixed_labour   # platform base plus labour for upkeep
    assert fixed == D(2550)
    runs20 = res[20][0]; benefit20 = D(runs20) * D(str(value_run)); assert benefit20 == D(13200)
    net20 = benefit20 - fixed; assert net20 == D(10650)
    payback = D(build_cost) / net20; assert round(payback, 2) == D("0.34")
    be_runs = fixed / D(str(value_run)); assert be_runs == D(85)
    be_min = fixed / D(runs20) / D(hour) * 60; assert round(be_min, 2) == D("1.16")
    sens = []
    for m in (1, 2, 3, 6):
        ben = D(runs20) * D(m) / 60 * hour; net = ben - fixed
        sens.append((m, rs(ben, 2), rs(fixed, 2), rs(net, 2)))
    assert [s[3] for s in sens] == ["Rs -350.00", "Rs 1,850.00", "Rs 4,050.00", "Rs 10,650.00"], [s[3] for s in sens]
    t_sens = tbl(["Net minutes saved per run", "Value of time saved", "Platform base plus upkeep", "Net per month"], sens, ["r", "r", "r", "r"])
    # 60/day
    runs60 = res[60][0]; ben60 = D(runs60) * D(30); fee60 = res[60][3]
    net60 = ben60 - fee60 - fixed_labour
    assert (ben60, net60) == (D(39600), D(39600) - D("4124.00") - D(1050)) and net60 == D("34426.00")
    return f"""# Chapter 20: Cost, Time Saved and Payback

Chapter 8 gave the running-cost formula. This chapter sets it beside the value of the time saved, so that you can answer "is this worth doing, and at what volume does it stop being worth it?" with arithmetic. **Every rate, price and plan term below is an invented example.** None is a statement about any platform. Take the real billing unit, the included amount and the overage rule from your platform's current price page on the day you decide, and write the date beside them.

## Step 1: running cost from volume

Monthly units = runs a month x billable steps per run. Cost = base price + overage on units above the included amount. The example plan: base Rs {price:,} a month, 2,000 units included, Rs 0.80 for each unit above. The example automation has 4 billable steps per run and runs 22 days a month.

{t_cost}
Check the 40-a-day row: 40 x 22 = 880 runs; 880 x 4 = 3,520 units; 3,520 - 2,000 = 1,520 above; 1,520 x 0.80 = Rs 1,216.00; plus the base Rs 1,500 gives Rs 2,716.00. At 20 runs a day the volume is inside the included units, so the cost is flat at the base price. Doubling the volume from 20 to 40 runs a day adds Rs 1,216 to the bill (Rs 1,500 to Rs 2,716), because the overage starts. Whether your tool's cost is flat, tiered or per use is the first thing to read.

## Step 2: the value of time saved

Use measured minutes (Chapter 12). The example: a person spent 7 minutes per case; after the automation the person spends 1 minute reading and approving. Net saving per run is 6 minutes, **after** the checking time, because checking is part of the new process. At an example staff cost of Rs {hour} an hour, one run is worth 6 / 60 x {hour} = Rs {value_run:.0f}.

At 20 runs a day (440 a month) the monthly value is 440 x Rs 30 = Rs {benefit20:,.0f} (44 hours). Costs that do not change with volume are the base price Rs {price:,}, upkeep of 2 hours for maintenance and fixes plus 1.5 hours for the weekly reviews of Chapter 19 (3.5 hours x Rs {hour} = Rs {fixed_labour:,.0f}). That makes Rs {fixed:,.0f} in fixed monthly costs. Net per month: Rs {benefit20:,.0f} - Rs {fixed:,.0f} = **Rs {net20:,.0f}**.

The one-off build and test took 12 hours, 12 x Rs {hour} = Rs {build_cost:,}. Payback is Rs {build_cost:,} / Rs {net20:,.0f} = {payback:.2f} months, about ten days. The break-even volume, where the value of the time saved equals the fixed costs, is Rs {fixed:,.0f} / Rs 30 = {be_runs:.0f} runs a month. The example automation at 440 runs is well above that.

## Step 3: the sensitivity that matters most

The estimate of minutes saved is the weakest number. Change only it:

{t_sens}
At 1 minute saved per run the net is negative: 440 x 1 / 60 x {hour} = Rs 2,200, less Rs 2,550 is Rs -350. At 2 minutes it is positive but thin. The break-even is {be_min:.2f} minutes per run: Rs {fixed:,.0f} / 440 runs / Rs {hour} x 60. The conclusion for an owner is not "automate" or "do not": it is "measure the minutes saved, because the decision depends on them". An automation whose only benefit is under about 1.2 minutes per run, at this volume and these costs, does not pay for itself in time alone. It may still be worth it for the errors it prevents or the speed it adds, in which case say so in the decision log, with the reason, and do not count the same benefit as both money and time.

## Step 4: when volume grows

At 60 runs a day (1,320 runs a month) the value is 1,320 x Rs 30 = Rs {ben60:,.0f}. The platform cost from the table is Rs {fee60:,.2f}, and upkeep labour Rs {fixed_labour:,.0f}, so the net is Rs {ben60:,.0f} - Rs {fee60:,.2f} - Rs {fixed_labour:,.0f} = Rs {net60:,.2f}. Growth helps because the marginal cost of a run (4 units x Rs 0.80 = Rs 3.20 above the included amount) is far below its value (Rs 30). The caution runs the other way: more volume means more failures to review, so re-read the weekly log (Chapter 19) when volume rises, and re-check the plan terms.

## What this arithmetic leaves out

- **Value that is not time:** fewer errors, faster replies, better records. Count them separately and say how you estimated them.
- **Hidden costs:** the time to fix a bad run, time spent when a platform changes, a second tool for logs, and AI-step charges (add them as a separate line if your tool bills AI steps separately).
- **Staff cost rate:** an hour of an owner's time is not always worth the same as an hour of a part-time helper's. Choose one stated rate and keep it.
- **Price changes:** platform plans, units and prices change. Recompute with the current page whenever the plan or the volume changes, and at every quarterly review (Chapter 10).

## Prompt: compute a cost and payback table

**Prompt (untested in this environment):**

```
Input safety: use synthetic or redacted text only. Do not paste names, contact details or account numbers.
Using only the figures below, compute: runs a month, units a month (runs x billable steps), units above the included amount, overage cost, monthly platform cost, value of time saved (net minutes per run / 60 x hourly cost x runs), fixed upkeep cost, net per month, payback in months for the build cost, and the break-even number of runs a month. Show the arithmetic for every line and return a table with columns: item, working, result. Mark any missing figure as MISSING and do not estimate it. Runs per day: [number]. Days per month: [number]. Billable steps per run: [number]. Included units: [number]. Base price: [amount]. Overage per unit: [amount]. Net minutes saved per run: [number]. Hourly cost: [amount]. Upkeep hours a month: [number]. Build hours: [number].
```

## Hypothetical example

*A hypothetical repair-parts seller ("Axle Row", a fictional name) estimated that its stock-alert automation would save 8 minutes a run. In the first month of measured data the saving was 1 minute, because staff re-checked every alert by hand. The owner did not switch it off: she wrote in the decision log that the net was negative, set a target of reducing hand-checks to a sample, and set a review in six weeks. At the review, the sample check was in place and the measured saving was 4 minutes.*

## Checklist

- [ ] The billing unit, included amount and overage are read from the current price page and dated.
- [ ] Monthly units are calculated at today's volume and at double.
- [ ] Minutes saved are measured, net of checking time.
- [ ] Break-even runs and break-even minutes per run are written down.
- [ ] Non-time benefits are listed separately with their basis.

## Common mistakes

- **Counting gross minutes saved, with no allowance for checking.**
- **Assuming cost scales in a straight line.**
- **Using last year's price page.**
"""

# ---------------------------------------------------------------- Chapter 21
def ch21():
    A = dict(runs=240, steps=5, manual=4, name="Enquiry intake")
    B = dict(runs=60, steps=6, manual=6, name="Overdue-invoice reminder (draft)")
    C = dict(runs=440, steps=7, manual=2, name="Document filing with an AI label")
    Dd = dict(runs=180, steps=4, manual=3, name="Booking confirmation")
    ds = [A, B, C, Dd]
    for d in ds:
        d["units"] = d["runs"] * d["steps"]; d["minutes"] = d["runs"] * d["manual"]
    assert [d["units"] for d in ds] == [1200, 360, 3080, 720]
    assert [d["minutes"] for d in ds] == [960, 360, 880, 540]
    tot_units = sum(d["units"] for d in ds); tot_min = sum(d["minutes"] for d in ds)
    assert (tot_units, tot_min) == (5360, 2740)
    over = tot_units - 2000; assert over == 3360
    fee = D(1500) + D(over) * D("0.80"); assert fee == D("4188.00")
    t_port = tbl(["Automation", "Runs a month", "Billable steps", "Units a month", "Manual minutes it replaces"],
                 [(d["name"], d["runs"], d["steps"], f"{d['units']:,}", d["minutes"]) for d in ds] + [("**Total**", "", "", f"{tot_units:,}", f"{tot_min:,}")],
                 ["l", "r", "r", "r", "r"])
    return f"""# Chapter 21: Four Worked Designs

This chapter puts the earlier chapters to work on four invented automations, each shown as a condensed design card. They are templates for thinking, not instructions for any tool: no screen, menu or setting is described, and none of the four was built or run live for this book. The businesses are fictional, and the volumes tie to the scores in Chapter 11. Use them to check that your own cards say as much.

## Design 1: Enquiry intake

| Field | Entry |
|---|---|
| Purpose | Put each website enquiry in the enquiry sheet and tell the owner, so none is lost or copied by hand |
| Trigger | A new form submission (event trigger); measured delay recorded at test |
| Steps | 1. Look up the request ID; if it exists, log "duplicate" and stop. 2. Apply the rules of Chapter 14; failures go to the exception queue with reasons. 3. Add the row with status NEW. 4. Notify the owner. 5. Write the log line |
| AI step | None |
| Approval | The owner marks each row "fits" or "does not fit"; the automation never replies |
| Errors | Bad data: exception queue. Service down: retry 5 times over about 25 minutes, then alert. Lost permission: alert at once |
| Switch-off | Pause the trigger; confirm no run starts |
| Expected runs | About 240 a month, 60 a week; limits 10% exceptions, 2% failures |
| Test cases | 16 (Chapter 16), whole plan re-run after any change |

## Design 2: Overdue-invoice reminder, as a draft

| Field | Entry |
|---|---|
| Purpose | Prepare a polite reminder for each invoice that is 7 or more days overdue, for a person to send |
| Trigger | A schedule, each morning |
| Steps | 1. Read the invoice sheet. 2. Select rows with status UNPAID and days overdue of 7 or more. 3. Skip any row marked DISPUTED or PAID. 4. Fill the reminder template from the row (invoice number, amount, due date). 5. Place the draft in the approval list. 6. Log each draft |
| AI step | None: the template is fixed. Chapter 11 scores the reminder as Later, so this draft-only design is a way to start small |
| Approval | A person reads each draft next to the sheet row and sends it |
| Errors | Missing due date or amount: exception queue. No draft is made from incomplete data |
| Switch-off | Turn the schedule off; delete nothing already in the approval list |
| Expected runs | About 60 a month; two checks each week on a sample of 5 drafts |
| Risk | A reminder to a customer who has paid: the "approval" step and a "PAID" status check exist for this |

## Design 3: Document filing with an AI label

| Field | Entry |
|---|---|
| Purpose | Name and file each scanned document into the right folder by type |
| Trigger | A new file in an inbox folder |
| Steps | 1. Look up the file name; skip if already filed. 2. AI step: choose one label from a fixed list of 6 types, or UNCLEAR. 3. Validate: label is on the list. 4. If valid and not UNCLEAR, rename and move to the folder; else place in the review folder. 5. Log the file ID, label and outcome |
| AI step | One bounded task, fixed output, tested on at least 40 synthetic or redacted examples (Chapter 16); no document containing confidential personal data is sent to an AI service until the owner has read that service's terms |
| Approval | A person checks one in ten filings each week and every UNCLEAR |
| Errors | Invalid label: review folder. AI step fails: retry twice, then review folder |
| Switch-off | Move the inbox trigger off, or disconnect the AI connection |
| Expected runs | About 440 a month; limits 10% review, 2% failures |
| Note | The step is the highest-volume of the four and the only AI step: it dominates the running cost |

## Design 4: Booking confirmation

| Field | Entry |
|---|---|
| Purpose | Send a standard confirmation when a booking is accepted |
| Trigger | A booking row changes to status ACCEPTED (not for other edits) |
| Steps | 1. Check the "confirmation sent" column; stop if filled. 2. Check required fields (date, service, contact). 3. Send the confirmation from the template. 4. Write "sent" and the time in the row. 5. Log |
| AI step | None |
| Approval | None for the standard message; a person handles any booking above the size on the card |
| Errors | Missing contact: exception queue. Send fails: retry, then alert. The "sent" column prevents a second confirmation if the run repeats |
| Switch-off | Set the manual-mode flag; the first step then stops every run |
| Expected runs | About 180 a month |
| Test cases | The eight standard cases plus a case for an edit to an old row |

## The four together

Counting units as in Chapter 20 (runs x billable steps):

{t_port}
The four automations run {tot_units:,} units a month against the example plan's 2,000 included: {tot_units:,} - 2,000 = {over:,} units above, which at Rs 0.80 is Rs {D(over) * D('0.80'):,.2f}; plus the Rs 1,500 base price makes Rs {fee:,.2f}. Document filing alone is 3,080 units, more than the included amount. Two lessons follow. First, a portfolio's cost cannot be read from one automation. Second, the most "valuable" automation by minutes (enquiry intake, 960 manual minutes) and the most expensive by units (document filing) are different automations: look at both columns.

The manual minutes total {tot_min:,} a month, about {tot_min / 60:.1f} hours of work these four would replace before subtracting checking time. That figure is a ceiling, not a forecast.

## Prompt: compare a card against this model

**Prompt (untested in this environment):**

```
Input safety: use synthetic or redacted text only. Do not paste names, contact details, account numbers or passwords.
Below is my design card. Compare it with these fields: purpose, trigger, steps with conditions, AI step, approval, errors and retries, switch-off, expected runs and limits, test cases. For each field return one of PRESENT, VAGUE or MISSING and quote the words you used to decide. Do not rewrite the card or add steps. Card: [paste]
```

## Hypothetical example

*A hypothetical wedding-photographer's assistant ("Candid Line", a fictional name) drafted Design 2 for her own invoices and found that her "days overdue" column was typed by hand and sometimes blank. Under the rule that no draft is made from incomplete data, the first run produced nine exceptions and no drafts. She replaced the typed column with one computed from the due date, and the second run produced 31 drafts.*

## Checklist

- [ ] Each card names its trigger, steps with conditions, approval, errors, switch-off and expected runs.
- [ ] Units a month are computed for the whole portfolio, not one automation.
- [ ] The highest-volume automation is the first to have its cost checked.
- [ ] AI steps are limited to one bounded task with a fixed output.
- [ ] No design claims a tested result unless a test record exists.

## Common mistakes

- **Describing the tool's screens instead of the design.**
- **Adding an AI step where a fixed template does the job.**
- **Forgetting that a reminder draft still needs a check against payment status.**
"""
