# Chapter 11: Weekly Planning with a Capacity Budget

A daily list answers "what next?". A weekly plan answers a harder question: "how much can I honestly promise?" Most plans fail on arithmetic before they fail on discipline. The tasks add up to more hours than the week contains, and the plan hides it. This chapter shows a capacity budget you can build in fifteen minutes, a way to correct your own estimates using your own record, and a rule for deciding what to defer. All numbers are from a fictional example and are worked out in full so you can repeat the method with your own figures.

## Step 1: Count the hours you really have

Start with the scheduled working hours, then subtract what is already fixed. Fixed items are the ones you will do whatever else happens: meetings on the calendar, a weekly admin slot, and your message windows (Chapter 5). What remains is the pool for project work.

Then take a buffer. A buffer is not slack to be spent; it is the allowance for overruns and interruptions that your time audit (Chapter 2) already shows exist. Twenty percent of the remaining pool is a starting value in this chapter, not a rule. Set your own after you have three weeks of data.

### Worked example: a solo designer's week

A fictional solo designer, Kavya, works five days of eight scheduled hours.

| Line | Hours | How it is worked out |
|-------------------------|----------|-------------------------|
| Scheduled working hours | 40.0 | 5 days x 8 hours |
| Meetings and calls | 6.0 | From the calendar |
| Admin and finance | 3.0 | Fixed weekly slot |
| Message windows | 5.0 | 2 windows x 0.5 hour x 5 days |
| Left after fixed items | 26.0 | 40.0 - 14.0 |
| Buffer (20%) | 5.2 | 20% of 26.0 |
| **Plannable hours** | **20.8** | 26.0 - 5.2 |

Her real capacity for project work is 20.8 hours, not 40.

## Step 2: Correct your estimates with your own record

People tend to estimate the task as it would go if nothing went wrong. You can measure your own gap without any theory. For the last few finished tasks, write the estimate and the actual hours, then divide the total actual by the total estimated.

Kavya's last four tasks: estimates 2, 4, 3, 6 hours (total 15); actuals 3, 5, 4.5, 8 hours (total 20.5). The ratio is 20.5 divided by 15, which is 1.37 when rounded to two places. Multiply each new estimate by 1.37 before planning.

Four tasks is a very small sample. Treat the ratio as a working figure, update it every month, and do not apply it to a kind of work you have never done before. Use a separate ratio for each kind of task once you have enough records.

## Step 3: Fit the tasks in priority order

List tasks in the order Chapter 4 and Chapter 12 give them. Add each one's corrected hours to a running total. Commit the task if the total stays within the plannable hours; otherwise defer it. Do not skip ahead to a smaller task further down to fill the gap; that quietly reorders your priorities.

| Task | Estimate (h) | x 1.37 (h) | Running total (h) | Decision |
|-----------------|----------|----------|-------------|----------|
| A. Client proposal | 4 | 5.5 | 5.5 | Commit |
| B. Website fix | 3 | 4.1 | 9.6 | Commit |
| C. Invoice batch | 2 | 2.7 | 12.3 | Commit |
| D. Workshop slides | 6 | 8.2 | 20.5 | Commit |
| E. Market research | 5 | 6.9 | - | Defer |
| F. Portfolio update | 3 | 4.1 | - | Defer |

She commits A to D for 20.5 hours, with 0.3 hours spare, and defers E and F to next week's list. This is a decision made in advance, on paper, instead of a failure discovered on Friday.

### What the raw estimates would have said

With the unadjusted estimates the first five tasks total 20 hours, and 20.8 are available, so task E looks as if it fits. Corrected, tasks A to E need 27.4 hours. That is 6.6 hours more than the plannable total, an overcommitment of 31.7% of the week's project capacity. The correction changes the decision, not only the numbers.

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
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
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
