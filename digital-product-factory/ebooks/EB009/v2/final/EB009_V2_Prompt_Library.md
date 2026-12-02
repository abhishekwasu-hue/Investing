# No-Code AI Automation for Small Business: Prompt Library

Every prompt below is copied from the book, with the chapter it comes from. None was tested against a live AI service before publication, so record your own results as you use them. Before pasting any prompt, follow its input-safety line.

## Prompt 1 (Chapter 2: The Data Map)

```
Here is a data map (table below) and ten sample source records. For each record, apply the conversion rule for every field and write the destination value. Mark any field that cannot be converted under the rules as "UNMAPPED" with the field name. Do not guess. Map: [paste] Records: [paste]
Use synthetic or redacted data only: remove names, contact details and account numbers first.
```

Status: untested; record your own results.

## Prompt 2 (Chapter 3: Design Cards)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Write a design card in the twelve fields below for this automation: [describe trigger and steps in your own words]. Write each step in the form "When [condition], [action] using [data], and record [result] in [log]". Mark any field you cannot complete as TO CONFIRM. Do not add steps not described. Fields: [paste the twelve field names]
```

Status: untested; record your own results.

## Prompt 3 (Chapter 4: Building Your First Automation)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Here is my design card (below) and a description of the flow as I built it. Compare the two step by step. List each step on the card that is missing from the flow, each flow step that is not on the card, and each condition that differs. Do not suggest changes to the card. Card: [paste] Flow: [paste]
Mark any statement you cannot match to the input above as NOT IN INPUT.
```

Status: untested; record your own results.

## Prompt 4 (Chapter 5: AI Steps with Validation)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Classify the enquiry below into exactly one label from this list: [label list]. Return only the label. If none fits, return OTHER. Enquiry: [paste]
Mark any statement you cannot match to the input above as NOT IN INPUT.
```

Status: untested; record your own results.

## Prompt 5 (Chapter 6: The Testing Matrix)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Here is my testing matrix (below) with expected and actual results. For each case, state PASS or FAIL. Mark a case FAIL if any part of the expected result is missing from the actual result. Do not interpret causes. Matrix: [paste]
Return the answer as short labelled sections, in plain text.
```

Status: untested; record your own results.

## Prompt 6 (Chapter 7: Errors, Logs and Alerts)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
From this run log for the last seven days (run ID, automation, outcome, step), produce a summary table: total runs per automation, count of success, exception, retried and failed outcomes, and the rate of each (show arithmetic). List any automation with no run in the period. Log: [paste]
```

Status: untested; record your own results.

## Prompt 7 (Chapter 8: Credentials and Running Cost)

```
For this automation: runs per day [number], days per month [number], billable steps per run [number, as the platform defines a billable step]. Included units in my plan [number], plan price [amount], overage rate per unit [amount]. Calculate monthly units, units above the included amount, and monthly cost. Show arithmetic. Do not assume any figure not given.
Return the answer as short labelled sections, in plain text.
```

Status: untested; record your own results.

## Prompt 8 (Chapter 9: Change Control and Maintenance)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Here is a change request for this automation (below), its current design card and the matrix results. Summarise: what changes in the steps, which matrix cases must be re-run, and what the owner must approve. Do not approve or deploy anything. Request: [paste] Card: [paste] Matrix: [paste]
Mark any statement you cannot match to the input above as NOT IN INPUT.
Return the answer as short labelled sections, in plain text.
```

Status: untested; record your own results.

## Prompt 9 (Chapter 10: Rollout and the Automation Portfolio)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
From this portfolio register (below), produce a one-page review table: automation, status, error rate (from the log totals), monthly running cost, measured time saved per month, and a suggested decision category (keep, change, pause, retire) with the reason from the data given. The owner decides. Register: [paste]
Mark any statement you cannot match to the input above as NOT IN INPUT.
```

Status: untested; record your own results.

## Prompt 10 (Chapter 14: Email and Message Automations)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Here is a message template with merge fields in [square brackets], and five test records. For each record, write the message as it would be sent, and list any merge field that is empty or would produce odd text. Do not change the template wording. Template: [paste] Records: [paste]
```

Status: untested; record your own results.

## Prompt 11 (Chapter 16: Scheduled Reports and Summaries)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Write three sentences summarising the table below for the owner. Use only numbers that appear in the table and state each one exactly as written. Do not give reasons or advice. Table: [paste]
```

Status: untested; record your own results.
