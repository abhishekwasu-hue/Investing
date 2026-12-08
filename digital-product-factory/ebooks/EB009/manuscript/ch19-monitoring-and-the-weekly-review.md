# Chapter 19: Monitoring and the Weekly Review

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

| Week | Runs logged / expected | Success / exception / retried / failed | Exception rate | Failure rate | Flags |
|--------:|------------:|------------------:|-------------:|-----------:|-------------------|
| 1 | 60 / 60 | 52 / 5 / 2 / 1 | 8.3% | 1.7% | none |
| 2 | 58 / 60 | 50 / 4 / 3 / 1 | 6.9% | 1.7% | 2 runs missing |
| 3 | 60 / 60 | 41 / 14 / 3 / 2 | 23.3% | 3.3% | exceptions; failures |
| 4 | 60 / 60 | 51 / 6 / 2 / 1 | 10.0% | 1.7% | none |

Reading it: week 2 logged 58 runs against 60 expected, so 2 are missing. The log does not say why, so the review writes it as a question for the owner, and the owner finds that the form was offline for one afternoon. Week 3 is the real signal: the exception rate jumped to 23.3% (14 of 60) and failures to 3.3% (2 of 60), both over their limits. The review looks at the exception reasons, not the total. In this example a supplier file format had changed that week; the data map was updated through the change routine in Chapter 9 and week 4 returned to 10.0% (6 of 60), which is on the limit rather than under it, so it is watched, not ignored.

A second automation, the reminder draft, expects 40 runs a week:

| Week | Runs logged / expected | Success / exception / retried / failed | Exception rate | Failure rate | Flags |
|--------:|------------:|-------------------:|-------------:|-----------:|----------|
| 1 | 40 / 40 | 38 / 2 / 0 / 0 | 5.0% | 0.0% | none |
| 2 | 40 / 40 | 37 / 3 / 0 / 0 | 7.5% | 0.0% | none |
| 3 | 40 / 40 | 38 / 1 / 1 / 0 | 2.5% | 0.0% | none |
| 4 | 40 / 40 | 39 / 1 / 0 / 0 | 2.5% | 0.0% | none |

It shows no flags in any week. The review still writes one line for it, because "no flags" is itself a recorded result.

**Do not read only the total.** Across the four weeks the intake automation had 29 exceptions in 238 runs, an exception rate of 12.2%, above the 10% limit. Take out the unusual week 3 and the other three weeks give 15 in 178 runs, 8.4%, within the limit. Both numbers are true, and neither is the answer by itself. The aggregate says the month was not clean; the weekly view says why. Keep the weekly rows, and say which weeks you removed when you quote a rate.

## The oldest open exception

An average backlog hides an item that has waited three weeks. List each open exception with the date it was raised and its age on review day:

| Exception | Raised | Age on 30 Nov (days) |
|-------------------------|------------------------|--------------------:|
| X-41 | 2026-11-12 | 18 |
| X-47 | 2026-11-18 | 12 |
| X-52 | 2026-11-25 | 5 |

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
