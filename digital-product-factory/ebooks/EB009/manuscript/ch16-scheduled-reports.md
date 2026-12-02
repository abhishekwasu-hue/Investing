# Chapter 16: Scheduled Reports and Summaries

A scheduled report is an automation that runs at a set time, gathers data and sends a summary: daily bookings, weekly sales, outstanding invoices, open exceptions. It replaces the manual gathering of figures and makes sure the numbers are looked at regularly. Its main risk is quiet: a report that runs on time with wrong or stale data, which people trust because it arrives looking normal. This chapter shows how to design reports that state their own freshness and check their own totals.

## Decide what the report is for

Write the decision the report supports: "Decide each Monday which unpaid invoices to chase by phone." A report with no decision attached tends to grow until nobody reads it. Include only the figures the decision needs, and the comparison that makes them meaningful, such as last week or the same week last year.

## Show freshness and completeness

Every report should say, at the top:

- the period it covers;
- when the data was last updated at the source;
- how many records it includes, and how many were excluded and why.

If the source has not updated since the last run, the report should say so plainly, or not be sent and raise an alert instead (Chapter 7).

## Check the totals

Add a check that compares the report's totals with an independent count. *Hypothetical example:* a weekly sales summary lists 134 orders totalling 9,860. The check counts rows in the order sheet for the same dates: 134 rows, sum 9,860, so the report is consistent. If they differ, the report says "TOTALS DO NOT MATCH" in its first line and the owner is alerted.

## Keep the layout stable

People learn where to look in a report. Keep the order of sections and the column names stable, and change them only through change control (Chapter 9). Put the most important figure first. Mark rises and falls clearly, and do not rely on colour alone.

## Distribution and access

Send each report only to the people who need it, and check the list at each quarterly review. Reports with personal or financial data should go to named people, not to shared lists, and should not include more detail than the decision needs.

## AI summaries in reports

An AI step can add a short written summary of the figures. If you use one, give it only the figures in the report, ask it to mention only numbers that appear there, and validate that every number in its text exists in the report. Label the summary as automatically drafted. The table is the record; the summary is a convenience.

**Prompt (untested in this environment):**

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Write three sentences summarising the table below for the owner. Use only numbers that appear in the table and state each one exactly as written. Do not give reasons or advice. Table: [paste]
```

## Testing a report

Test the report with a known data set where you have calculated the expected figures by hand, with an empty period, with a source that has not updated, and with a deliberately mismatched total. Each should produce the expected output or alert.

## Hypothetical example

*A hypothetical florist received a daily orders report that looked normal for a week while the source sheet had stopped updating after a column was renamed. After the incident, the report added "data last updated" at the top and a check that refused to send if the source was more than a day old, alerting the owner instead. The details are invented for illustration.*

## Checklist

- [ ] Each report states the decision it supports.
- [ ] Reports show the period, data freshness and record counts.
- [ ] Totals are checked against an independent count.
- [ ] Layout is stable; distribution lists are reviewed quarterly.
- [ ] AI summaries use only the report's own numbers and are labelled.

## Common mistakes

- **Reports that run on stale data without saying so.**
- **Adding figures nobody uses.**
- **Trusting an AI summary over the table.**
