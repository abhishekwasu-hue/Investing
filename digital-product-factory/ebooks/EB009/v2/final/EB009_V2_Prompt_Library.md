# EB009 V2 Prompt Library (extracted from the book)

Every prompt was copied from the book. None has been run against a live AI service in this environment. Record your own test results. Before pasting any prompt, follow its input-safety line.

## Prompt 1 (source: ch02-data-map.md)

```
Here is a data map (table below) and ten sample source records. For each record, apply the conversion rule for every field and write the destination value. Mark any field that cannot be converted under the rules as "UNMAPPED" with the field name. Do not guess. Map: [paste] Records: [paste]
Use synthetic or redacted data only: remove names, contact details and account numbers first.
```

Status: UNTESTED in this environment.

## Prompt 2 (source: ch03-design-cards.md)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Write a design card in the twelve fields below for this automation: [describe trigger and steps in your own words]. Write each step in the form "When [condition], [action] using [data], and record [result] in [log]". Mark any field you cannot complete as TO CONFIRM. Do not add steps not described. Fields: [paste the twelve field names]
```

Status: UNTESTED in this environment.

## Prompt 3 (source: ch04-building-a-first-automation.md)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Here is my design card (below) and a description of the flow as I built it. Compare the two step by step. List each step on the card that is missing from the flow, each flow step that is not on the card, and each condition that differs. Do not suggest changes to the card. Card: [paste] Flow: [paste]
Mark any statement you cannot match to the input above as NOT IN INPUT.
```

Status: UNTESTED in this environment.

## Prompt 4 (source: ch05-ai-steps-with-validation.md)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Classify the enquiry below into exactly one label from this list: [label list]. Return only the label. If none fits, return OTHER. Enquiry: [paste]
Mark any statement you cannot match to the input above as NOT IN INPUT.
```

Status: UNTESTED in this environment.

## Prompt 5 (source: ch06-testing-matrix.md)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Here is my testing matrix (below) with expected and actual results. For each case, state PASS or FAIL. Mark a case FAIL if any part of the expected result is missing from the actual result. Do not interpret causes. Matrix: [paste]
Return the answer as short labelled sections, in plain text.
```

Status: UNTESTED in this environment.

## Prompt 6 (source: ch07-errors-logs-and-alerts.md)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
From this run log for the last seven days (run ID, automation, outcome, step), produce a summary table: total runs per automation, count of success, exception, retried and failed outcomes, and the rate of each (show arithmetic). List any automation with no run in the period. Log: [paste]
```

Status: UNTESTED in this environment.

## Prompt 7 (source: ch08-credentials-and-running-cost.md)

```
For this automation: runs per day [number], days per month [number], billable steps per run [number, as the platform defines a billable step]. Included units in my plan [number], plan price [amount], overage rate per unit [amount]. Calculate monthly units, units above the included amount, and monthly cost. Show arithmetic. Do not assume any figure not given.
Return the answer as short labelled sections, in plain text.
```

Status: UNTESTED in this environment.

## Prompt 8 (source: ch09-change-control-and-maintenance.md)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Here is a change request for this automation (below), its current design card and the matrix results. Summarise: what changes in the steps, which matrix cases must be re-run, and what the owner must approve. Do not approve or deploy anything. Request: [paste] Card: [paste] Matrix: [paste]
Mark any statement you cannot match to the input above as NOT IN INPUT.
Return the answer as short labelled sections, in plain text.
```

Status: UNTESTED in this environment.

## Prompt 9 (source: ch10-rollout-and-the-automation-portfolio.md)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
From this portfolio register (below), produce a one-page review table: automation, status, error rate (from the log totals), monthly running cost, measured time saved per month, and a suggested decision category (keep, change, pause, retire) with the reason from the data given. The owner decides. Register: [paste]
Mark any statement you cannot match to the input above as NOT IN INPUT.
```

Status: UNTESTED in this environment.

## Prompt 10 (source: ch11-choosing-what-to-automate.md)

```
Input safety: use synthetic or redacted text only. Do not paste names, contact details, account numbers or passwords.
Below is my list of business processes, each with runs per month and minutes per run. Make a table with one row per process and these columns: process, minutes per month (runs x minutes), and value band using these bands: under 60 = 1, 60 to 179 = 2, 180 to 479 = 3, 480 to 959 = 4, 960 or more = 5. Show the arithmetic for each row. Leave the F, R, D and S columns empty for me to fill in. Mark any row with a missing number as MISSING INPUT. Do not guess any number. List: [paste]
```

Status: UNTESTED in this environment.

## Prompt 11 (source: ch12-mapping-the-process.md)

```
Input safety: use synthetic or redacted text only. Do not paste names, contact details or account numbers.
Below are my notes on one process. Turn them into a table with columns: number, who, action (one verb and one object), touch minutes, wait minutes before the step, and decision or copy marked yes or no. Use only what the notes say. Mark any missing time as MISSING and do not guess it. After the table, add the totals of touch minutes and wait minutes and show the arithmetic. Notes: [paste]
```

Status: UNTESTED in this environment.

## Prompt 12 (source: ch13-trigger-and-action-patterns.md)

```
Input safety: use synthetic or redacted text only. Do not paste names, contact details, account numbers or passwords.
Below is a design card written as numbered steps. For each step, answer yes or no and quote the step: (1) can it run twice for the same item, and does the card say what prevents harm; (2) does it have an otherwise path when no condition matches; (3) does it say what happens when it fails; (4) does it say how long a wait lasts and what follows. Return a table with one row per step. Mark anything the card does not say as NOT STATED. Do not suggest new steps. Card: [paste]
```

Status: UNTESTED in this environment.

## Prompt 13 (source: ch14-validation-rules-in-practice.md)

```
Input safety: use synthetic or redacted text only. Do not paste real names, phone numbers, email addresses or account numbers.
Below is a list of form fields with five synthetic example values each. For each field, propose one validation rule in the kinds presence, type, range, shape, date or list. Return a table with columns: field, rule in one line, an example that passes, an example that fails, and what the rule cannot check. Mark any limit that depends on my business as OWNER TO DECIDE. Do not invent limits. Fields: [paste]
```

Status: UNTESTED in this environment.

## Prompt 14 (source: ch15-errors-retries-and-alerts.md)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
From this run log (date, automation, outcome, error kind, items affected), return a table with one row per automation and columns: runs expected (from my list below), runs logged, runs missing, exceptions, failures, and the most common error kind. Show the arithmetic for each count. List each day with fewer runs than expected. Mark any value you cannot find in the log as NOT IN LOG. Do not suggest causes. Expected runs per day: [paste] Log: [paste]
```

