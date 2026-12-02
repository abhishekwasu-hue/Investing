# Chapter 11: Choosing a Platform

There are many no-code workflow platforms, and their features, plans and prices change often. This book names none of them, because any list would date quickly and because the right choice depends on your apps, your volume and your rules. This chapter gives a method instead: list your requirements, check each candidate against them on its own current pages, run a short trial on a real but low-risk automation, and record the decision with the date.

## Start from your requirements

Before looking at any platform, write down what you need from the first three automations on your scoring table (Chapter 1):

- **Connections:** which apps the automations must read from and write to.
- **Volume:** expected runs per month and billable steps per run (Chapter 8).
- **Steps you need:** conditions, lookups, loops over lists, AI steps, approval steps, scheduled runs.
- **Controls:** error routes and retries, run logs and how long they are kept, version history, alerts.
- **People:** who will build, who will approve, who needs view-only access.
- **Data rules:** where data may be stored and processed, and any client or legal requirements (Chapter 18).

## Questions to check on each platform's own pages

| Area | Question | Where to look |
|---|---|---|
| Connectors | Does it connect to each of my apps, and with which actions? | Connector or integration directory |
| Billing unit | What counts as a billable run, task or step? Are failed runs or retries counted? | Pricing page and its definitions |
| Logs | How long is run history kept on my plan? Can I export it? | Plan comparison; help pages |
| Versions | Is there version history, and can I restore a version? | Help pages |
| Errors | Can I set retries, error routes and alerts? | Help pages |
| AI steps | Are AI steps built in or connected, and what are their data terms? | Product and privacy pages |
| Data | Where is data processed and stored; what are the processing terms? | Privacy, security and terms pages |
| Access | Can I give people separate accounts and roles? | Plan comparison |
| Exit | Can I export my flows and data if I leave? | Help pages |

Record each answer with the page address and the date you read it. If a page does not answer a question, write "not stated" rather than assuming.

## Run a short trial

Build the first automation from your scoring table on a trial or the lowest suitable plan, using test copies of your data (Chapter 4). Run the full matrix (Chapter 6). Note how easy it was to find a failed run in the log, to restore a version, and to understand the billing count after the tests. These practical points often matter more than the length of the connector list.

## Comparing candidates

Score each candidate against your requirements, marking any requirement it does not meet as a blocker. A platform with a blocker is out, however well it scores elsewhere. Among the rest, prefer the one whose controls and logs you understood best in the trial, and whose cost you can calculate at your expected volume.

## Avoiding lock-in

Keep the design cards, data maps and matrices outside the platform, in your own documents. If you ever move platforms, these are the specification for rebuilding. Export run logs you need for your records at the interval your plan allows.

## Hypothetical example

*A hypothetical yoga studio compared two platforms for its booking intake. One had a longer list of connectors, but its run history on the affordable plan was kept for a short period only, and the studio needed a month of history for its weekly checks and monthly review. The other kept a longer history and allowed log export. The studio chose the second, recorded the reasons and the page dates, and set a reminder to recheck the terms at the quarterly review. The details are invented for illustration.*

## Checklist

- [ ] Requirements were written before looking at platforms.
- [ ] Each candidate was checked on its own current pages, with dates.
- [ ] Unanswered questions are recorded as "not stated".
- [ ] A trial ran the full matrix on test data.
- [ ] Design cards, maps and matrices are kept outside the platform.

## Common mistakes

- **Choosing by the length of the connector list.**
- **Assuming what counts as a billable step.**
- **Keeping the only copy of the design inside the platform.**
