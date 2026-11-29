# Chapter 8: Data and Reporting Workflows

Data work is where small errors compound: a wrong formula, a duplicated row or a mislabelled column changes every total. These workflows help you explain, clean and report data, but the numbers come from your source, and every total is recalculated before it leaves your desk.

## 71. Explain a spreadsheet formula

**When:** a colleague sends a formula you do not understand.
**Steps:** 1) Paste the formula and the names of the cells or columns. 2) Ask for a plain-language explanation with a worked example using the values you supply. 3) Test the formula on a small sample.
**Check:** the worked example is recalculated in the spreadsheet by you.
**Measure:** formula errors found in monthly reports.
**Prompt (untested in this environment):**
```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Explain this spreadsheet formula in plain English, step by step. Then show it working on this example row: [paste values]. Show the result and the arithmetic. Formula: [paste]
Mark any statement you cannot match to the input above as NOT IN INPUT.
Return the answer as short labelled sections, in plain text.
```

## 72. Pivot summary request with checks

**When:** you need a summary table from a large data set.
**Steps:** 1) Paste the column headers and a sample of ten rows. 2) Ask for the pivot layout you need, plus a check formula that compares the grand total with the sum of the raw column. 3) Build the pivot yourself and confirm the check.
**Check:** the grand total equals the raw sum; any difference is investigated before use.
**Measure:** number of reports that needed correction after release.
**Prompt (untested in this environment):**
```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Describe a pivot table with rows [field], columns [field], values [sum of field]. Add a check formula that compares the grand total with the raw column total and shows the difference. Headers and sample rows: [paste]
```

## 73. Dashboard narrative

**When:** a dashboard needs a short written summary for a meeting.
**Steps:** 1) Paste the metrics with their current and previous values. 2) Ask for three sentences: the largest change, the most concerning metric, and one question for the team. 3) Check each sentence against the numbers.
**Check:** every percentage change is recalculated; no cause is claimed.
**Measure:** minutes spent preparing the meeting summary.
**Prompt (untested in this environment):**
```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
From these metrics (current and previous), write three sentences: the largest percentage change (show arithmetic), the metric that most needs attention, and one question for the team. Do not state causes. Metrics: [paste]
Return the answer as short labelled sections, in plain text.
```

## 74. Data cleaning rules

**When:** an exported data set has duplicates and inconsistent formats.
**Steps:** 1) Paste a sample of 20 rows and the target format for each column. 2) Ask for the cleaning rules as a numbered list. 3) Apply the rules to a copy of the data and review the changed rows.
**Check:** rules are applied to a copy; the original is kept.
**Measure:** rows changed per cleaning run and rows later found wrong.
**Prompt (untested in this environment):**
```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
From this sample and the target formats below, write numbered cleaning rules (for example: trim spaces, convert dates to YYYY-MM-DD, treat duplicate rows by rule). Do not apply the rules. Sample: [paste]. Targets: [paste]
Mark any statement you cannot match to the input above as NOT IN INPUT.
Return the answer as short labelled sections, in plain text.
```

## 75. Survey result summary

**When:** a survey has closed and you need counts and percentages.
**Steps:** 1) Paste the response counts per option. 2) Ask for percentages with arithmetic, rounded to one decimal place. 3) State the response count in the same sentence.
**Check:** percentages sum to the total, allowing for rounding; the base (number of responses) is always stated.
**Measure:** time from survey close to published summary.
**Prompt (untested in this environment):**
```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
From these response counts (per option, with total responses), calculate each percentage to one decimal place and show the arithmetic. State the base in each sentence. Counts: [paste]
Return the answer as short labelled sections, in plain text.
```

## 76. KPI definition sheet

**When:** team members use the same metric name for different things.
**Steps:** 1) List the KPIs you report. 2) Ask for a definition sheet: name, formula, data source, owner, update frequency. 3) Owners approve their definitions.
**Check:** each formula uses only fields that exist in the named data source.
**Measure:** number of metric disputes raised in meetings.
**Prompt (untested in this environment):**
```
For each KPI below, write a definition sheet entry: name, formula in words, data source, owner (write OWNER TO CONFIRM), update frequency (write TO CONFIRM). KPIs: [paste]
Use synthetic or redacted data only: remove names, contact details and account numbers first.
Mark any statement you cannot match to the input above as NOT IN INPUT.
```

## 77. Data dictionary draft

**When:** a data set has no documentation.
**Steps:** 1) Paste the column names and a sample of values. 2) Ask for a draft dictionary: column, meaning (as inferred), type, example. 3) Mark each meaning as CONFIRMED or INFERRED after checking with the data owner.
**Check:** inferred meanings are labelled; no meaning is presented as confirmed.
**Measure:** number of columns with confirmed definitions.
**Prompt (untested in this environment):**
```
Draft a data dictionary from these column names and sample values. For each column: name, likely meaning labelled INFERRED, data type, one example value. Do not present any meaning as confirmed. Columns and sample: [paste]
Use synthetic or redacted data only: remove names, contact details and account numbers first.
Mark any statement you cannot match to the input above as NOT IN INPUT.
```

## 78. Anomaly listing for review

**When:** you want to find unusual values before a report goes out.
**Steps:** 1) Paste the values with their dates. 2) Ask for a list of values more than your threshold from the average of the list, with arithmetic. 3) Review each listed value against its source.
**Check:** the average and threshold are calculated from the list you gave; the tool flags but does not remove values.
**Measure:** anomalies found before release versus found by readers after release.
**Prompt (untested in this environment):**
```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Calculate the average of these values. List each value that differs from the average by more than [threshold] percent, with the date and the arithmetic. Do not remove or correct any value. Values: [paste]
Mark any statement you cannot match to the input above as NOT IN INPUT.
```

## 79. One-page management report

**When:** a monthly report must fit on one page.
**Steps:** 1) Paste the approved figures with their definitions. 2) Ask for a report with headline figures, changes against last month (arithmetic shown), and three points for discussion. 3) Check every figure against the source.
**Check:** all figures come from the input; the report states the period.
**Measure:** time to produce the monthly report.
**Prompt (untested in this environment):**
```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Create a one-page monthly report from these approved figures. Sections: Headline figures, Change against last month (with arithmetic), Three points for discussion. Use only these figures. Figures: [paste]
Mark any statement you cannot match to the input above as NOT IN INPUT.
```

## 80. Formula review

**When:** a sheet is about to be shared and you want a second check.
**Steps:** 1) Paste the key formulas and the cell labels. 2) Ask for a review listing any formula that references an empty cell, a hard-coded number or an inconsistent range. 3) Fix issues in the original yourself.
**Check:** each issue is verified in the sheet by you.
**Measure:** formula issues found in review per sheet.
**Prompt (untested in this environment):**
```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Review these spreadsheet formulas. List any that: reference a blank cell, contain a typed-in number, or use a range that differs from neighbouring formulas. For each, give the cell and the reason. Formulas: [paste]
Mark any statement you cannot match to the input above as NOT IN INPUT.
```