Status: UNTESTED in this environment.

## Prompt 15 (source: ch16-test-plans.md)

```
Input safety: use synthetic or redacted text only. Do not paste names, contact details, account numbers or passwords.
Below is a design card with its rules and limits. Write test cases as a table with columns: test ID, standard case number from this list (1 normal, 2 missing required field, 3 wrong format, 4 duplicate, 5 edge value, 6 unexpected label, 7 human route, 8 forced failure), what is tried (synthetic values only), and the expected result. Include for each limit one case just inside, one at and one just outside. Do not write actual results. Mark any rule that is too vague to test as UNTESTABLE AS WRITTEN. Card: [paste]
```

Status: UNTESTED in this environment.

## Prompt 16 (source: ch17-permissions-secrets-and-data-hygiene.md)

```
Input safety: use synthetic or redacted text only. Do not include any password, key, token, link that grants access, name or contact detail. Use short labels such as C1 and C2.
Below is a connection register with columns: ID, access level, last used date, owner role. Today's date is [date]. For each row, compute the days idle and show the arithmetic. List each row idle for [number] days or more, and each row whose access level is wider than its stated use. Return a table with columns: ID, days idle, concern in one line. Mark any row with a missing date as MISSING. Do not suggest tools. Register: [paste]
```

Status: UNTESTED in this environment.

## Prompt 17 (source: ch18-rollback-kill-switches-and-logs.md)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account numbers before pasting.
Below is a run log with an outcome column and a total of runs I recorded. Count the lines for each outcome (success, exception, retried, failed, duplicate), show the arithmetic, and say whether the counts add up to the recorded total. List each line with a missing field. Return a table with columns: outcome, count. Mark anything you cannot find as NOT IN LOG. Do not guess missing values. Total recorded: [number] Log: [paste]
```

Status: UNTESTED in this environment.

## Prompt 18 (source: ch19-monitoring-and-the-weekly-review.md)

```
Input safety: use synthetic or redacted text only. Do not paste names, contact details or account numbers.
Below is a table of weekly counts per automation (expected runs, runs logged, success, exception, retried, failed) and my limits. For each row, check that success + exception + retried + failed equals runs logged and show the arithmetic. Compute the exception rate and failure rate as percentages to one decimal place. Return a table with columns: automation, week, row check (OK or DOES NOT ADD UP), exception rate, failure rate, runs missing, and flags against my limits. Mark any missing number as MISSING and do not estimate it. Limits: [paste] Counts: [paste]
```

Status: UNTESTED in this environment.

## Prompt 19 (source: ch20-cost-time-saved-and-payback.md)

```
Input safety: use synthetic or redacted text only. Do not paste names, contact details or account numbers.
Using only the figures below, compute: runs a month, units a month (runs x billable steps), units above the included amount, overage cost, monthly platform cost, value of time saved (net minutes per run / 60 x hourly cost x runs), fixed upkeep cost, net per month, payback in months for the build cost, and the break-even number of runs a month. Show the arithmetic for every line and return a table with columns: item, working, result. Mark any missing figure as MISSING and do not estimate it. Runs per day: [number]. Days per month: [number]. Billable steps per run: [number]. Included units: [number]. Base price: [amount]. Overage per unit: [amount]. Net minutes saved per run: [number]. Hourly cost: [amount]. Upkeep hours a month: [number]. Build hours: [number].
```

Status: UNTESTED in this environment.

## Prompt 20 (source: ch21-four-worked-designs.md)

```
Input safety: use synthetic or redacted text only. Do not paste names, contact details, account numbers or passwords.
Below is my design card. Compare it with these fields: purpose, trigger, steps with conditions, AI step, approval, errors and retries, switch-off, expected runs and limits, test cases. For each field return one of PRESENT, VAGUE or MISSING and quote the words you used to decide. Do not rewrite the card or add steps. Card: [paste]
```

Status: UNTESTED in this environment.
