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

{{T:ledger}}

Total recorded: {{N:ledger_total}} hours over four weeks. Billable delivery was {{N:ledger_bill}} hours, or {{N:ledger_bill_share}}% of recorded time. Unplanned fixes took {{N:ledger_unp}} hours, {{N:ledger_unp_share}}%, with a spike in week 3 (6.0 hours) that coincided with the lowest billable week (15.0). That pairing is a clue to examine in the weekly review, not a proven cause.

Notice what a ledger can change. If the fictional owner had believed she worked about 30 hours a week, the ledger shows 33 to 34. The figures are invented; the point is that a ledger replaces a belief with a record.

## Measuring delivery time by part

To build offers from records (Chapter 5) you need the time for each part of a job. After three deliveries:

{{T:deliveries}}

Use the mean when the jobs are similar. Use the median when one job was unusual, because a single large value pulls the mean up. Here job 2 was larger in every part, so the median total (18.5 hours) is a safer estimate for a typical job than the mean (19.5). Neither is a prediction for a given client. Three jobs are a start, not a statistical sample.

## Your personal estimate multiplier

Many people underestimate. You can measure your own bias. Compare estimate and actual over six finished jobs:

{{T:estimates}}

Across the six jobs the estimates total {{N:total_est}} hours and the actual hours total {{N:total_act}}. The actual-to-estimate ratios have a median of {{N:ratio_median}} (mean {{N:ratio_mean}}). A new job that feels like 14 hours therefore becomes {{N:est_adj}} hours when multiplied by the median ratio ({{N:est_new}} x {{N:ratio_median}}). This is a correction from the owner's own history, not a general rule. Different people, tasks and tools give different ratios. Recalculate every ten jobs, and recalculate after you change tools.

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
