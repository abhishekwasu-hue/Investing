# Chapter 15: The Time Ledger: Measuring Your Own Work

Every earlier chapter asks for numbers from your own records: hours per delivery, hours of reserve used, errors per deliverable. This chapter shows how to collect them with the least effort, and how to read them without fooling yourself. The data is fictional; the method is yours to apply.

## Design the ledger

Keep a ledger with one line per block of work, not per minute. Each line needs a date, a category, a job or client reference and hours to the nearest quarter. Six categories are enough for most solo businesses:

- **Billable delivery:** work that produces what a client buys.
- **Checking:** reading, testing and correcting before delivery.
- **Selling and enquiries:** calls, proposals and replies to prospects.
- **Admin and invoices:** invoices, records, filing, tools.
- **Planning and review:** the weekly blocks from Chapter 4.
- **Unplanned fixes:** rework, urgent requests and corrections after delivery.

Record at the end of each block, not at the end of the day. Memory of a day is unreliable; memory of the last hour is usable.

## Four weeks of a ledger

| Category | Week 1 | Week 2 | Week 3 | Week 4 | Four weeks |
|-------------------------------------|-----------------------|-----------------------|-----------------------|-----------------------|--------------------------|
| Billable delivery | 18.0 | 20.0 | 15.0 | 21.0 | 74.0 |
| Checking | 3.0 | 3.5 | 2.5 | 3.0 | 12.0 |
| Selling and enquiries | 3.0 | 2.0 | 4.0 | 2.5 | 11.5 |
| Admin and invoices | 4.0 | 3.5 | 4.0 | 3.5 | 15.0 |
| Planning and review | 1.5 | 1.5 | 1.5 | 1.5 | 6.0 |
| Unplanned fixes | 4.0 | 3.0 | 6.0 | 2.5 | 15.5 |
| **Total** | 33.5 | 33.5 | 33.0 | 34.0 | 134.0 |

Total recorded: 134.0 hours over four weeks. Billable delivery was 74 hours, or 55.2% of recorded time. Unplanned fixes took 15.5 hours, 11.6%, with a spike in week 3 (6.0 hours) that coincided with the lowest billable week (15.0). That pairing is a clue to examine in the weekly review, not a proven cause.

Notice what a ledger can change. If the fictional owner had believed she worked about 30 hours a week, the ledger shows 33 to 34. The figures are invented; the point is that a ledger replaces a belief with a record.

## Measuring delivery time by part

To build offers from records (Chapter 5) you need the time for each part of a job. After three deliveries:

| Part | Job 1 | Job 2 | Job 3 | Mean | Median |
|---------------------------------|-------------------|-------------------|-------------------|-----------------------|------------------------------|
| Intake | 2.0 | 3.5 | 2.5 | 2.67 | 2.5 |
| Research | 4.0 | 6.0 | 5.0 | 5.00 | 5.0 |
| First draft | 6.5 | 9.0 | 7.0 | 7.50 | 7.0 |
| Revisions | 2.0 | 4.5 | 3.0 | 3.17 | 3.0 |
| Handover | 1.0 | 1.5 | 1.0 | 1.17 | 1.0 |
| **Total** | 15.5 | 24.5 | 18.5 | 19.50 | 18.5 |

Use the mean when the jobs are similar. Use the median when one job was unusual, because a single large value pulls the mean up. Here job 2 was larger in every part, so the median total (18.5 hours) is a safer estimate for a typical job than the mean (19.5). Neither is a prediction for a given client. Three jobs are a start, not a statistical sample.

## Your personal estimate multiplier

Many people underestimate. You can measure your own bias. Compare estimate and actual over six finished jobs:

| Job | Estimated hours | Actual hours | Actual divided by estimate |
|-------------------|-----------------------------------------|------------------------------|-------------------------------------|
| A | 10 | 13 | 1.30 |
| B | 8 | 8 | 1.00 |
| C | 12 | 17 | 1.42 |
| D | 6 | 7 | 1.17 |
| E | 15 | 18 | 1.20 |
| F | 9 | 12 | 1.33 |

Across the six jobs the estimates total 60 hours and the actual hours total 75. The actual-to-estimate ratios have a median of 1.25 (mean 1.24). A new job that feels like 14 hours therefore becomes 17.5 hours when multiplied by the median ratio (14 x 1.25). This is a correction from the owner's own history, not a general rule. Different people, tasks and tools give different ratios. Recalculate every ten jobs, and recalculate after you change tools.

## When AI is part of the job

Time per task changes when a drafting tool joins the process. Keep two columns in the ledger for jobs that use it: drafting time and checking time. If checking time grows to match the drafting time you saved, the saving is not real (Chapter 1). Judge a tool on total hours, not on the drafting step alone.

## Prompt: Summarise my time ledger

**Prompt (untested in this environment):**

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Ledger rows (date, category, hours): [paste rows].
Return a table with one row per category and columns: total hours, share of all hours as a percentage with one decimal.
Show the arithmetic for the total row. Do not interpret causes. If a row has no hours or category, list it under NOT USED instead of guessing.
```

Check at least two category totals by hand. A spreadsheet total is more reliable than a chat total; use the prompt only to format.

## Worked example

*A fictional translator ("Ahmed Saleh") kept the ledger above for four weeks and found that selling and enquiries took 11.5 hours with no new client. He changed the way he answered enquiries (a short written form, Chapter 16) and recorded another four weeks. He did not claim the form caused the change; he recorded the hours and the number of enquiries that became work, and planned to compare again after a quarter.*

## Checklist

- [ ] The ledger has six categories and quarter-hour entries.
- [ ] I recorded for at least four weeks before drawing conclusions.
- [ ] I measured at least three deliveries by part and used the median where one job was unusual.
- [ ] I know my estimate multiplier from six or more jobs and review it every ten jobs.
- [ ] Jobs that use AI show drafting and checking time separately.

## Common mistakes

- **Recording at the end of the week from memory.**
- **Using one unusual job as the baseline.**
- **Applying a multiplier from last year's tools to this year's work.**
