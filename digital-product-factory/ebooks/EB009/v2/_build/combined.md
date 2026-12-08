# About this edition

This guide shows a non-programmer how to design, build, test and maintain business automations that use no-code workflow tools and AI steps. It is platform-neutral: the method stays the same when any particular product changes its screens, plans or prices.

It assumes you can use a spreadsheet and a few business apps. It does not teach programming. It covers the data map, the trigger and action design, the AI step with its validation, the error and log design, the test matrix, the credentials rule, the running cost, and change control.

**How to use it.** Read Chapters 1–3 before building anything. Build your first automation using Chapter 4, test it with the matrix in Chapter 6, and then use Chapter 10 for the rollout. Part V (Chapters 11 to 14) adds design tools, Part VI (Chapters 15 to 20) covers errors, tests, access, rollback, monitoring and cost, and Part VII (Chapters 21 and 22) gives four worked designs and exercises with answer keys. All businesses and figures in the worked examples are invented, and no automation or AI tool was run live to produce them.

## How to read the colour system

::: {.objectives}
::: {.box-title}
Learning objectives
:::

Gold: what you will be able to do by the end of the chapter.
:::

::: {.takeaway}
::: {.box-title}
Key takeaways
:::

Green: the points to keep, and practical examples.
:::

::: {.prompt}
::: {.box-title}
Prompt
:::

Purple: copy-ready AI prompts. Each is marked untested unless a test record is given.
:::

::: {.warning}
::: {.box-title}
Warning
:::

Red: risks, warnings and common mistakes.
:::

## Testing status of this edition

Prompts in this edition have **not** been run against live AI services. Each is marked untested. Record your own results in a simple table: prompt, tool, date, result, corrections made.

# Copyright and disclaimer

Copyright © 2026. All rights reserved. No part of this publication may be reproduced for resale. Personal use of the templates in this book is permitted. Author: Sharayu Gaigole.

General educational guidance. Platform features, plans and prices change; check each vendor's current documentation and price page on the day you decide. Data-protection, security and sector rules apply to any automation that handles personal or financial data; take professional advice where needed. This book was prepared with AI assistance and has not been reviewed by a security specialist, lawyer, accountant or other licensed professional; nothing in it is security, legal or data-protection advice.


::: {.part-royal}
# Chapter 1: What No-Code Automation Is

::: {.chapter-tag}
PART I · CHAPTER 1
:::

::: {.objectives}
::: {.box-title}
Learning objectives
:::

- Describe an automation as trigger, steps and output.
- Name what the owner must still do.
- Decide which steps need a person.
:::


No-code automation lets you connect business apps so that something happens automatically: a form submission creates a row in a spreadsheet, an invoice reminder is drafted when a payment is late, a new customer enquiry is routed to the right person. You design these connections in a visual builder instead of writing programming code. AI steps, such as classifying a message or drafting a reply, can sit inside the same flow.

No-code does not mean no design. Every automation still needs a clear purpose, reliable data, tests, error handling and an owner. Most failed no-code projects fail on these things, not on the visual builder.

## The three parts of every automation

1. **Trigger:** the event that starts the automation (a new row, an incoming email, a scheduled time, a form submission).
2. **Steps:** the actions in order, which may include lookups, conditions, AI steps and messages.
3. **Output:** the record created, the message sent or the file produced, and where it is logged.

Describe every automation in these three parts before you open any tool. If you cannot write the three parts in plain words, the design is not ready.

## What the owner must still do

- Decide the rule the automation applies (for example, "send reminders only to customers with an unpaid invoice older than seven days").
- Provide the data in a reliable form, or fix it first.
- Test the automation on realistic cases before switching it on.
- Watch the log, at least weekly, for failures.
- Switch off or change the automation when the process changes.

## The main kinds of task suited to no-code

- Moving information between two apps (form to sheet, sheet to document).
- Sending a standard message when a stated condition is met.
- Collecting and organising information for a person to review.
- Calling an AI step for a bounded task, such as labelling an enquiry from a fixed list.

Tasks that involve money movement, legal decisions or personal judgement need a human step, whether or not they are automated.

## A hypothetical example

*A hypothetical tutoring agency ("Study Route", a fictional name) wanted to stop copying enquiries from its website form into a spreadsheet by hand. The owner wrote the three parts: trigger (new form submission), steps (check required fields, add a row, send the owner a notification), output (row in the enquiry sheet, log entry). The design took an hour, and the first test found that the form allowed an empty phone field, which the owner then made required.*


::: {.checklist}
::: {.box-title}
Implementation checklist
:::


- [ ] Every automation is described as trigger, steps and output.
- [ ] I know which decisions stay with a person.
- [ ] The data source is reliable, or I know how it will be cleaned.
- [ ] I have time in my week to watch the log.

:::


::: {.warning}
::: {.box-title}
Warning: common mistakes
:::


- **Starting with the tool rather than the process.**
- **Automating a process nobody understands.**
- **No owner for the log.**

:::

::: {.endmatter}
::: {.takeaway}
::: {.box-title}
Key takeaways
:::

- No-code still needs design, data and tests.
- Describe every automation before opening a tool.
- Money and legal decisions keep a human step.
:::

::: {.assignment}
::: {.box-title}
Practical assignment
:::

Describe one process as trigger, steps and output, and mark every point where a person decides.
:::
:::
:::


::: {.part-royal}
# Chapter 2: The Data Map

::: {.chapter-tag}
PART I · CHAPTER 2
:::

::: {.objectives}
::: {.box-title}
Learning objectives
:::

- Build a data map with formats and conversion rules.
- Check the map by hand on ten records.
- Record unmapped values, do not guess.
:::


Every automation moves data from one place to another, and the most common cause of failure is data that does not match: a field called "phone" in one app and "mobile" in another, a date stored as text, an amount with a currency symbol that a calculation cannot read. A data map records each field, its source, its destination, and the rule that converts it. Building the map before the automation saves most of the debugging later.

## Build the map

For each automation, make a table:

| Source app | Source field | Format in source | Destination app | Destination field | Format required | Conversion rule | Required? |
|---|---|---|---|---|---|---|---|
| Form | Full name | Text | Sheet | Customer name | Text, trimmed | Trim spaces | Yes |
| Form | Enquiry date | Date and time | Sheet | Date received | YYYY-MM-DD | Convert to date only | Yes |
| Form | Budget | Dropdown text | Sheet | Budget band | One of four bands | Map to band code | No |

Fill every row before building. A field with no conversion rule is a field that will fail.

## Common conversion rules

- **Trim spaces** from text fields.
- **Standardise dates** to one format, with the time zone decided in advance.
- **Strip currency symbols** from amounts and store them as numbers, with the currency in its own field.
- **Map free text to a fixed list** using the list, not the tool's guess; record anything that does not fit as "unmapped".
- **Set a default** only where the owner has decided it is correct, and record the default in the map.

## Check the map with a sample

Take ten real records from the source and apply the map by hand. Write the destination values. Compare with what the automation produces in a test (Chapter 6). A mismatch means the map or the conversion rule is wrong.



::: {.prompt}
::: {.box-title}
Copy-ready prompt — untested in this environment
:::

```
Here is a data map (table below) and ten sample source records. For each record, apply the conversion rule for every field and write the destination value. Mark any field that cannot be converted under the rules as "UNMAPPED" with the field name. Do not guess. Map: [paste] Records: [paste]
Use synthetic or redacted data only: remove names, contact details and account numbers first.
```
:::



::: {.example}
::: {.box-title}
Practical example (hypothetical)
:::


*A hypothetical property-cleaning business ("Fresh Keys", a fictional name) built its map for a quote-request form. Applying the map by hand to ten records showed that the "postcode" field sometimes contained a city name. The map was updated so that the form asked for postcode in its own field, and the automation was not switched on until the sample passed.*

:::


::: {.checklist}
::: {.box-title}
Implementation checklist
:::


- [ ] Every field in the automation is in the data map.
- [ ] Every field has a format and a conversion rule.
- [ ] The map has been checked by hand on ten real records.
- [ ] Unmapped values are recorded, not guessed.

:::


::: {.warning}
::: {.box-title}
Warning: common mistakes
:::


- **Assuming two fields with similar names hold the same data.**
- **Dates without a time zone decision.**
- **Free text sent directly to fields that need a fixed list.**

:::

::: {.endmatter}
::: {.takeaway}
::: {.box-title}
Key takeaways
:::

- Fields that look similar may not hold the same data.
- Decide time zones and formats before building.
- Test the map on real records before the build.
:::

::: {.assignment}
::: {.box-title}
Practical assignment
:::

Build a data map for one form and apply it by hand to ten synthetic records.
:::
:::
:::


::: {.part-royal}
# Chapter 3: Design Cards

::: {.chapter-tag}
PART I · CHAPTER 3
:::

::: {.objectives}
::: {.box-title}
Learning objectives
:::

- Write a design card with its twelve fields.
- Write each step as a condition, action, data and log.
- Keep the card current.
:::


A design card is a one-page specification for an automation. It is written before building and updated after testing. It is what allows you, or someone else, to understand, change or switch off the automation later. Without a design card, an automation becomes a black box that works until it does not.

## The design card fields

1. **Name and purpose:** what the automation does, in one sentence, and why it is worth doing.
2. **Owner:** the named person responsible for the automation and its log.
3. **Trigger:** the exact event that starts it, and its frequency.
4. **Steps:** the actions in order, each with its condition.
5. **Data map:** a link to the map from Chapter 2.
6. **AI step (if any):** the task, the allowed labels or output format, the validation rule, and the human approval point (Chapter 5).
7. **Human approval points:** each step where a person must act before the next step runs.
8. **Errors and logs:** what happens when a step fails, where the log is kept, and who is alerted (Chapter 7).
9. **Test record:** the date of each test and its result (Chapter 6).
10. **Switch-off step:** how to stop the automation in under five minutes.
11. **Cost:** the number of runs per month and the cost basis (Chapter 8).
12. **Last review date.**

## Writing steps in plain words

Each step is written as: "When [condition], [action] using [data], and record [result] in [log]." Avoid vague steps such as "process the enquiry". A step that a person could not perform from the card is not clear enough.

## Keeping cards current

Update the card when a step changes, when a test fails, or when a platform changes its features. A card with a last-review date older than three months is marked for review.



::: {.prompt}
::: {.box-title}
Copy-ready prompt — untested in this environment
:::

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Write a design card in the twelve fields below for this automation: [describe trigger and steps in your own words]. Write each step in the form "When [condition], [action] using [data], and record [result] in [log]". Mark any field you cannot complete as TO CONFIRM. Do not add steps not described. Fields: [paste the twelve field names]
```
:::



::: {.example}
::: {.box-title}
Practical example (hypothetical)
:::


*A hypothetical bookshop ("Page Turn", a fictional name) wrote a design card for its special-order alert: when a special order arrives, notify the shop assistant and log it. The card's step list showed a missing condition: the alert also fired for orders cancelled before arrival. The condition was added and tested before use.*

:::


::: {.checklist}
::: {.box-title}
Implementation checklist
:::


- [ ] Every automation has a design card before it is built.
- [ ] Each step is written in plain words with its condition.
- [ ] Human approval points and the switch-off step are on the card.
- [ ] The card has a last-review date.

:::


::: {.warning}
::: {.box-title}
Warning: common mistakes
:::


- **Writing the card after building, from memory.**
- **Steps that describe outcomes rather than actions.**
- **No switch-off step.**

:::

::: {.endmatter}
::: {.takeaway}
::: {.box-title}
Key takeaways
:::

- The card is written before the build.
- Every step states its condition.
- Include a switch-off step.
:::

::: {.assignment}
::: {.box-title}
Practical assignment
:::

Write a design card for one synthetic automation, with every step in the required form.
:::
:::
:::


::: {.part-emerald}
# Chapter 4: Building Your First Automation

::: {.chapter-tag}
PART II · CHAPTER 4
:::

::: {.objectives}
::: {.box-title}
Learning objectives
:::

- Choose a small, low-risk first project.
- Build against a test copy only.
- Check the first live outputs by hand.
:::


Your first automation should be small, low-risk and useful. A good first project moves information from one place to another, sends one standard message, or collects data for a person to review. This chapter walks through the build method in general terms that apply to any no-code workflow builder, so that you can apply it to the tool you choose.

## Choose the first project

Pick a process that passes these tests:

- It happens at least weekly, so you will see results quickly.
- Its inputs come from one source with consistent data.
- Its output can be checked by a person in a few minutes.
- A mistake is annoying, not costly.

Good first projects include: adding form submissions to a sheet with a notification, creating a weekly summary from a sheet, and sending a standard reminder for a fixed date from a list.

## The build steps

1. **Write the design card** (Chapter 3), including the data map (Chapter 2).
2. **Create a test copy** of every source and destination you will use: a test sheet, a test form, a test mailbox. Never build against live customer data.
3. **Set the trigger** using the test source. Confirm the trigger fires once for one new record.
4. **Add each step in order.** After each step, run the flow with one record and check the output before adding the next step.
5. **Add conditions** from the design card, one at a time, and test each.
6. **Add the log step** so that every run records its outcome, even a failure.
7. **Add the approval point** if the card requires one.
8. **Run the full test matrix** (Chapter 6) before connecting the live source.

## Keep the first build simple

Resist the urge to add every idea at once. A first automation with four steps that works is worth more than a ten-step automation that fails in unknown ways.

## Going live

Switch from test to live only when all the tests on the card have passed. Start with the live source switched on for one day and check every output by hand. Then leave it running and check the log on the schedule in Chapter 7.

## Prompt: Check the build against the design card (untested in this environment)



::: {.prompt}
::: {.box-title}
Copy-ready prompt — untested in this environment
:::

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Here is my design card (below) and a description of the flow as I built it. Compare the two step by step. List each step on the card that is missing from the flow, each flow step that is not on the card, and each condition that differs. Do not suggest changes to the card. Card: [paste] Flow: [paste]
Mark any statement you cannot match to the input above as NOT IN INPUT.
```
:::



::: {.example}
::: {.box-title}
Practical example (hypothetical)
:::


*A hypothetical dog-walking service ("Walk Circle", a fictional name) built a first automation that added form bookings to a sheet and sent the owner a notification. The first test fired twice for one booking because the trigger was set to "new row or updated row". The owner changed the trigger to new rows only, retested, and then switched the live form on for one day with a manual check of every row.*

:::


::: {.checklist}
::: {.box-title}
Implementation checklist
:::


- [ ] The first project is small, weekly and low-risk.
- [ ] I built against a test copy, not live data.
- [ ] Each step was tested before the next was added.
- [ ] The live switch-on was checked by hand.

:::


::: {.warning}
::: {.box-title}
Warning: common mistakes
:::


- **Building against live customer data.**
- **Adding many steps before testing any.**
- **Switching on live without a manual check of the first outputs.**

:::

::: {.endmatter}
::: {.takeaway}
::: {.box-title}
Key takeaways
:::

- Test each step with one record before the next.
- Never build against live data.
- Check the first week's outputs by hand.
:::

::: {.assignment}
::: {.box-title}
Practical assignment
:::

Plan the first build with its test copy, step order and manual check, and record the result of the first test run.
:::
:::
:::


::: {.part-emerald}
# Chapter 5: AI Steps with Validation

::: {.chapter-tag}
PART II · CHAPTER 5
:::

::: {.objectives}
::: {.box-title}
Learning objectives
:::

- Give each AI step one bounded task and a fixed output.
- Validate every AI output with a rule.
- Place approval points before customer or money actions.
:::


An AI step is a point in an automation where a language model reads some input and returns an output: a label, an extracted field, a summary or a draft message. Used well, it handles messy text that rules cannot. Used carelessly, it returns plausible output that the next step treats as fact. This chapter sets the rules for AI steps: bounded tasks, fixed output formats, validation after every AI step, and a human approval point where the output affects a person or money.

## Bounded tasks

Give each AI step one narrow task with a fixed output. Good examples:

- Label an enquiry as one of five categories.
- Extract the date and amount from a receipt into named fields.
- Draft a reminder from a template and the fields provided.

Poor examples: "decide what to do with this customer", "write whatever the customer needs", "summarise everything". These have no limits to validate against.

## Fixed output formats

Ask for output in a fixed structure the next step can read: a single label from a list, a JSON object with named fields, or a table with set columns. Free-form output makes validation impossible.



::: {.prompt}
::: {.box-title}
Copy-ready prompt — untested in this environment
:::

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Classify the enquiry below into exactly one label from this list: [label list]. Return only the label. If none fits, return OTHER. Enquiry: [paste]
Mark any statement you cannot match to the input above as NOT IN INPUT.
```
:::


## Validation after every AI step

Validation is a rule the automation applies to the output before it uses it:

- **Allowed values:** the label must be in the list; otherwise route to a review queue.
- **Presence:** required fields must be present and non-empty.
- **Format:** dates, numbers and emails must match their format.
- **Consistency:** an extracted total must equal the sum of its extracted lines, where both exist.

When validation fails, the item goes to a review queue with the reason, not to the next step. This is the main protection against confident errors.

## Approval points

Put a human approval point before any AI output that:

- sends a message to a customer;
- changes a record that affects money or a commitment;
- makes a decision about a person.

The approval step shows the output next to its source, so the approver can check it in seconds.

## Testing AI steps

Test an AI step with at least twenty real examples, including unclear ones, and record the output for each. Count the correct, incorrect and unclear results. Set the rule for when the step is trusted (for example, no incorrect results in the last fifty items, with unclear items routed to review). Repeat the test after any change to the prompt or the model.


::: {.example}
::: {.box-title}
Practical example (hypothetical)
:::


*A hypothetical car-repair garage ("Bay Two", a fictional name) used an AI step to label incoming service requests as brakes, engine, electrical, bodywork, or other. In the first test of 30 requests, 26 were labelled correctly, 2 were incorrect, and 2 were marked unclear. The garage routed unclear items and incorrect-risk items to the manager's review, and kept the step for labels only.*

The counts belong to this hypothetical example.

:::


::: {.checklist}
::: {.box-title}
Implementation checklist
:::


- [ ] Each AI step has one bounded task and a fixed output format.
- [ ] Validation runs after every AI step, with a review queue.
- [ ] Approval points are placed before any customer or money action.
- [ ] The step is tested on at least twenty examples, with the results recorded.

:::


::: {.warning}
::: {.box-title}
Warning: common mistakes
:::


- **Letting unvalidated AI output move to the next step.**
- **Open-ended tasks with no limits.**
- **Testing only the easy examples.**

:::

::: {.endmatter}
::: {.takeaway}
::: {.box-title}
Key takeaways
:::

- Open-ended AI tasks cannot be validated.
- Validation failures go to a review queue, never onward.
- Test the step on at least twenty examples.
:::

::: {.assignment}
::: {.box-title}
Practical assignment
:::

Write one bounded AI step with its validation rules, and test it on twenty synthetic examples recording correct, incorrect and unclear results.
:::
:::
:::


::: {.part-emerald}
# Chapter 6: The Testing Matrix

::: {.chapter-tag}
PART II · CHAPTER 6
:::

::: {.objectives}
::: {.box-title}
Learning objectives
:::

- Run the eight standard test cases.
- Write expected results before each run.
- Re-run the whole matrix after any fix.
:::


A testing matrix is a list of cases, each with an input, an expected result and a recorded actual result. It is the difference between an automation you trust and one you hope works. This chapter sets out the standard cases for every automation, how to run them without writing code, and how to decide when an automation is ready to go live.

## The standard cases

Every automation is tested with these eight cases, at minimum:

| # | Case | Input | Expected result |
|---|---|---|---|
| 1 | Normal case | A complete, valid record | Every step runs; output as designed |
| 2 | Missing required field | A record without a required field | Record goes to the exception route; no output sent |
| 3 | Wrong format | A date or amount in an unexpected format | Conversion applied, or exception route |
| 4 | Duplicate | The same record sent twice | Only one output; duplicate logged |
| 5 | Edge value | Zero, the largest allowed value, empty text | Behaves as designed |
| 6 | Unexpected label or value | A value not on any fixed list | Review route; not guessed |
| 7 | Human route | A case the card says needs approval | Approval requested; nothing sent |
| 8 | Forced failure | A connection turned off for one step | Failure logged; alert sent; no partial output |

Add cases for each condition on the design card.

## Running the matrix

1. Prepare the test records in the test copy of the sources.
2. Write the expected result for each case in the matrix before running it.
3. Run each case once. Record the actual result, the time and the run identifier.
4. Mark each case PASS or FAIL. Do not mark a case PASS if any part of the expected result is missing.
5. Fix each failure, then re-run the whole matrix, not just the failed case.

## The go-live rule

An automation goes live only when every case has passed on the current version of the design card and the flow. Record the date and version. Any change to the flow restarts the matrix.



::: {.prompt}
::: {.box-title}
Copy-ready prompt — untested in this environment
:::

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Here is my testing matrix (below) with expected and actual results. For each case, state PASS or FAIL. Mark a case FAIL if any part of the expected result is missing from the actual result. Do not interpret causes. Matrix: [paste]
Return the answer as short labelled sections, in plain text.
```
:::



::: {.example}
::: {.box-title}
Practical example (hypothetical)
:::


*A hypothetical dental-practice booking assistant ("Chairside", a fictional name) ran the matrix before go-live. Case 4 (duplicate) failed: the same booking request was added twice when the form was submitted twice. The owner added a check on the request identifier, re-ran all eight cases, and all passed. The live switch-on was made the following day.*

:::


::: {.checklist}
::: {.box-title}
Implementation checklist
:::


- [ ] All eight standard cases are in the matrix.
- [ ] Expected results are written before each run.
- [ ] Failures are fixed and the whole matrix is re-run.
- [ ] The go-live date and version are recorded.

:::


::: {.warning}
::: {.box-title}
Warning: common mistakes
:::


- **Testing only the normal case.**
- **Re-running only the failed case after a fix.**
- **Going live with a failed case explained away.**

:::

::: {.endmatter}
::: {.takeaway}
::: {.box-title}
Key takeaways
:::

- A failed case is never explained away.
- Expected results are written before the run.
- The go-live date and version are recorded.
:::

::: {.assignment}
::: {.box-title}
Practical assignment
:::

Run the eight standard cases on a synthetic automation and record expected and actual results.
:::
:::
:::


::: {.part-orange}
# Chapter 7: Errors, Logs and Alerts

::: {.chapter-tag}
PART III · CHAPTER 7
:::

::: {.objectives}
::: {.box-title}
Learning objectives
:::

- Set exception, retry and alert routes.
- Write log lines with record identifiers.
- Run the weekly log check.
:::


Automations fail. A connection drops, a field changes name, a customer enters an unexpected value, or an external service is unavailable. The difference between a manageable failure and a serious one is whether anyone knows it happened, what it affected, and how to recover. This chapter sets out the error routes, the log standard, the alert rule, and the weekly check that keeps failures visible.

## Three error routes

Every automation has three routes for problems:

1. **Exception route:** records that fail validation go to a list for a person to fix. Nothing is sent or changed for them.
2. **Retry route:** temporary failures (a service unavailable) are retried a fixed number of times, with the wait between tries written down.
3. **Alert route:** any failure that is not resolved by the first two routes sends an alert to the named owner.

## The log standard

Every run writes one log line with: run identifier, date and time, automation name and version, trigger record identifier, outcome (success, exception, retried, failed), the step that failed (if any), and the message text for the failure. Logs are kept for the period your record rules require.

Logs must not contain full customer data where a record identifier is enough. Use identifiers in logs and keep personal data in the source system.

## The alert rule

An alert should be sent when:

- an automation fails and is not retried successfully;
- the exception queue has more items than a threshold you set;
- an automation has not run when it should have.

Write the alert message in one line that names the automation, the time and the record identifier. An alert that cannot be acted on is noise.

## The weekly check

Once a week, the owner reviews: the number of runs, the number of exceptions and failures, the oldest unresolved exception, and any automation that did not run on schedule. Record the check in the log, with the date and the initials of the person who did it.



::: {.prompt}
::: {.box-title}
Copy-ready prompt — untested in this environment
:::

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
From this run log for the last seven days (run ID, automation, outcome, step), produce a summary table: total runs per automation, count of success, exception, retried and failed outcomes, and the rate of each (show arithmetic). List any automation with no run in the period. Log: [paste]
```
:::



::: {.example}
::: {.box-title}
Practical example (hypothetical)
:::


*A hypothetical wedding-stationery shop ("Ink & Vow", a fictional name) had an automation that emailed order confirmations. The weekly log check showed three failed runs in one week, all with the same step error: the email service rejected messages with an empty subject. The owner added a default subject, re-ran the three failed records from the exception route, and set an alert for any future failure.*

:::


::: {.checklist}
::: {.box-title}
Implementation checklist
:::


- [ ] Every automation has exception, retry and alert routes.
- [ ] Log lines follow the standard, and use record identifiers.
- [ ] Alerts name the automation, time and record.
- [ ] The weekly check is recorded.

:::


::: {.warning}
::: {.box-title}
Warning: common mistakes
:::


- **Failures that are not logged.**
- **Alerts with no named recipient.**
- **Retrying a failure that needs a person to fix.**

:::

::: {.endmatter}
::: {.takeaway}
::: {.box-title}
Key takeaways
:::

- Alerts name the automation, time and record.
- Logs hold identifiers rather than personal data.
- Visible failures are fixed; silent ones are the danger.
:::

::: {.assignment}
::: {.box-title}
Practical assignment
:::

Design the three routes and the log format for one synthetic automation, and summarise a synthetic week of runs.
:::
:::
:::


::: {.part-orange}
# Chapter 8: Credentials and Running Cost

::: {.chapter-tag}
PART III · CHAPTER 8
:::

::: {.objectives}
::: {.box-title}
Learning objectives
:::

- Apply the credentials rules.
- Calculate running cost from runs and billable steps.
- Record the price source and date.
:::


Two things are easy to overlook when building no-code automations: the access the automation has to your accounts, and the cost it adds every month. This chapter sets out the rules for connecting accounts safely, and a method for calculating running cost from the number of runs and steps, using the price page of the platform you use.

## Credentials rules

- Connect each app using the account type and permissions the automation needs, not your administrator login.
- Use a dedicated service account where the platform and your policy allow it, so that the automation's access can be reviewed and removed separately.
- Store passwords and keys only in the platform's secure connection store. Never paste them into a sheet, a design card, a prompt or a chat with an AI tool.
- Review the list of connected accounts each quarter, and remove any that are no longer used.
- When a person who set up an automation leaves, reassign ownership and rotate the connections they created.

## Running cost arithmetic

Many platforms charge by runs, tasks, operations or executions. The unit differs, so read your platform's current definition on its price page and record the date. Then calculate:

**Monthly units = runs per month × billable steps per run**

**Monthly cost = monthly units ÷ units included in plan × plan price, or the overage rate on units above the included amount**

Keep the calculation with the design card. Recalculate when the plan, the volume or the number of steps changes.

The worksheet in this package (EB009_cost_and_test_log.xlsx) includes a cost calculator with the formulas. Enter your platform's own figures; the book does not provide any.



::: {.prompt}
::: {.box-title}
Copy-ready prompt — untested in this environment
:::

```
For this automation: runs per day [number], days per month [number], billable steps per run [number, as the platform defines a billable step]. Included units in my plan [number], plan price [amount], overage rate per unit [amount]. Calculate monthly units, units above the included amount, and monthly cost. Show arithmetic. Do not assume any figure not given.
Return the answer as short labelled sections, in plain text.
```
:::


## Cost and value

Compare the monthly cost with the time saved, using the measured time from before and after, net of the checking time. An automation that costs more in platform fees than it saves in time is a decision to review, not automatically to switch off, because it may reduce errors. Record the reason in the decision log.


::: {.example}
::: {.box-title}
Practical example (hypothetical)
:::


*A hypothetical accountancy-admin service ("Ledger Lane", a fictional name) calculated the monthly units for its document-filing automation: 20 documents a day, 22 working days, 4 billable steps per document, giving 1,760 units a month. The owner read the plan's included units and overage rate on the vendor's page on the day of the calculation and recorded both with the date. The calculation showed the plan's included units were enough for the current volume.*

The volume figures belong to the example only.

:::


::: {.checklist}
::: {.box-title}
Implementation checklist
:::


- [ ] Each connection uses the minimum access needed.
- [ ] No credentials appear in documents, sheets, prompts or chats.
- [ ] Connected accounts are reviewed quarterly.
- [ ] Running cost is calculated from the platform's current definitions, with the date.

:::


::: {.warning}
::: {.box-title}
Warning: common mistakes
:::


- **Using an administrator login for every connection.**
- **Pasting keys into a sheet to share a design.**
- **Guessing a platform's billing unit.**

:::

::: {.endmatter}
::: {.takeaway}
::: {.box-title}
Key takeaways
:::

- Use the minimum access each connection needs.
- No credentials in documents, sheets or prompts.
- Confirm billing units on the vendor's own price page.
:::

::: {.assignment}
::: {.box-title}
Practical assignment
:::

Calculate the monthly units and cost for one synthetic automation using the worksheet, with example inputs labelled as examples.
:::
:::
:::


::: {.part-orange}
# Chapter 9: Change Control and Maintenance

::: {.chapter-tag}
PART III · CHAPTER 9
:::

::: {.objectives}
::: {.box-title}
Learning objectives
:::

- Run the change routine: write, copy, test, approve, deploy, watch, close.
- Keep versions so a restore is possible.
- Set the maintenance schedule.
:::


An automation that works today will need changing: a form gets a new field, a supplier changes its file format, a plan changes its limits, a staff member wants one more step. Each change is a risk, because it can break something that was working. Change control is a simple routine that makes changes safe: every change is written, tested, approved and logged, and the previous version can be restored.

## The change routine

1. **Request:** the change is written on the design card's change log, with the reason and the owner's approval.
2. **Change copy:** the change is made on a copy of the automation, not on the live version.
3. **Test:** the matrix from Chapter 6 is re-run in full.
4. **Approve:** the owner approves the change in writing, with the date and the test record.
5. **Deploy:** the change replaces the live version. The previous version is kept.
6. **Watch:** the log is checked daily for three working days after the change.
7. **Close:** the change log entry is marked complete, with the outcome.

## Versions

Give each version a number and keep the previous version, either as a copy or as the platform's version history. Restoring a previous version should take minutes, and should be tested once.

## Maintenance schedule

- **Weekly:** log check (Chapter 7).
- **Monthly:** review the exception queue, the running cost and the count of runs against plan.
- **Quarterly:** review credentials (Chapter 8), the design cards and the test matrix, and retire any automation no longer needed.
- **When a source or destination changes:** re-run the matrix before the next live run.

## When to stop or hand over

Stop an automation when its process has ended, when its error rate stays above the level you set after two changes, or when its running cost exceeds its value by a margin you have agreed. If the process has become complex enough to need a developer, hand the design card to one, and keep the matrix and the log.



::: {.prompt}
::: {.box-title}
Copy-ready prompt — untested in this environment
:::

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Here is a change request for this automation (below), its current design card and the matrix results. Summarise: what changes in the steps, which matrix cases must be re-run, and what the owner must approve. Do not approve or deploy anything. Request: [paste] Card: [paste] Matrix: [paste]
Mark any statement you cannot match to the input above as NOT IN INPUT.
Return the answer as short labelled sections, in plain text.
```
:::



::: {.example}
::: {.box-title}
Practical example (hypothetical)
:::


*A hypothetical pet-grooming booking business ("Groom Diary", a fictional name) changed its confirmation automation to add a new appointment field. The owner made the change on a copy, re-ran all eight cases, and found that the duplicate case failed because the new field was not part of the duplicate check. The check was updated, the full matrix re-run and passed, and the change was approved and deployed.*

:::


::: {.checklist}
::: {.box-title}
Implementation checklist
:::


- [ ] Every change is written, copied, tested, approved and logged.
- [ ] The previous version is kept and its restoration has been tested.
- [ ] The maintenance schedule is in the calendar.
- [ ] Stop and hand-over rules are written.

:::


::: {.warning}
::: {.box-title}
Warning: common mistakes
:::


- **Editing the live automation directly.**
- **Re-running only the changed step.**
- **No record of who approved a change.**

:::

::: {.endmatter}
::: {.takeaway}
::: {.box-title}
Key takeaways
:::

- Never edit the live automation directly.
- Re-run the full matrix after any change.
- Write stop and hand-over rules.
:::

::: {.assignment}
::: {.box-title}
Practical assignment
:::

Write one change request for a synthetic automation with the matrix cases that must be re-run.
:::
:::
:::


::: {.part-navy}
# Chapter 10: Rollout and the Automation Portfolio

::: {.chapter-tag}
PART IV · CHAPTER 10
:::

::: {.objectives}
::: {.box-title}
Learning objectives
:::

- Run the 90-day rollout for the first automation.
- Keep a portfolio register.
- Review the portfolio quarterly.
:::


Automation is most useful as a portfolio: a set of automations, each with a design card, a test record and an owner, managed together. This final chapter sets out a 90-day rollout that adds automations one at a time, and a portfolio review that decides what to keep, change or retire.

## The 90-day rollout

- **Days 1–20:** map three to five processes (Chapter 1). Choose the first project (Chapter 4). Write the data map and design card (Chapters 2–3).
- **Days 21–45:** build the first automation on a test copy. Run the matrix (Chapter 6). Go live with a manual check of every output for the first week.
- **Days 46–75:** add the AI step to one automation if the process needs it, following Chapter 5. Set up the error routes and alerts (Chapter 7). Start the weekly log check.
- **Days 76–90:** complete the first portfolio review. Choose the second automation from the map, and repeat the method.

Exit check at day 90: at least one automation is live with a passing matrix, its log is checked weekly, its running cost is calculated, and its design card has a review date.

## The portfolio register

Keep one register with a line per automation: name, purpose, owner, status (testing, live, paused, retired), design card location, last matrix date, last log check, monthly running cost, and the decision for the next review.

## The portfolio review

Review the register each quarter with four questions:

1. Is the automation still used by the process it serves?
2. Is its error rate within the limit on its card?
3. Is its running cost justified by the time saved, measured against the baseline?
4. Are its credentials and owner still correct?

Each automation receives one decision: keep, change, pause or retire. Record the decision and its reason.



::: {.prompt}
::: {.box-title}
Copy-ready prompt — untested in this environment
:::

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
From this portfolio register (below), produce a one-page review table: automation, status, error rate (from the log totals), monthly running cost, measured time saved per month, and a suggested decision category (keep, change, pause, retire) with the reason from the data given. The owner decides. Register: [paste]
Mark any statement you cannot match to the input above as NOT IN INPUT.
```
:::



::: {.example}
::: {.box-title}
Practical example (hypothetical)
:::


*A hypothetical events-hire business ("Stage Crew", a fictional name) completed the 90-day rollout with two live automations: enquiry intake and availability confirmation. The first portfolio review found that the availability confirmation had a higher exception rate than the intake, because one calendar field used free text. The owner changed the field to a fixed list, re-ran the matrix, and kept the automation.*

:::

## Where to go next

Chapters 11 to 22 add working tools for each stage: choosing what to automate (Chapter 11), mapping a process (12), trigger and action patterns (13), validation rules (14), errors and alerts (15), test plans (16), permissions and secrets (17), rollback and logs (18), the weekly review (19), cost and payback (20), four worked designs (21) and exercises (22). Appendix C holds blank templates.

## Closing note

No-code automation is a set of ordinary business disciplines applied to workflows: clear purpose, clean data, tests, controls, costs and review. The tools will change. The method in this book is designed to outlast any single product.

::: {.endmatter}
::: {.takeaway}
::: {.box-title}
Key takeaways
:::

- Add one automation at a time.
- Each automation has an owner, a matrix and a log.
- Keep, change, pause or retire, with a reason.
:::

::: {.assignment}
::: {.box-title}
Practical assignment
:::

Create a portfolio register with one row per automation and record the quarter's decision for each.
:::
:::
:::


::: {.part-emerald}
# Chapter 11: Choosing What to Automate

::: {.chapter-tag}
PART V · CHAPTER 11
:::

::: {.objectives}
::: {.box-title}
Learning objectives
:::

- Score processes on frequency, rule clarity, data readiness, error safety and value.
- Apply a written gate before building.
- Explain why a score starts a discussion and does not end it.
:::


Chapters 1 to 10 gave you the method for one automation. The harder question comes before it: with a dozen jobs that could be automated, which one first, which later, and which not at all? Part V adds tools for design, and this chapter gives the first of them, a scoring method you can run in an hour with a pencil or a spreadsheet. Every business name, number and score in this chapter is invented to show the arithmetic. They are not benchmarks and they are not measurements of any real business.

## Four questions and a gate

For each candidate process, answer four things on a scale of 1 to 5.

- **F, frequency.** How often does it happen? 1 is a few times a year; 5 is several times a day.
- **R, rule clarity.** Could you write the rule on one page so that a stranger would get the same answer? 1 is "it depends on my judgement"; 5 is a plain if-then rule.
- **D, data readiness.** Is the input already in a structured place with consistent values? 1 is scattered messages and paper; 5 is a form or sheet with required fields.
- **S, error safety.** If the automation gets one case wrong and nobody notices for a week, how bad is it? 5 means a cheap, visible, easily reversed mistake. 1 means money moves, a customer is wrongly refused, or a legal or personal-data issue follows.

A fifth number is computed, not guessed. **V, value band.** Multiply runs per month by minutes per run to get minutes a month. Then use the bands: under 60 minutes is 1; 60 to 179 is 2; 180 to 479 is 3; 480 to 959 is 4; 960 or more is 5. Use your own measured minutes where you have them, and a stated estimate where you do not.

The **score** is a weighted sum, with weights written down before you score: F x 1, R x 2, D x 2, S x 2, V x 1, for a maximum of 40. The weights say that clear rules, ready data and safe errors matter more than raw volume. Change the weights if your situation differs, but change them before you look at the results.

Then apply the **gate**, in this order:

1. If S is 2 or lower, the verdict is **Keep with a person**, whatever the score. An automation may still prepare information, but a person decides and acts.
2. Otherwise, if R or D is below 3, the verdict is **Fix first**: clarify the rule or clean the data, then score again.
3. Otherwise, a score of 33 or more is **Build now**, and anything lower is **Later**.

The 33-point line is an example; set yours so that no more than two or three processes land in "Build now" at once, because the 90-day plan in Chapter 10 adds one automation at a time.

## Ten processes, scored

The table scores ten invented processes for an invented business. The minutes columns come from the runs and minutes in the note below the table; the scores come from the weights above and were computed by a script, then spot-checked by hand.

| Process | Minutes a month | Value band | F | R | D | S | Score of 40 | Verdict |
|----------------------|-----------:|:--------:|:----:|:----:|:----:|:----:|---------:|--------------|
| Website enquiry to enquiry sheet | 960 | 5 | 5 | 5 | 4 | 4 | 36 | Build now |
| Invoice reminder when 7 days overdue | 360 | 3 | 4 | 5 | 4 | 3 | 31 | Later |
| File scanned documents into client folders | 880 | 4 | 5 | 4 | 3 | 4 | 31 | Later |
| Booking confirmation message | 540 | 4 | 5 | 5 | 4 | 3 | 33 | Build now |
| Weekly sales summary from the order sheet | 180 | 3 | 2 | 4 | 4 | 4 | 29 | Later |
| Label support emails by topic (AI step) | 450 | 3 | 5 | 3 | 3 | 3 | 26 | Later |
| Approve a refund | 250 | 3 | 3 | 2 | 3 | 1 | 18 | Keep with a person |
| Update stock counts from supplier file | 400 | 3 | 3 | 4 | 2 | 3 | 24 | Fix first |
| Onboard a new employee (accounts and access) | 270 | 3 | 1 | 3 | 3 | 1 | 18 | Keep with a person |
| Post-event thank-you email | 150 | 2 | 3 | 5 | 5 | 4 | 33 | Build now |

Inputs behind the first column, in the order shown: runs per month times minutes per run were 240 x 4, 60 x 6, 440 x 2, 180 x 3, 4 x 45, 300 x 1.5, 25 x 10, 20 x 20, 3 x 90 and 30 x 5.

Check one row by hand. "Website enquiry to enquiry sheet" has F=5, R=5, D=4, S=4. Its 240 runs of 4 minutes make 960 minutes, which is value band 5. The score is 5x1 + 5x2 + 4x2 + 4x2 + 5x1 = 5 + 10 + 8 + 8 + 5 = 36 of 40, and it passes both gates, so the verdict is Build now. Check another: "Approve a refund" has S=1, so the gate returns Keep with a person before the score (18 of 40) is even considered.

Result of the rule on these ten: 3 Build now, 4 Later, 1 Fix first, 2 Keep with a person.

## What the scores do and do not tell you

The scores put a conversation on paper. They do not prove that a process is a good automation. Three cautions follow.

**The inputs are opinions.** Two people can give the same task a 3 and a 5 for rule clarity. Score together, and write one sentence of reason beside any 1, 2 or 5.

**Small changes can move a process across the line.** In the example, "Invoice reminder" and "File scanned documents" each score 31 of 40, two points under the line, while "Booking confirmation" and the thank-you email score 33 and sit on it. One point on one question would reorder them. A process within two or three points of the line is a judgement call; look at the reasons, not the number.

**A high score does not remove the need for the other chapters.** A "Build now" process still needs a data map (Chapter 2), a design card (Chapter 3) and the full test matrix (Chapter 6).

## Prompt: turn a rough list into a scoring sheet



::: {.prompt}
::: {.box-title}
Copy-ready prompt — untested in this environment
:::

```
Input safety: use synthetic or redacted text only. Do not paste names, contact details, account numbers or passwords.
Below is my list of business processes, each with runs per month and minutes per run. Make a table with one row per process and these columns: process, minutes per month (runs x minutes), and value band using these bands: under 60 = 1, 60 to 179 = 2, 180 to 479 = 3, 480 to 959 = 4, 960 or more = 5. Show the arithmetic for each row. Leave the F, R, D and S columns empty for me to fill in. Mark any row with a missing number as MISSING INPUT. Do not guess any number. List: [paste]
```
:::



::: {.example}
::: {.box-title}
Practical example (hypothetical)
:::


*An invented dental-lab office ("Bright Cast", a fictional name) scored "Invoice reminder when 7 days overdue" as S=3, because a reminder sent to a customer who has already paid is embarrassing but easily corrected. The office manager argued for S=2, because one wrong reminder to a large customer could cost goodwill. At S=3 the process scores 31 and lands in Later; at S=2 the gate sends it to Keep with a person. Either way it is not built first. They wrote down a middle path: start with the thank-you email and the enquiry sheet, and revisit the reminder as a draft that a person approves (Chapter 5) once those have four weeks of logged errors. The score did not settle the matter; it showed exactly what they disagreed about.*

:::


::: {.checklist}
::: {.box-title}
Implementation checklist
:::


- [ ] The scoring weights and the gate are written before any process is scored.
- [ ] Minutes a month come from measured or clearly estimated runs and minutes.
- [ ] Every process with S of 2 or lower is marked Keep with a person.
- [ ] No more than two or three processes are marked Build now at one time.
- [ ] Every 1, 2 and 5 has a one-sentence reason.

:::


::: {.warning}
::: {.box-title}
Warning: common mistakes
:::


- **Scoring the exciting process instead of the repeated one.**
- **Moving the line after seeing the results.**
- **Treating a computed score as more reliable than the opinions behind it.**

:::

::: {.endmatter}
::: {.takeaway}
::: {.box-title}
Key takeaways
:::

- Write the weights and the gate before scoring.
- Safety gates come before scores.
- Choose two or three processes at a time, not ten.
:::

::: {.assignment}
::: {.box-title}
Practical assignment
:::

Score ten of your own processes with the book's weights, apply the gate, and write one sentence of reason for every 1, 2 and 5.
:::
:::
:::


::: {.part-emerald}
# Chapter 12: Mapping the Process Before You Build

::: {.chapter-tag}
PART V · CHAPTER 12
:::

::: {.objectives}
::: {.box-title}
Learning objectives
:::

- Record who, action, touch time and wait for each step of a real case.
- Compute cycle time and touch share.
- Redraw the process with the automation and keep human decisions.
:::


An automation copies a process. If the process is unclear, the automation will be a fast, quiet version of the confusion. A process map is a plain list of who does what, in what order, with how long each step takes and how long the work then waits. It takes an hour for a small process. It is the best evidence you will have for what to automate, and the baseline you will compare against later. The business and the figures in this chapter are invented for illustration.

## What to write down

Walk through the last real case with the person who did it, not the case as the procedure document says it should go. For each step write:

- **Who** acts: a person's role, a customer, or an app.
- **Action:** one verb and one object ("copies details into the sheet").
- **Touch time:** minutes of hands-on work, in whole minutes, from a short observation or the person's honest estimate.
- **Wait before:** minutes the work sat before this step began. Waiting is usually the larger number.
- **Where the data lives** at that point, and any decision made.

Three more things to mark on the map: each **handoff** (the work changes hands), each **decision** (somebody chooses between paths), and each **copy** (the same data typed or pasted into a second place). Copies are the most common source of errors that automation removes.

## The as-is map: an enquiry for a hire business

The invented business takes enquiries through a website form. The table is one real-looking case, not an average. The times are the minutes recorded for that case.

| No | Who | Action | Touch (min) | Wait before (min) |
|------:|-------------|------------------------------|--------------:|----------:|
| 1 | Customer | Submits the website enquiry form | 0 | 0 |
| 2 | Office | Notices the form email, opens it | 2 | 95 |
| 3 | Office | Copies details into the enquiry sheet | 6 | 0 |
| 4 | Office | Checks diary for the requested date | 3 | 0 |
| 5 | Owner | Reads the sheet row, decides if it fits | 4 | 240 |
| 6 | Office | Writes and sends the reply | 8 | 0 |
| 7 | Customer | Reads and answers | 0 | 720 |
| 8 | Office | Updates the sheet status | 2 | 0 |

Add the columns. Touch time: 0 + 2 + 6 + 3 + 4 + 8 + 0 + 2 = 25 minutes. Waiting: 0 + 95 + 0 + 0 + 240 + 0 + 720 + 0 = 1055 minutes. The cycle time from form to the customer's answer is 25 + 1055 = 1080 minutes, about 18 hours. Touch time is 25 / 1080 = 2.3% of the cycle. The customer's own thinking time (720 minutes) is outside the business's control, so the figure that matters most is the time until the reply is sent, which is steps 1 to 6: 2 + 95 + 6 + 3 + 4 + 240 + 8 = 358 minutes, just under six hours.

Two things stand out. First, 95 minutes passed before anybody noticed the form email, and 240 more before the owner looked at the row. Neither wait is work. An automation that adds the row and notifies the owner removes the copying (steps 3 and 8's update) and shortens the first wait. Second, the owner's decision in step 5 is a human judgement: whether the enquiry fits. It stays a human step.

## The to-be map

Redraw the same process with the automation in place, using the same columns. The waits you cannot change (the owner's reading time) are kept as they were, not wished away. The one-minute wait in step 2 is an assumption: how quickly your tool notices a new form entry depends on the tool and its settings, so read your tool's documentation and measure it in testing.

| No | Who | Action | Touch (min) | Wait before (min) |
|------:|---------------|-------------------------------|------------:|----------:|
| 1 | Customer | Submits the form | 0 | 0 |
| 2 | Automation | Adds the sheet row, checks required fields, notifies the owner | 0 | 1 |
| 3 | Owner | Reads the row, marks fits / does not fit | 4 | 240 |
| 4 | Automation | Drafts the reply from the template; waits for approval | 0 | 0 |
| 5 | Office | Reads the draft, edits, approves | 3 | 60 |
| 6 | Automation | Sends the reply and updates the status | 0 | 0 |

Touch time to-be: 0 + 0 + 4 + 0 + 3 + 0 = 7 minutes. Waiting: 1 + 240 + 60 = 301 minutes. Time until the reply is sent: 7 + 301 = 308 minutes, against 358 before, a change driven mostly by the assumed shorter first wait. The staff touch time falls from 25 to 7 minutes per enquiry, a difference of 18 minutes. At 240 enquiries a month that is 240 x 18 / 60 = 72 hours a month before subtracting the checking time (Chapter 20 shows how to net it off). The count of handoffs is 5 before and 5 after: automation does not remove the owner's decision or the approval, only the copying.

## From the map to the design card

Each row of the to-be map becomes one step on the design card (Chapter 3) in the form "When [condition], [action] using [data], and record [result] in [log]". Each place where data is copied becomes a row in the data map (Chapter 2). Each decision stays as a human approval point, or becomes an explicit rule only if you can write it so a stranger reaches the same answer.

## Prompt: turn notes into a step table



::: {.prompt}
::: {.box-title}
Copy-ready prompt — untested in this environment
:::

```
Input safety: use synthetic or redacted text only. Do not paste names, contact details or account numbers.
Below are my notes on one process. Turn them into a table with columns: number, who, action (one verb and one object), touch minutes, wait minutes before the step, and decision or copy marked yes or no. Use only what the notes say. Mark any missing time as MISSING and do not guess it. After the table, add the totals of touch minutes and wait minutes and show the arithmetic. Notes: [paste]
```
:::



::: {.example}
::: {.box-title}
Practical example (hypothetical)
:::


*A hypothetical garden-centre office ("Green Row", a fictional name) mapped its special-order process and found a step nobody had listed: an assistant re-typed each order into a second sheet kept "for the van driver". The second sheet was the cause of two wrong-quantity deliveries in a quarter. The fix needed no tool: the driver's list became a filtered view of the first sheet, and the typing step disappeared before anything was automated.*

:::


::: {.checklist}
::: {.box-title}
Implementation checklist
:::


- [ ] The map follows a real recent case, not the written procedure.
- [ ] Every step has a who, one action, a touch time and a wait before it.
- [ ] Handoffs, decisions and copies are marked.
- [ ] Totals are added and the arithmetic is written down.
- [ ] The to-be map keeps human decisions and unchangeable waits as they were.

:::


::: {.warning}
::: {.box-title}
Warning: common mistakes
:::


- **Mapping the procedure document instead of what happens.**
- **Counting only touch time and ignoring waits.**
- **Assuming the tool will react instantly without measuring it.**

:::

::: {.endmatter}
::: {.takeaway}
::: {.box-title}
Key takeaways
:::

- Waiting is usually larger than working.
- Map what happened, not the procedure.
- Copies and handoffs mark where automation helps.
:::

::: {.assignment}
::: {.box-title}
Practical assignment
:::

Map one real process from its last case, add up touch and wait time, and draw the to-be map.
:::
:::
:::


::: {.part-emerald}
# Chapter 13: Trigger and Action Patterns

::: {.chapter-tag}
PART V · CHAPTER 13
:::

::: {.objectives}
::: {.box-title}
Learning objectives
:::

- Name the trigger and action patterns and their risks.
- Prevent duplicates with a key and a lookup.
- Write branches with an order and an otherwise path.
:::


Almost every no-code automation is built from a small set of patterns. Knowing the patterns by name lets you design before opening a tool, check a design card for gaps, and recognise why a build misbehaves. This chapter is tool-agnostic: it describes the ideas, not any product's screens or settings. Whether and how your own tool supports each pattern, how fast it reacts, and what limits apply are things to read in its current documentation and to test, and none of them is assumed here.

## The patterns at a glance

| Pattern | Plain meaning | Main risk | What to test |
|---|---|---|---|
| Event trigger | Starts when something happens (a form is submitted, a row is added) | Fires twice, or for edits as well as new items | Submit once; submit twice; edit an old row |
| Schedule trigger | Starts at set times | Misses a run; runs when the data is not ready | Run on time; run with nothing new to do |
| Check-for-new trigger | The tool looks at intervals for new items | Delay between the item arriving and the run | Measure the delay with ten records |
| Filter | Lets the item continue only if a condition is true | The condition is wrong at the edges | Values just below, at, and above the limit |
| Branch | Sends items down different paths by rule | Two rules match; no rule matches | An item that matches two; an item that matches none |
| Lookup | Fetches a value from a list or sheet | The key is missing or matches two rows | Missing key; duplicate key; extra spaces |
| Delay or wait | Pauses until a time or a condition | The wait is lost if the flow is changed | Change the flow during a wait in a test copy |
| Loop or batch | Repeats for each item in a list | Too many items for one run; one bad item stops the rest | 0 items; 1 item; more than the batch size |
| Approval | Waits for a person | Nobody answers; the item expires | Leave one unanswered and see what happens |
| Log | Writes the outcome | Missing for failed runs | Force a failure and look for the line |

## Triggers: when does it start?

An **event trigger** starts the automation when something new happens in an app. A **schedule trigger** starts it at set times, for example every morning or each Monday. Some tools implement an event trigger by **checking for new items at intervals**; others are told about the event by the other app at once. Which your tool does, and how often it checks, is a documented detail of your tool and your plan. If it checks at intervals, an item waits between zero and the interval, and on average half of it:

| Check interval (min) | Range of wait (min) | Average wait (min) |
|-----------------------:|------------------------|--------------------:|
| 1 | 0 to 1 | 0.5 |
| 5 | 0 to 5 | 2.5 |
| 15 | 0 to 15 | 7.5 |
| 60 | 0 to 60 | 30 |

The table is arithmetic about an interval you must look up. It makes one design point: if a task must start within five minutes of an event, a tool that checks every 15 minutes cannot promise it. Record the interval you found, its source and the date on the design card.

## Duplicates and the idempotence habit

An operation is **idempotent** if doing it several times has the same effect as doing it once. MDN's glossary defines the term this way for HTTP methods: "the intended effect on the server of making a single request is the same as the effect of making several identical requests". An engineering article on retries from Amazon makes the practical point: operations with side effects are not safe to repeat unless they are idempotent. Neither is a statement about your tool, but the lesson transfers to every automation. If a step can run twice for the same item (because a trigger fired twice, because a person re-submitted a form, or because you re-run a failed batch), the design must make the second run harmless.

The simplest habit is a **key**: an identifier that is unique per real-world item, such as a request number. Before creating anything, look the key up. If it exists, do nothing and log "duplicate". The table shows twelve arrivals of eight distinct requests:

| Arrival | Request ID | Action |
|----------------:|---------------------|-------------------------------|
| 1 | R101 | New: create row |
| 2 | R102 | New: create row |
| 3 | R102 | Duplicate: log, do nothing |
| 4 | R103 | New: create row |
| 5 | R104 | New: create row |
| 6 | R101 | Duplicate: log, do nothing |
| 7 | R105 | New: create row |
| 8 | R106 | New: create row |
| 9 | R106 | Duplicate: log, do nothing |
| 10 | R106 | Duplicate: log, do nothing |
| 11 | R107 | New: create row |
| 12 | R108 | New: create row |

Eight rows are created and four are logged as duplicates (12 - 8 = 4). Without the lookup, the sheet would hold twelve rows and the customer for R106 would receive three confirmation messages. Prefer a step that **updates or creates by key** over a step that only creates. Do not use a name, an email or a time as a key if two real items can share it.

## Branches: first match wins, and say what happens if none do

Write branching rules as a numbered list and state the order. The first rule that matches decides; later rules are not consulted. Always finish with an "otherwise" rule so nothing falls through unseen. Six invented enquiries run through four rules:

| ID | Amount | Topic | Repeat | First rule that matched | Goes to |
|-------|----------:|-----------|:---------:|--------------------|------------------|
| E1 | 12,000 | quote | no | Otherwise | General queue |
| E2 | 80,000 | refund | yes | Amount over 50,000 | Owner review |
| E3 | 3,000 | refund | no | Topic is refund | Refund queue |
| E4 | 9,000 | quote | yes | Customer type is repeat | Account manager |
| E5 | 50,000 | quote | no | Otherwise | General queue |
| E6 | 50,001 | quote | no | Amount over 50,000 | Owner review |

Look at E5 and E6: the rule says "over 50,000", so 50,000 does not go to the owner and 50,001 does. That is the edge case that Chapter 6 case 5 exists to test. Look at E2: it matches three rules (over 50,000, refund, repeat), but only the first applies. If the owner would rather have refunds above the limit in the refund queue, the rule order is the whole change.

## Loops and batches

A step that repeats for each item in a list needs three tests: an empty list, a one-item list, and a list larger than any limit your tool applies. Also decide what happens when item 7 of 20 fails: stop, or log it and carry on. The safer default for business records is to carry on and put the failed item in the exception queue (Chapter 7), so one bad row does not hide thirteen good ones. When a limit exists, process in batches: 130 waiting rows with a batch size of 50 take 3 runs of 50, 50 and 30 rows (50 + 50 + 30 = 130).

## Delays and approvals

Add a delay when a condition needs time to become true (a payment arrives, a customer replies). State the maximum wait and what happens at the end of it: send a reminder, escalate, or close and log. An approval step is a delay with a person on the other end; the same rule applies. "Wait for approval forever" is not a design.

## Prompt: review a design for missing patterns



::: {.prompt}
::: {.box-title}
Copy-ready prompt — untested in this environment
:::

```
Input safety: use synthetic or redacted text only. Do not paste names, contact details, account numbers or passwords.
Below is a design card written as numbered steps. For each step, answer yes or no and quote the step: (1) can it run twice for the same item, and does the card say what prevents harm; (2) does it have an otherwise path when no condition matches; (3) does it say what happens when it fails; (4) does it say how long a wait lasts and what follows. Return a table with one row per step. Mark anything the card does not say as NOT STATED. Do not suggest new steps. Card: [paste]
```
:::



::: {.example}
::: {.box-title}
Practical example (hypothetical)
:::


*A hypothetical florist ("Petal Post", a fictional name) built a booking confirmation with a check-for-new trigger and no key. When a customer pressed "submit" twice, two rows and two confirmations followed. The fix was one lookup step on the request number, placed before the create step, and a log line reading "duplicate". The florist added case 4 (duplicate) of the matrix with a real double-submit and kept it for every future change.*

:::


::: {.checklist}
::: {.box-title}
Implementation checklist
:::


- [ ] The trigger type is named, and how fast it reacts is read from the tool's documentation and measured.
- [ ] Every create step has a key and a duplicate path.
- [ ] Every branch has an order and an "otherwise" path.
- [ ] Loops are tested with 0, 1 and more-than-the-limit items.
- [ ] Every wait has a maximum and an end action.

:::


::: {.warning}
::: {.box-title}
Warning: common mistakes
:::


- **Using a name or a time as the key.**
- **A branch with no "otherwise".**
- **Letting one failed item stop the whole batch with no log.**

:::

::: {.endmatter}
::: {.takeaway}
::: {.box-title}
Key takeaways
:::

- Every create step needs a key and a duplicate path.
- Every branch needs an otherwise.
- Test loops with none, one and too many items.
:::

::: {.assignment}
::: {.box-title}
Practical assignment
:::

Take one design card and list, for each step, what stops it harming anything if it runs twice.
:::
:::
:::


::: {.part-emerald}
# Chapter 14: Validation Rules in Practice

::: {.chapter-tag}
PART V · CHAPTER 14
:::

::: {.objectives}
::: {.box-title}
Learning objectives
:::

- Write validation rules with a statement, reason and owner.
- Apply the rules to a batch and route failures with reasons.
- Check AI-extracted amounts against their lines.
:::


Chapter 2 asked for a data map and Chapter 5 for validation after every AI step. This chapter turns both into a working catalogue of rules, then applies them to a batch of records so you can see which rules catch what. A rule is a test with a yes or no answer that a person who cannot see the data could still apply. Every record, name and number here is synthetic.

## A catalogue of rules

| Kind of rule | Plain statement | Example | Watch out for |
|---|---|---|---|
| Presence | A required field has a value | Name is not empty after trimming spaces | A single space or a dash counts as filled unless you test for it |
| Type | The value is the right kind | Quantity is a whole number | "12 units" is text, not a number |
| Range | The number lies within limits | Quantity from 1 to 500 | Decide whether the limits are included |
| Length and shape | Digits, length or pattern | Phone has ten digits after removing spaces and dashes | The right length depends on your market; write your own rule |
| Date | A real date in one agreed format and window | YYYY-MM-DD, within the planning window | Day and month swapped in 07/12/2026 |
| List | The value is on the allowed list | Budget band is A, B, C or D | Capital letters, spaces, "Other" |
| Uniqueness | The key has not been seen before | Request number is new | Same person, different request |
| Cross-field | Two fields agree | Sum of lines equals total | Rounding; missing lines |
| Cross-system | The value exists in another list | Product code is in the price list | The list itself is out of date |

An email check that tests the shape (one @, something before it, a dot in the part after it) can only reject obvious typing errors; it cannot tell whether the address exists or belongs to the person. State that limit on the design card instead of implying more assurance.

## Applying the rules to twelve records

The example form rules, written before the test: name not empty; phone has exactly ten digits after removing spaces and dashes (an example rule for this form only); email has the shape above; date is YYYY-MM-DD and from 1 November 2026 to 31 March 2027; quantity is a whole number from 1 to 500; band is A, B, C or D. A script applied them to twelve synthetic records:

| Request | Rule results | Route |
|----------------|-------------------------------------|------------------|
| R201 | Accepted | Continue |
| R202 | Name missing | Exception queue |
| R203 | Email shape wrong | Exception queue |
| R204 | Phone not 10 digits; Date not YYYY-MM-DD | Exception queue |
| R205 | Quantity not 1 to 500 | Exception queue |
| R206 | Quantity not 1 to 500 | Exception queue |
| R207 | Band not in list | Exception queue |
| R208 | Date outside window | Exception queue |
| R209 | Accepted | Continue |
| R210 | Phone not 10 digits | Exception queue |
| R211 | Email shape wrong | Exception queue |
| R212 | Accepted | Continue |

Counts: 3 accepted and 9 sent to the exception queue, from 12 records. The 9 rejected records fired 10 failed rule results in total, because R204 failed two rules. Read the table for what it teaches. R206 (quantity 600) is a range failure, and R212 (quantity 500) passes because the rule includes 500, an edge case Chapter 6 asks you to test. R209 (date in January 2027) passes only because the rule's window runs to March 2027; the window itself is a business decision, so write it on the card. R204's date "07/12/2026" is rejected rather than guessed, because it could be 7 December or 12 July.

Two routes matter more than the rules. Every failing record goes to the exception queue with its reasons in plain words. No failing record is corrected by the automation unless a rule the owner has approved says how.

## Validating AI-extracted values

When an AI step reads a document and returns an amount and its lines, the cross-field rule is the strongest check, because it does not depend on trusting the reading. Six synthetic documents:

| Document | Extracted lines | Sum of lines | Extracted total | Check |
|-------------|----------------|--------------:|-------------:|-------------------|
| INV-1 | 1200 + 800 + 500 | 2500 | 2500 | Match |
| INV-2 | 4500 + 1500 | 6000 | 6000 | Match |
| INV-3 | 300 + 300 + 300 | 900 | 1000 | Differs by 100 |
| INV-4 | 2000 + 2000 + 450 | 4450 | 4450 | Match |
| INV-5 | 750 + 250 | 1000 | 1250 | Differs by 250 |
| INV-6 | 1800 + 200 + 100 | 2100 | 2100 | Match |

Four match and two differ (INV-3 by 100, INV-5 by 250), so those two go to review. A match does not prove the reading is correct (two errors can cancel), and a difference does not say which number is wrong. It says: a person looks. Keep these checks beside Chapter 5's allowed-value and presence checks.

## Writing rules that a person can maintain

Write each rule on the design card in one line, with its reason: "Quantity 1 to 500: the largest order in the last year was 320." A rule without a reason is deleted by the next person who finds it annoying. Give each rule an owner for its limits, because limits change when the business does. When a rule rejects a legitimate record, do not loosen it silently; log the case, change the rule in the change log (Chapter 18), and re-run the matrix.

## Prompt: draft rules from a sample (for a person to approve)



::: {.prompt}
::: {.box-title}
Copy-ready prompt — untested in this environment
:::

```
Input safety: use synthetic or redacted text only. Do not paste real names, phone numbers, email addresses or account numbers.
Below is a list of form fields with five synthetic example values each. For each field, propose one validation rule in the kinds presence, type, range, shape, date or list. Return a table with columns: field, rule in one line, an example that passes, an example that fails, and what the rule cannot check. Mark any limit that depends on my business as OWNER TO DECIDE. Do not invent limits. Fields: [paste]
```
:::



::: {.example}
::: {.box-title}
Practical example (hypothetical)
:::


*A hypothetical tailoring shop ("Stitch Line", a fictional name) found that its order form let customers type measurements in either centimetres or inches into one box. Orders were cut wrongly twice. The shop added a unit dropdown, a range rule for each unit, and a routing rule that sent any measurement outside the range to the shop's own review list. After the change, the matrix included one case for each unit and one for each end of the range.*

:::


::: {.checklist}
::: {.box-title}
Implementation checklist
:::


- [ ] Every rule has a one-line statement, an owner for its limits and a reason.
- [ ] Edge values (limits themselves, empty, zero) are in the test cases.
- [ ] Rejected records carry their reasons to the exception queue.
- [ ] AI-extracted amounts are checked against their lines or an independent total.
- [ ] The limits of each rule (what it cannot prove) are stated.

:::


::: {.warning}
::: {.box-title}
Warning: common mistakes
:::


- **Accepting a value because it "looks right".**
- **Loosening a rule quietly after one false rejection.**
- **Treating a shape check as proof that an email or phone number is real.**

:::

::: {.endmatter}
::: {.takeaway}
::: {.box-title}
Key takeaways
:::

- A rule is a test with a yes or no answer.
- Edge values belong in the test plan.
- A shape check proves little; say so.
:::

::: {.assignment}
::: {.box-title}
Practical assignment
:::

Write rules for six fields of one form and apply them to twelve synthetic records.
:::
:::
:::


::: {.part-orange}
# Chapter 15: Errors, Retries and Alerts in Depth

::: {.chapter-tag}
PART VI · CHAPTER 15
:::

::: {.objectives}
::: {.box-title}
Learning objectives
:::

- Choose a response for each kind of error.
- Calculate a retry schedule with a cap.
- Set an alert threshold from history and detect silent failures.
:::


Chapter 7 gave every automation three routes (exception, retry and alert) and a weekly check. This chapter designs those routes properly: what kinds of error exist, what each deserves, how long to wait between retries, how many alerts are too many, and how to notice the failure that makes no noise at all. The figures are invented. The only outside statements are two, sourced in the text.

## Six kinds of error, six responses

| Kind | Example | Retry? | Route |
|---|---|---|---|
| Bad data | A required field is empty | No: the same data will fail again | Exception queue with the reason; a person fixes the source |
| Temporary service problem | The other app does not answer for a while | Yes, a limited number of times | Retry, then alert if still failing |
| Too many requests | The other app asks you to slow down | Yes, after the wait it names | Wait as told; reduce batch size |
| Lost permission | A connection has expired or been removed | No, until a person reconnects | Alert the owner at once |
| Logic error | The rule sends the wrong item to the wrong place | No | Switch off or pause; fix by change control (Chapter 9) |
| Silent failure | The automation did not run, or ran and did nothing | Not applicable | Heartbeat check (below) |

For the "too many requests" row, the idea is a standard one. MDN's reference describes the HTTP 429 status as indicating "the client has sent too many requests in a given amount of time", and says a `Retry-After` header "may be included" to say how long a client should wait. Many tools hide such details and show only a plain message. When your tool reports being rate limited, the safe response is the same: wait, then retry fewer items at a time. Check your own tool's documentation to see how it behaves, because that detail varies.

## How long to wait between retries

Retries are useful for rare, temporary failures, and they are not free. An engineering article from Amazon calls them "selfish" because they spend more of the server's time to raise one request's chance of success, and says they can worsen an overload. It recommends limiting the number of attempts, waiting longer after each failure (exponential backoff, usually with a maximum wait), and adding **jitter**, a little randomness so that many clients do not all retry at the same instant. Your no-code tool may or may not let you set these; many show a fixed retry count only. Design what you can control and record the tool's actual behaviour.

A schedule with a base wait of 1 minute, doubling each time, a cap of 10 minutes and five attempts:

| Attempt | Wait before it, no cap (min) | Wait with cap of 10 (min) | Running total with cap (min) |
|-------------:|------------------:|----------------:|------------------:|
| 1 | 1 | 1 | 1 |
| 2 | 2 | 2 | 3 |
| 3 | 4 | 4 | 7 |
| 4 | 8 | 8 | 15 |
| 5 | 16 | 10 | 25 |

Without the cap the waits are 1 + 2 + 4 + 8 + 16 = 31 minutes; with the cap of 10, the last wait is 10 and the total is 1 + 2 + 4 + 8 + 10 = 25 minutes. If a tool adds up to 20% either way as jitter, the total ranges from 0.8 x 25 = 20 to 1.2 x 25 = 30 minutes. After the last attempt, the item goes to the exception queue and the alert route fires. Decide the number from the business, not the tool: if an order confirmation is useless after an hour, 25 to 30 minutes of retrying is acceptable, and a four-hour retry plan is not.

**Retry only if a repeat is safe.** The same article notes that operations with side effects are not safe to retry unless they are idempotent. For you this means: before enabling retries on a step that sends a message or creates a record, check that the key and duplicate path from Chapter 13 are in place. Otherwise a retry after a timeout can send two messages.

## Setting an alert threshold

An alert that fires every day is soon ignored. An alert that never fires is no alert. For a count-based alert (the exception queue holds more than N items today), use your own history. The invented figures below are daily exception counts over 20 working days: 2, 3, 1, 2, 4, 2, 3, 2, **14**, 3, 2, 1, 3, 2, 4, 2, **21**, 3, 2, 2. Total 78, mean 3.9, median 2. Days 9 and 16 were real incidents (14 and 21 exceptions); the rest were ordinary.

| Alert if more than | Days alerted of 20 | Catches day 9 (14) | Catches day 16 (21) |
|---------------:|-----------------:|:----------------:|:----------------:|
| 1 | 18 | yes | yes |
| 2 | 9 | yes | yes |
| 3 | 4 | yes | yes |
| 5 | 2 | yes | yes |
| 8 | 2 | yes | yes |
| 13 | 2 | yes | yes |
| 20 | 1 | no | yes |

At "more than 1" the alert would have fired on 18 of 20 days, mostly for ordinary days, which is how alerts get ignored. At "more than 5", it fires on 2 days, exactly the two incidents. At "more than 13" it still catches both, but would have missed a smaller incident of, say, 9. A reasonable rule from this history: start at a threshold a few times the median, review it after a month, and write the reason on the design card. Statistical rules of thumb are not needed for a business of this size; the history and a pencil are.

Write each alert as one line that a half-awake person can act on: automation name, what happened, how many items, where to look, and the owner's name. "Failure" alone is noise.

## The silent failure: counting what should have happened

Some failures send no error because nothing ran. A paused schedule, an expired connection that disables a trigger, or a changed source can leave a perfectly quiet automation that has been dead for days. The defence is a **heartbeat**: compare the runs you expect with the runs the log shows. An hourly automation running ten times a day should log 10 runs. The invented week below shows 10, 10, 9, 10, 8 and 10: 3 runs missing, on two days. The review asks one question: why? Write the expected count on the design card, and let the weekly check (Chapter 19) compare it with the log.

## A worked incident

*An invented repair shop's ("Spanner & Co", a fictional name) intake automation stopped on the morning of 17 November 2026. Its connection to the booking sheet had expired, a "lost permission" error. The first failed run was at 10:15, the alert reached the owner at 10:45 (a 30-minute gap, because the alert was configured on the half-hourly check) and the connection was repaired at 13:40, so the outage lasted 3 hours 25 minutes. During that time, 37 new requests arrived. The log listed them; 33 were re-run from the exception queue after a check that none had been processed twice, and 4 had to be entered by hand because their source forms had been edited meanwhile (33 + 4 = 37). The review after the incident changed two things: the alert now fires on the first lost-permission error, and the design card names a second person who can reconnect the account.*

## Prompt: summarise a week of the log



::: {.prompt}
::: {.box-title}
Copy-ready prompt — untested in this environment
:::

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
From this run log (date, automation, outcome, error kind, items affected), return a table with one row per automation and columns: runs expected (from my list below), runs logged, runs missing, exceptions, failures, and the most common error kind. Show the arithmetic for each count. List each day with fewer runs than expected. Mark any value you cannot find in the log as NOT IN LOG. Do not suggest causes. Expected runs per day: [paste] Log: [paste]
```
:::



::: {.checklist}
::: {.box-title}
Implementation checklist
:::


- [ ] Each kind of error on the design card has a route, and bad-data errors are never retried.
- [ ] Retries have a count, a growing wait, a maximum and a stated total.
- [ ] Retrying is enabled only on steps where a repeat is safe.
- [ ] Alert thresholds come from the log history and have a written reason.
- [ ] The expected run count is on the card and compared with the log.

:::


::: {.warning}
::: {.box-title}
Warning: common mistakes
:::


- **Retrying bad data until the quota runs out.**
- **An alert with no named person.**
- **Never asking what should have run but did not.**

:::

::: {.endmatter}
::: {.takeaway}
::: {.box-title}
Key takeaways
:::

- Never retry bad data.
- Retry only where a repeat is safe.
- Compare runs expected with runs logged.
:::

::: {.assignment}
::: {.box-title}
Practical assignment
:::

Write the error table, retry schedule and alert line for one automation, and the count of runs it should log each week.
:::
:::
:::


::: {.part-orange}
# Chapter 16: Writing and Running a Test Plan

::: {.chapter-tag}
PART VI · CHAPTER 16
:::

::: {.objectives}
::: {.box-title}
Learning objectives
:::

- Write a test plan with a case for every rule and limit.
- Log defects and re-run the whole plan.
- Test an AI step with a count table and read a clean run honestly.
:::


Chapter 6 introduced eight standard test cases and the rule that expected results are written before a run. This chapter shows a complete plan for one automation, how failures are logged and fixed, how to test an AI step with a table of counts, and how little a clean run of test cases proves. The automation and every figure are invented. No live automation or AI tool was run to produce the results shown; they illustrate how to record a plan, and your own plan will have your own cases.

## From eight standard cases to a full plan

The eight standard cases are the frame. For each automation, add at least one case per rule on the design card and one per edge of every limit (just inside, at, and just outside). An enquiry-intake automation with a required-field rule, a date rule, a quantity limit of 1 to 500, a band list and a duplicate rule needs far more than eight rows. The plan below has 16. The column "Std case" maps each row to the standard case it extends; the counts are case 1: 2, case 2: 2, case 3: 3, case 4: 2, case 5: 4, case 6: 1, case 7: 1, case 8: 1, total 16, so every standard case has at least one row.

| Test | Std case | What is tried | Expected (written first) | Run 1 |
|---------|:-------:|----------------------|----------------------------|---------|
| T1 | 1 | Complete valid enquiry | Row added; owner notified; log: success | PASS |
| T2 | 2 | Name missing | Exception queue with reason; no row | PASS |
| T3 | 2 | Email missing | Exception queue with reason; no row | PASS |
| T4 | 3 | Date typed 07/12/2026 | Exception queue; date not guessed | FAIL |
| T5 | 3 | Phone with spaces and a dash | Cleaned to digits; row added | PASS |
| T6 | 4 | Same request ID submitted twice | One row; second logged as duplicate | FAIL |
| T7 | 5 | Quantity 500 | Accepted (limit included) | PASS |
| T8 | 5 | Quantity 501 | Exception queue | PASS |
| T9 | 5 | Quantity 0 | Exception queue | PASS |
| T10 | 5 | Message field empty | Row added with empty note | PASS |
| T11 | 6 | Band value E (not on list) | Review queue; not mapped | PASS |
| T12 | 7 | Amount above approval limit | Approval requested; nothing sent | PASS |
| T13 | 8 | Notification step disconnected | Failure logged; alert sent; no row left half-written | FAIL |
| T14 | 1 | Form submitted outside office hours | Same as T1 | PASS |
| T15 | 3 | Name with an apostrophe and an accent | Stored unchanged | PASS |
| T16 | 4 | Same person, a different request ID | Two rows (different requests) | PASS |

## Reading the first run

Run 1 shows 13 passes and 3 failures, 13 + 3 = 16. The failures are the useful part of the plan: they are the bugs found before a customer found them. Each goes into a defect log with its cause and its fix. Record them in the same form every time:

| ID | Found by | What happened | Cause | Fix |
|-------|----------|--------------------|-------------------|--------------------|
| D1 | T4 | Date 07/12/2026 stored as 7 December | Rule for date format missing in the data map | Added format rule; any other format goes to exceptions |
| D2 | T6 | Two rows for one request ID | No lookup before create | Added lookup by request ID; log 'duplicate' |
| D3 | T13 | Alert sent but one row existed without owner notified | Row created before notification step | Moved the log and notification into one step order; wrote row last |

After the fixes, the **whole plan** is run again, all 16 cases, not just T4, T6 and T13. The reason is regression: a fix can break something that passed. In the example, moving the log step in D3 could have affected T1, so T1 is re-run too. Record Run 2 beside Run 1 and mark the date, the version of the design card and the tester. A plan with 16 of 16 on the current version is the go-live condition from Chapter 6.

## Testing an AI step

An AI step is tested differently, because the same input may not always give the same output and because the answer is a judgement. The plan: collect a set of real-looking, **synthetic or redacted** examples whose correct label you decided in advance, run each through the step, and fill in a table of counts. The invented test below has 40 examples, 10 per label, with a fixed list of four labels plus a route to human review when the step cannot decide:

| True label | Called Billing | Called Delivery | Called Product | Called Other | Sent to review | Total |
|-------------|-----------:|------------:|-----------:|----------:|-----------:|---------:|
| Billing | 8 | 1 | 0 | 0 | 1 | 10 |
| Delivery | 1 | 8 | 0 | 0 | 1 | 10 |
| Product | 0 | 1 | 7 | 1 | 1 | 10 |
| Other | 1 | 0 | 1 | 7 | 1 | 10 |

Reading it: 30 of 40 correct (8 + 8 + 7 + 7), 4 sent to review (1 + 1 + 1 + 1), and 6 confidently wrong (1 + 1 + 2 + 2). The last number is the one that matters, because a confident wrong label travels onward unless a rule or a person stops it. 6 of 40 is 15%. Per label, of the items the step called Billing, 8 of 10 truly were; Delivery 8 of 10; Product 7 of 8; Other 7 of 8. The mistakes are not spread evenly: look at which labels get confused and fix the label definitions or the examples in the prompt before accepting the step.

What this test does not show: whether 40 examples are representative of the real mix, whether a new model version or an edited prompt behaves the same (so repeat the test after any change), and what happens on kinds of message nobody thought to include. Decide the acceptance rule before the run, for example "no more than 2 confident errors in 40, and every error must be in a label that a person approves before use", and apply it as written.

## What a clean run proves, and how little

If an AI step or a rule gets every case in a test right, the true error rate is not zero. If the cases were independent and representative (a strong assumption that a hand-made list rarely satisfies), a run with no errors in n cases still allows an error rate up to about 1 - 0.05^(1/n) at 95% confidence. That is a calculation, not a measurement of your business:

| Test cases, all correct | Upper bound on the true error rate (95%) | Quick rule 3 / n |
|-------------------:|----------------------------------:|--------------:|
| 20 | 13.9% | 15.0% |
| 30 | 9.5% | 10.0% |
| 50 | 5.8% | 6.0% |
| 100 | 3.0% | 3.0% |

The "3 / n" shortcut is the same idea in its common approximate form. The lesson is plain: twenty clean cases still leave room for an error rate of one in seven. That is the reason Chapter 5 asks for a human approval point before any customer or money action, and the reason this book never treats a test result as a guarantee.

## Prompt: turn a design card into test cases



::: {.prompt}
::: {.box-title}
Copy-ready prompt — untested in this environment
:::

```
Input safety: use synthetic or redacted text only. Do not paste names, contact details, account numbers or passwords.
Below is a design card with its rules and limits. Write test cases as a table with columns: test ID, standard case number from this list (1 normal, 2 missing required field, 3 wrong format, 4 duplicate, 5 edge value, 6 unexpected label, 7 human route, 8 forced failure), what is tried (synthetic values only), and the expected result. Include for each limit one case just inside, one at and one just outside. Do not write actual results. Mark any rule that is too vague to test as UNTESTABLE AS WRITTEN. Card: [paste]
```
:::



::: {.example}
::: {.box-title}
Practical example (hypothetical)
:::


*A hypothetical bakery ("Crumb Lane", a fictional name) tested a label step on 30 messages and got 29 right and 1 wrong. The owner wrote in the plan that the one wrong message was a customer complaint labelled as a general question, and added a rule: any message containing a complaint word goes to a person whatever the label. The test was re-run after the prompt and the rule changed, and the count was recorded with the date.*

:::


::: {.checklist}
::: {.box-title}
Implementation checklist
:::


- [ ] Every rule and every limit on the card has at least one test case.
- [ ] Expected results are written before Run 1.
- [ ] Every failure is in the defect log with its cause and fix.
- [ ] The whole plan is re-run after any fix.
- [ ] An AI step has a count table and an acceptance rule written beforehand.
- [ ] A clean test is described as "no errors found in n cases", not "no errors".

:::


::: {.warning}
::: {.box-title}
Warning: common mistakes
:::


- **Writing expected results after seeing the actual ones.**
- **Re-running only the cases that failed.**
- **Reading a clean run as a guarantee.**

:::

::: {.endmatter}
::: {.takeaway}
::: {.box-title}
Key takeaways
:::

- Expected results come first.
- Re-run everything after a fix.
- A clean test is not a guarantee.
:::

::: {.assignment}
::: {.box-title}
Practical assignment
:::

Write a 16-case plan for one automation, run it on a test copy, and complete the defect log.
:::
:::
:::


::: {.part-orange}
# Chapter 17: Permissions, Secrets and Data Hygiene

::: {.chapter-tag}
PART VI · CHAPTER 17
:::

::: {.objectives}
::: {.box-title}
Learning objectives
:::

- Apply least privilege to each connection.
- Keep a connection register with a review rule.
- Handle screenshots, prompts and leavers without exposing secrets.
:::


**Read this first.** This chapter is general educational guidance prepared with AI assistance. It has not been reviewed by a security specialist, a lawyer or any other licensed professional, and it is not security, legal or data-protection advice. Rules about personal and financial data differ by country and sector, and breach and notification duties can apply to you. If your automation handles personal, health or financial data, or customer logins, take advice from a qualified person before you rely on it. Chapter 8 introduced the credentials rules; this chapter adds a register, a review routine and handling rules.

## Three principles

**Least privilege.** Give each connection only the access its steps need. OWASP's Secrets Management Cheat Sheet, an industry guide for developers, states the principle as "Enforce the principle of least privilege across all secrets infrastructure." In a no-code setting that means a connection that only appends rows to one sheet, not one that can read the whole drive, and a mailbox that can send from one address, not the owner's whole inbox. Whether your tools offer such narrow access varies by product and plan, so read what each connection will be able to do on the screen where you grant it, and record it.

**One home for every secret.** A password, key or token (a **secret**) lives in the place designed to hold it, such as the automation tool's own connection store or a password manager. It does not go in a design card, a sheet, a chat message, an email, a prompt or a screenshot. The OWASP guide makes the same point for developers: secrets should not be hard-coded into files and configuration where they can leak.

**Assume it can leak, and plan the response.** The same guide says rotation "must be triggered immediately upon suspected compromise" (in its words, for automated rotation of secrets). For a small business the plain version is: if a key may have been seen by someone who should not have it, replace it first and investigate afterwards.

## A connection register

List every connection each automation uses, with its owner, what it can do, and when it was last used. Review it on a fixed date. The invented register below was reviewed on 1 December 2026, with a rule written beforehand: a connection idle for 90 days or more is reviewed for removal.

| ID | Connection | Access level | Last used | Days idle | Result |
|-------|--------------------|------------------|---------------|----------:|-----------|
| C1 | Form tool to sheet | Sheet editor | 2026-11-28 | 3 | In use |
| C2 | Sheet to email sender | Mailbox send only | 2026-11-30 | 1 | In use |
| C3 | Old CRM trial (former assistant) | Admin | 2026-06-02 | 182 | Review |
| C4 | Document store | Folder editor | 2026-11-25 | 6 | In use |
| C5 | Calendar | Read only | 2026-09-10 | 82 | In use |
| C6 | AI service key | Usage-limited key | 2026-11-29 | 2 | In use |
| C7 | Payments dashboard | Read only | 2026-08-15 | 108 | Review |

The days idle are computed from the review date: C3 last used 2 June 2026 is 182 days idle; C7, 15 August, is 108; C5, 10 September, is 82 and stays for now (it will cross 90 days on 9 December unless it is used). Two of seven connections are flagged: C3, an old trial that still holds full admin access under the name of a former assistant, and C7. The register shows the real risk: the most dangerous connection in the list is not the busy one but the forgotten one. For C3, the owner removes the connection in the issuing service, not only in the automation tool, and records the date.

## What never goes where

| Never put this | In here | Do this instead |
|---|---|---|
| Passwords, keys, tokens | Design cards, sheets, chat, prompts, screenshots, emails | Use the tool's connection store or a password manager |
| Full customer records | A prompt to an AI service | Redacted or synthetic examples; send identifiers and amounts only when the step needs them |
| Full personal data | A run log | Record identifiers; keep the data in the source |
| Live keys | A "test" copy | Use a separate test account or test data |
| Admin logins | Day-to-day connections | A named account with narrower rights |

**Screenshots and shared examples.** A screenshot of a flow, a log or an error can contain a key, a customer's name, an email address or a link that grants access. Before sharing one, enlarge it and read every line; crop it; black out the rest. Treat a screenshot posted in a group chat as published.


**Prompts.** Never tell a reader, a colleague or yourself to paste a real customer record into an AI tool to "see if it works". Test with synthetic records first. Whether and how a given AI service stores or learns from what you send depends on the provider and the plan; read that service's own current terms before sending anything real, and keep a dated note of what you read. This book does not state any provider's data practices.

## People coming and going

| Event | Actions |
|---|---|
| New helper joins | Create their own named account with the narrowest role; do not share the owner's login |
| Helper leaves | Remove their access in each service the same day; reassign ownership of each automation they owned; review the connections they created and replace any secret they could see |
| Tool or service is no longer used | Remove the connection in the issuing service; record the date in the register |
| Key may have been exposed | Replace it first; update the stored connection; check each service's own activity or usage view for use you do not recognise; record what happened |

## Prompt: review a redacted register



::: {.prompt}
::: {.box-title}
Copy-ready prompt — untested in this environment
:::

```
Input safety: use synthetic or redacted text only. Do not include any password, key, token, link that grants access, name or contact detail. Use short labels such as C1 and C2.
Below is a connection register with columns: ID, access level, last used date, owner role. Today's date is [date]. For each row, compute the days idle and show the arithmetic. List each row idle for [number] days or more, and each row whose access level is wider than its stated use. Return a table with columns: ID, days idle, concern in one line. Mark any row with a missing date as MISSING. Do not suggest tools. Register: [paste]
```
:::



::: {.example}
::: {.box-title}
Practical example (hypothetical)
:::


*A hypothetical tuition centre ("Learn Path", a fictional name) shared a screenshot of a failing flow in a parents' group to ask for help. A parent noticed that the screenshot showed a link that opened the centre's enquiry sheet without a login. The centre replaced the link, changed its sharing settings to named people, and added a rule to the design card: every screenshot is read at full size and cropped before it leaves the office.*

:::


::: {.checklist}
::: {.box-title}
Implementation checklist
:::


- [ ] Every connection has an owner, a stated purpose and the narrowest access that works.
- [ ] No secret appears in any card, sheet, prompt, chat or screenshot.
- [ ] The register is reviewed on a fixed date with a written idle-days rule.
- [ ] Leavers' access is removed on the day, in each service.
- [ ] Test runs use test accounts and synthetic records.
- [ ] A qualified person has been asked about any personal, health or financial data.

:::


::: {.warning}
::: {.box-title}
Warning: common mistakes
:::


- **Sharing the owner's admin login "just for now".**
- **Posting a screenshot without reading it at full size.**
- **Removing a connection from the tool but not from the service that issued it.**

:::

::: {.endmatter}
::: {.takeaway}
::: {.box-title}
Key takeaways
:::

- Secrets live in one place only.
- The forgotten connection is the risky one.
- Ask a qualified person about personal or financial data.
:::

::: {.assignment}
::: {.box-title}
Practical assignment
:::

Make a connection register for your automations, compute days idle and decide what to remove.
:::
:::
:::


::: {.part-orange}
# Chapter 18: Rollback, Kill Switches and Logs You Can Use

::: {.chapter-tag}
PART VI · CHAPTER 18
:::

::: {.objectives}
::: {.box-title}
Learning objectives
:::

- Name five ways to stop an automation and test the first.
- Run a rollback drill and record its time.
- Keep a change log and a run log that add up.
:::


Chapter 9 required that every change keep the previous version and that restoring it be tested once. This chapter makes those two ideas practical: ways to stop an automation quickly, how to practise a rollback, and what well-kept change and run logs look like. The business and its figures are invented.

## Five ways to stop

An automation that cannot be stopped in minutes is a liability. Decide, per automation, which switch you will use first, write it on the design card as the switch-off step, and test it once in a test copy.

| Switch | What it does | Time to apply | Watch out |
|--------------|----------------------|-------------------|----------------------|
| Pause the trigger | Stops new runs; items already running continue | Under a minute | Items that arrive meanwhile may wait or be missed; decide which |
| Switch off the automation | Stops all runs | Under a minute | Anything in progress; check the log |
| Disconnect the account | Cuts access even if the flow is still on | A few minutes | Other automations using the same connection also stop |
| Manual-mode flag in the sheet | Flow checks a cell and does nothing if it says STOP | Seconds | Needs the check in step 1 of the flow and a test of it |
| Approval gate left closed | Drafts are made but nothing is sent | Seconds | Only covers steps after the gate |

Pick the narrowest switch that stops the harm. If wrong messages are going out, the approval gate or the pause is enough. If a key is exposed, disconnecting the account matters more than anything inside the flow. The "manual-mode flag" works only if you built the check into the flow and tested it; it is a design choice, not a feature to assume.

## Versions that you can name

Give each version a number and keep the earlier one: v1.0 for the first live version; a small edit (wording, a limit) raises the second number (v1.1); a change to the steps or the data map raises the first (v2.0). Record in the change log which version is live. If your tool keeps its own history, check how to restore from it and what it restores (steps only, or also settings and connections?), and write that down after you try it.

## A rollback drill

A rollback is useful only if it works under pressure. Do a drill each quarter on a test copy: set a stopwatch, put the live version aside, restore the previous one, run the full matrix, and write the time. The invented drill times were 14, 9 and 6 minutes, mean (14 + 9 + 6) / 3 = 9.7 minutes. The first was slow because nobody knew where the old version lived; the notes after drill 1 fixed that. Keep the times on the card: they tell you whether "restore in minutes" is true.

## When a bad version is live: sizing the clean-up

*In the invented example below, a changed message went live on 3 November 2026 at 09:10 and was found wrong at 12:50: a window of 3 hours 40 minutes. The run log shows 13 runs on that day; two of them (08:55 and 13:05) fall outside the window. That leaves 11 runs inside it, and those 11 items are the clean-up list: check each outgoing message, correct what must be corrected, and note each in the log. The arithmetic matters because it turns "something went wrong this morning" into a list of exactly who to check.*

## A change log that works

One line per change, written before the change is made and completed after. Each change here was approved in writing by the owner before it went live; a real log has an approver column:

| No | Date (2026) | Change | Version | Test result | Outcome |
|---------|-----------|--------------------|-----------------|------------------|----------------|
| C-07 | 14 Oct | Add 'delivery date' field to the sheet map | v1.2 to v1.3 | Matrix 16/16 | Done |
| C-08 | 3 Nov | Change message wording; add band E | v1.3 to v1.4 | Matrix 15/16 (T11 failed); rolled back 12:55 | Rolled back |
| C-09 | 5 Nov | Re-do C-08 with band mapping fixed | v1.3 to v1.5 | Matrix 17/17 | Done |

Look at C-08: the matrix failed one case (T11, a band value not handled), the change was rolled back at 12:55 and the version went back to v1.3. Nothing is hidden. C-09 repeats the change with the fix and a test plan of 17 cases (one new case was added for the failure). A change log with only successes tells you nothing.

## A run log that works

One line per run, with the fields from Chapter 7. Eight invented lines, all from the enquiry-intake automation, version v1.5, on 9 November 2026 (those three fields are repeated on every real line; they are shown once here to save width):

| Run | Time | Record | Outcome | Step | Message |
|-------:|----------|-------------|--------------|------------------|-------------------|
| 1 | 09:02 | REQ-3101 | success | - | - |
| 2 | 09:17 | REQ-3102 | exception | validate date | Date not YYYY-MM-DD |
| 3 | 09:31 | REQ-3103 | success | - | - |
| 4 | 10:44 | REQ-3104 | retried | send mail | Service not answering; ok on try 2 |
| 5 | 11:20 | REQ-3105 | success | - | - |
| 6 | 11:48 | REQ-3106 | failed | send mail | Connection expired |
| 7 | 13:05 | REQ-3107 | success | - | - |
| 8 | 13:40 | REQ-3107 | duplicate | lookup | Same request ID as run 7 |

Outcomes: success 4 (runs 1, 3, 5, 7), exception 1, retried 1, failed 1, duplicate 1: 4 + 1 + 1 + 1 + 1 = 8, the number of lines. The two lines with the same record ID (3107, runs 7 and 8) are the duplicate path working. The log holds identifiers and a short message, not names or contact details. Run 6 ends in an alert because "failed" is the alert route; run 4 needs no alert but shows a temporary problem worth counting in the weekly review.

## Prompt: check a log against its counts



::: {.prompt}
::: {.box-title}
Copy-ready prompt — untested in this environment
:::

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account numbers before pasting.
Below is a run log with an outcome column and a total of runs I recorded. Count the lines for each outcome (success, exception, retried, failed, duplicate), show the arithmetic, and say whether the counts add up to the recorded total. List each line with a missing field. Return a table with columns: outcome, count. Mark anything you cannot find as NOT IN LOG. Do not guess missing values. Total recorded: [number] Log: [paste]
```
:::



::: {.example}
::: {.box-title}
Practical example (hypothetical)
:::


*A hypothetical photo studio ("Frame & Light", a fictional name) timed its first rollback drill at 22 minutes because the old version had been overwritten. After that the studio saved a dated copy of each version before every change and wrote the file's name in the change log. The next drill took 7 minutes.*

:::


::: {.checklist}
::: {.box-title}
Implementation checklist
:::


- [ ] Each automation has a named first switch, tested once.
- [ ] Versions are numbered and the live version is in the change log.
- [ ] A rollback drill is done each quarter and the time is recorded.
- [ ] The change log includes failed and rolled-back changes.
- [ ] Run-log counts add up to the recorded total.

:::


::: {.warning}
::: {.box-title}
Warning: common mistakes
:::


- **Overwriting the only copy of the working version.**
- **Writing the change log afterwards, from memory.**
- **Logging names and contact details instead of identifiers.**

:::

::: {.endmatter}
::: {.takeaway}
::: {.box-title}
Key takeaways
:::

- Test the switch before you need it.
- Keep every working version.
- Log failed and rolled-back changes too.
:::

::: {.assignment}
::: {.box-title}
Practical assignment
:::

Time a rollback drill on a test copy and write three change-log lines, one of them a rollback.
:::
:::
:::


::: {.part-orange}
# Chapter 19: Monitoring and the Weekly Review

::: {.chapter-tag}
PART VI · CHAPTER 19
:::

::: {.objectives}
::: {.box-title}
Learning objectives
:::

- Read a few numbers each week against written limits.
- Do the row check before reading any rate.
- Use the two-week rule to raise a change request.
:::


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



::: {.prompt}
::: {.box-title}
Copy-ready prompt — untested in this environment
:::

```
Input safety: use synthetic or redacted text only. Do not paste names, contact details or account numbers.
Below is a table of weekly counts per automation (expected runs, runs logged, success, exception, retried, failed) and my limits. For each row, check that success + exception + retried + failed equals runs logged and show the arithmetic. Compute the exception rate and failure rate as percentages to one decimal place. Return a table with columns: automation, week, row check (OK or DOES NOT ADD UP), exception rate, failure rate, runs missing, and flags against my limits. Mark any missing number as MISSING and do not estimate it. Limits: [paste] Counts: [paste]
```
:::



::: {.example}
::: {.box-title}
Practical example (hypothetical)
:::


*A hypothetical equipment-hire shop ("Gear Shed", a fictional name) found at its weekly check that its reminder automation had logged zero runs for four days. Nothing had failed: a scheduled trigger had been paused during a change and never resumed. The expected-runs line on the design card caught it. The change routine gained a closing step, "confirm the trigger is on and the next run is scheduled", and the weekly check kept its comparison of runs expected with runs logged.*

:::


::: {.checklist}
::: {.box-title}
Implementation checklist
:::


- [ ] Each automation has expected runs and limits written on its card.
- [ ] The row check (outcomes add up to runs) is done before any rate is read.
- [ ] The oldest open exception and its age are recorded.
- [ ] The weekly line has a date, initials, flags and a decision.
- [ ] A flag in two consecutive weeks becomes a change request.

:::


::: {.warning}
::: {.box-title}
Warning: common mistakes
:::


- **Reading only the monthly total.**
- **Leaving limits unwritten, so every number looks acceptable.**
- **Explaining the same flag away week after week.**

:::

::: {.endmatter}
::: {.takeaway}
::: {.box-title}
Key takeaways
:::

- Weekly rows explain what a monthly total hides.
- Expected runs expose silent failures.
- The oldest exception is the real backlog.
:::

::: {.assignment}
::: {.box-title}
Practical assignment
:::

Run the 20-minute routine on four weeks of your own or synthetic log and write the weekly lines.
:::
:::
:::


::: {.part-orange}
# Chapter 20: Cost, Time Saved and Payback

::: {.chapter-tag}
PART VI · CHAPTER 20
:::

::: {.objectives}
::: {.box-title}
Learning objectives
:::

- Compute running cost from volume and plan terms.
- Value the time saved net of checking.
- Find break-even runs and break-even minutes.
:::


Chapter 8 gave the running-cost formula. This chapter sets it beside the value of the time saved, so that you can answer "is this worth doing, and at what volume does it stop being worth it?" with arithmetic. **Every rate, price and plan term below is an invented example.** None is a statement about any platform. Take the real billing unit, the included amount and the overage rule from your platform's current price page on the day you decide, and write the date beside them.

## Step 1: running cost from volume

Monthly units = runs a month x billable steps per run. Cost = base price + overage on units above the included amount. The example plan: base Rs 1,500 a month, 2,000 units included, Rs 0.80 for each unit above. The example automation has 4 billable steps per run and runs 22 days a month.

| Runs per day | Runs a month | Units (runs x 4) | Units above 2,000 | Overage at Rs 0.80 | Monthly platform cost |
|-------------:|-------------:|----------:|---------:|---------------:|---------------:|
| 20 | 440 | 1,760 | 0 | Rs 0.00 | Rs 1,500.00 |
| 40 | 880 | 3,520 | 1,520 | Rs 1,216.00 | Rs 2,716.00 |
| 60 | 1,320 | 5,280 | 3,280 | Rs 2,624.00 | Rs 4,124.00 |
| 120 | 2,640 | 10,560 | 8,560 | Rs 6,848.00 | Rs 8,348.00 |

Check the 40-a-day row: 40 x 22 = 880 runs; 880 x 4 = 3,520 units; 3,520 - 2,000 = 1,520 above; 1,520 x 0.80 = Rs 1,216.00; plus the base Rs 1,500 gives Rs 2,716.00. At 20 runs a day the volume is inside the included units, so the cost is flat at the base price. Doubling the volume from 20 to 40 runs a day adds Rs 1,216 to the bill (Rs 1,500 to Rs 2,716), because the overage starts. Whether your tool's cost is flat, tiered or per use is the first thing to read.

## Step 2: the value of time saved

Use measured minutes (Chapter 12). The example: a person spent 7 minutes per case; after the automation the person spends 1 minute reading and approving. Net saving per run is 6 minutes, **after** the checking time, because checking is part of the new process. At an example staff cost of Rs 300 an hour, one run is worth 6 / 60 x 300 = Rs 30.

At 20 runs a day (440 a month) the monthly value is 440 x Rs 30 = Rs 13,200 (44 hours). Costs that do not change with volume are the base price Rs 1,500, upkeep of 2 hours for maintenance and fixes plus 1.5 hours for the weekly reviews of Chapter 19 (3.5 hours x Rs 300 = Rs 1,050). That makes Rs 2,550 in fixed monthly costs. Net per month: Rs 13,200 - Rs 2,550 = **Rs 10,650**.

The one-off build and test took 12 hours, 12 x Rs 300 = Rs 3,600. Payback is Rs 3,600 / Rs 10,650 = 0.34 months, about ten days. The break-even volume, where the value of the time saved equals the fixed costs, is Rs 2,550 / Rs 30 = 85 runs a month. The example automation at 440 runs is well above that.

## Step 3: the sensitivity that matters most

The estimate of minutes saved is the weakest number. Change only it:

| Net minutes saved per run | Value of time saved | Platform base plus upkeep | Net per month |
|--------------:|----------------:|-------------------:|------------------:|
| 1 | Rs 2,200.00 | Rs 2,550.00 | Rs -350.00 |
| 2 | Rs 4,400.00 | Rs 2,550.00 | Rs 1,850.00 |
| 3 | Rs 6,600.00 | Rs 2,550.00 | Rs 4,050.00 |
| 6 | Rs 13,200.00 | Rs 2,550.00 | Rs 10,650.00 |

At 1 minute saved per run the net is negative: 440 x 1 / 60 x 300 = Rs 2,200, less Rs 2,550 is Rs -350. At 2 minutes it is positive but thin. The break-even is 1.16 minutes per run: Rs 2,550 / 440 runs / Rs 300 x 60. The conclusion for an owner is not "automate" or "do not": it is "measure the minutes saved, because the decision depends on them". An automation whose only benefit is under about 1.2 minutes per run, at this volume and these costs, does not pay for itself in time alone. It may still be worth it for the errors it prevents or the speed it adds, in which case say so in the decision log, with the reason, and do not count the same benefit as both money and time.

## Step 4: when volume grows

At 60 runs a day (1,320 runs a month) the value is 1,320 x Rs 30 = Rs 39,600. The platform cost from the table is Rs 4,124.00, and upkeep labour Rs 1,050, so the net is Rs 39,600 - Rs 4,124.00 - Rs 1,050 = Rs 34,426.00. Growth helps because the marginal cost of a run (4 units x Rs 0.80 = Rs 3.20 above the included amount) is far below its value (Rs 30). The caution runs the other way: more volume means more failures to review, so re-read the weekly log (Chapter 19) when volume rises, and re-check the plan terms.

## What this arithmetic leaves out

- **Value that is not time:** fewer errors, faster replies, better records. Count them separately and say how you estimated them.
- **Hidden costs:** the time to fix a bad run, time spent when a platform changes, a second tool for logs, and AI-step charges (add them as a separate line if your tool bills AI steps separately).
- **Staff cost rate:** an hour of an owner's time is not always worth the same as an hour of a part-time helper's. Choose one stated rate and keep it.
- **Price changes:** platform plans, units and prices change. Recompute with the current page whenever the plan or the volume changes, and at every quarterly review (Chapter 10).

## Prompt: compute a cost and payback table



::: {.prompt}
::: {.box-title}
Copy-ready prompt — untested in this environment
:::

```
Input safety: use synthetic or redacted text only. Do not paste names, contact details or account numbers.
Using only the figures below, compute: runs a month, units a month (runs x billable steps), units above the included amount, overage cost, monthly platform cost, value of time saved (net minutes per run / 60 x hourly cost x runs), fixed upkeep cost, net per month, payback in months for the build cost, and the break-even number of runs a month. Show the arithmetic for every line and return a table with columns: item, working, result. Mark any missing figure as MISSING and do not estimate it. Runs per day: [number]. Days per month: [number]. Billable steps per run: [number]. Included units: [number]. Base price: [amount]. Overage per unit: [amount]. Net minutes saved per run: [number]. Hourly cost: [amount]. Upkeep hours a month: [number]. Build hours: [number].
```
:::



::: {.example}
::: {.box-title}
Practical example (hypothetical)
:::


*A hypothetical repair-parts seller ("Axle Row", a fictional name) estimated that its stock-alert automation would save 8 minutes a run. In the first month of measured data the saving was 1 minute, because staff re-checked every alert by hand. The owner did not switch it off: she wrote in the decision log that the net was negative, set a target of reducing hand-checks to a sample, and set a review in six weeks. At the review, the sample check was in place and the measured saving was 4 minutes.*

:::


::: {.checklist}
::: {.box-title}
Implementation checklist
:::


- [ ] The billing unit, included amount and overage are read from the current price page and dated.
- [ ] Monthly units are calculated at today's volume and at double.
- [ ] Minutes saved are measured, net of checking time.
- [ ] Break-even runs and break-even minutes per run are written down.
- [ ] Non-time benefits are listed separately with their basis.

:::


::: {.warning}
::: {.box-title}
Warning: common mistakes
:::


- **Counting gross minutes saved, with no allowance for checking.**
- **Assuming cost scales in a straight line.**
- **Using last year's price page.**

:::

::: {.endmatter}
::: {.takeaway}
::: {.box-title}
Key takeaways
:::

- Measure minutes saved; the decision depends on them.
- Cost is rarely a straight line.
- Keep time and non-time benefits apart.
:::

::: {.assignment}
::: {.box-title}
Practical assignment
:::

Complete the cost and payback table for one automation at today's volume and at double.
:::
:::
:::


::: {.part-royal}
# Chapter 21: Four Worked Designs

::: {.chapter-tag}
PART VII · CHAPTER 21
:::

::: {.objectives}
::: {.box-title}
Learning objectives
:::

- Read four filled design cards and compare them with your own.
- Add up units for a portfolio.
- Keep AI steps to bounded tasks.
:::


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

| Automation | Runs a month | Billable steps | Units a month | Manual minutes it replaces |
|-------------------|-----------:|-------------:|------------:|------------:|
| Enquiry intake | 240 | 5 | 1,200 | 960 |
| Overdue-invoice reminder (draft) | 60 | 6 | 360 | 360 |
| Document filing with an AI label | 440 | 7 | 3,080 | 880 |
| Booking confirmation | 180 | 4 | 720 | 540 |
| **Total** |  |  | 5,360 | 2,740 |

The four automations run 5,360 units a month against the example plan's 2,000 included: 5,360 - 2,000 = 3,360 units above, which at Rs 0.80 is Rs 2,688.00; plus the Rs 1,500 base price makes Rs 4,188.00. Document filing alone is 3,080 units, more than the included amount. Two lessons follow. First, a portfolio's cost cannot be read from one automation. Second, the most "valuable" automation by minutes (enquiry intake, 960 manual minutes) and the most expensive by units (document filing) are different automations: look at both columns.

The manual minutes total 2,740 a month, about 45.7 hours of work these four would replace before subtracting checking time. That figure is a ceiling, not a forecast.

## Prompt: compare a card against this model



::: {.prompt}
::: {.box-title}
Copy-ready prompt — untested in this environment
:::

```
Input safety: use synthetic or redacted text only. Do not paste names, contact details, account numbers or passwords.
Below is my design card. Compare it with these fields: purpose, trigger, steps with conditions, AI step, approval, errors and retries, switch-off, expected runs and limits, test cases. For each field return one of PRESENT, VAGUE or MISSING and quote the words you used to decide. Do not rewrite the card or add steps. Card: [paste]
```
:::



::: {.example}
::: {.box-title}
Practical example (hypothetical)
:::


*A hypothetical wedding-photographer's assistant ("Candid Line", a fictional name) drafted Design 2 for her own invoices and found that her "days overdue" column was typed by hand and sometimes blank. Under the rule that no draft is made from incomplete data, the first run produced nine exceptions and no drafts. She replaced the typed column with one computed from the due date, and the second run produced 31 drafts.*

:::


::: {.checklist}
::: {.box-title}
Implementation checklist
:::


- [ ] Each card names its trigger, steps with conditions, approval, errors, switch-off and expected runs.
- [ ] Units a month are computed for the whole portfolio, not one automation.
- [ ] The highest-volume automation is the first to have its cost checked.
- [ ] AI steps are limited to one bounded task with a fixed output.
- [ ] No design claims a tested result unless a test record exists.

:::


::: {.warning}
::: {.box-title}
Warning: common mistakes
:::


- **Describing the tool's screens instead of the design.**
- **Adding an AI step where a fixed template does the job.**
- **Forgetting that a reminder draft still needs a check against payment status.**

:::

::: {.endmatter}
::: {.takeaway}
::: {.box-title}
Key takeaways
:::

- The portfolio cost differs from the sum of impressions.
- Reminders need a payment-status check.
- A template can replace an AI step.
:::

::: {.assignment}
::: {.box-title}
Practical assignment
:::

Check one of your design cards against the nine fields and mark each PRESENT, VAGUE or MISSING.
:::
:::
:::


::: {.part-royal}
# Chapter 22: Exercises with Answer Keys

::: {.chapter-tag}
PART VII · CHAPTER 22
:::

::: {.objectives}
::: {.box-title}
Learning objectives
:::

- Apply the chapters' methods to new numbers.
- Check each answer against a worked key.
- Explain two judgement cases.
:::


Work each exercise on paper first, then check against the key. All data is invented. Every answer was computed by a script, and the working is shown so you can find where a difference comes from. Exercises 11 and 12 ask for judgement and have a model answer rather than one number.

## The exercises

**1. Score a process (Chapter 11).** A monthly stock-count sheet is done 12 times a month and takes 30 minutes each time. F = 2, R = 4, D = 3, S = 4. Use the book's weights (F x 1, R x 2, D x 2, S x 2, V x 1), the value bands of Chapter 11 and the 33-point line. What is the verdict?

**2. Map totals (Chapter 12).** A process has five steps with touch and wait-before times in minutes: (3, 0), (5, 30), (2, 120), (6, 0), (1, 240). Find total touch time, total waiting, cycle time and the touch share of the cycle.

**3. Duplicates (Chapter 13).** Eight requests arrive with these IDs: A1, A2, A1, A3, A2, A4, A4, A4. How many rows should be created and how many duplicates logged?

**4. Validation (Chapter 14).** Using the form rules of Chapter 14, give the rule results for these records. Q1: phone 9000000001, email p@example.com, date 2026-12-20, quantity 10, band A. Q2: phone 900000002 (nine digits), otherwise valid. Q3: email r.example.com, quantity 501. Q4: name is two spaces. Q5: date 2026-11-01, quantity 500, band D, otherwise valid.

**5. Retries (Chapter 15).** Base wait 2 minutes, multiplied by 3 after each failure, cap 30 minutes, four attempts. Give each wait and the total, with and without the cap.

**6. Alerts (Chapter 15).** Ten days of exception counts: 1, 2, 2, 3, 1, 2, 9, 2, 1, 2. How many days would alert at "more than 4", and at "more than 2"? Which would you choose, and what would you check next?

**7. Running cost (Chapter 20).** 30 runs a day, 20 days a month, 3 billable steps per run. Plan: 1,500 units included, base price Rs 900, overage Rs 1.20 a unit. Find units, units above, overage and monthly cost.

**8. Weekly check (Chapter 19).** Week A expected 80 runs; logged 80: 70 success, 6 exception, 3 retried, 1 failed. Week B expected 80; logged 75: 60 success, 12 exception, 1 retried, 2 failed. Limits: exceptions 10%, failures 2%, no missing runs. Do the row check, rates and flags.

**9. A clean test (Chapter 16).** An AI step got all 40 of 40 test cases right. What does the 95% upper-bound calculation say about the true error rate, and what does the "3 / n" shortcut say?

**10. Break-even minutes (Chapter 20).** Fixed monthly cost Rs 2,000, 200 runs a month, staff time valued at Rs 300 an hour. How many net minutes must be saved per run to break even?

**11. Judgement (Chapters 13 and 15).** After a temporary outage, a flow was set to retry. Customers then received two confirmation emails each. What was missing from the design, and what is the fix?

**12. Judgement (Chapter 17).** A helper posts a screenshot of an error to a group chat. You notice that it shows part of a key. List your first three actions in order.

## Answer key

**1.** Minutes a month: 12 x 30 = 360, value band 3 (180 to 479). Score: 2 + 4x2 + 3x2 + 4x2 + 3 = 2 + 8 + 6 + 8 + 3 = **27**. S is 4 (not 2 or less) and R and D are 3 or more, so no gate stops it, but 27 is under 33: **Later**.

**2.** Touch: 3 + 5 + 2 + 6 + 1 = **17** minutes. Waiting: 0 + 30 + 120 + 0 + 240 = **390** minutes. Cycle: 17 + 390 = **407** minutes. Touch share: 17 / 407 = **4.2%**. The work waits about 96% of the time.

**3.** Distinct IDs: A1, A2, A3, A4 = 4 rows created. Duplicates: 8 - 4 = **4** logged (second A1, second A2, second and third A4).

**4.** Q1: no failures, accepted. Q2: phone is not 10 digits. Q3: email shape wrong; quantity not 1 to 500 (two results). Q4: name missing, because trimmed it is empty. Q5: no failures: the date is the first day of the window and 500 is the upper limit of the quantity rule, both included. Accepted: Q1 and Q5; to the exception queue: Q2, Q3, Q4.

**5.** Without the cap: 2, 6, 18, 54 minutes, total 2 + 6 + 18 + 54 = **80**. With the cap of 30: 2, 6, 18, 30, total **56**. The fourth wait is limited from 54 to 30.

**6.** At "more than 4": **1** day (the count of 9). At "more than 2": **2** days (the 3 and the 9). The median is 2 and the total 25. The higher threshold fires only for the unusual day; the lower fires on an ordinary 3 as well. Choose "more than 4" provisionally and check the history for what a count of 5 to 8 would mean. Ten days is a short history: review after a month.

**7.** Units: 30 x 20 x 3 = **1,800**. Above included: 1,800 - 1,500 = **300**. Overage: 300 x 1.20 = Rs 360.00. Monthly cost: Rs 900 + Rs 360 = **Rs 1,260.00**.

**8.** Week A: 70 + 6 + 3 + 1 = 80, row check OK. Exception rate 6 / 80 = **7.5%**; failure rate 1 / 80 = **1.25%**; none missing. No flags. Week B: 60 + 12 + 1 + 2 = 75, row check OK. Exception rate 12 / 75 = **16.0%**; failure rate 2 / 75 = **2.7%**; 80 - 75 = **5** runs missing. Flags: exceptions, failures, missing runs. If week B follows a flagged week, it is a change request under the two-week rule.

**9.** 1 - 0.05^(1/40) = **7.2%**. The shortcut gives 3 / 40 = **7.5%**. The statement is not "the step is 100% right". It is "if the 40 cases were independent and representative, 40 clean cases are still consistent with a true error rate of up to about 7%". That is why an approval point stays.

**10.** Fixed cost per run: Rs 2,000 / 200 = Rs 10. Value of a minute: Rs 300 / 60 = Rs 5. Break-even: 10 / 5 = **2 minutes** net per run. Below two net minutes, time alone does not cover the fixed cost.

**11.** The retry repeated a step with a side effect (sending) with no key and no "already sent" check, so a first attempt that had in fact worked was sent again. Fix: write the key and a "confirmation sent" status in the record and check them before sending (Chapter 13), test case 4 with a forced retry, and enable retries only on steps where a repeat is safe.

**12.** (1) Replace the key in the service that issued it, then update the stored connection, so the exposed one no longer works. (2) Delete the screenshot where you can and ask the group who saw it. (3) Check the service's own activity view for use you do not recognise, and write the date, what happened and what was changed in the incident log. Investigation follows replacement, not the other way round. If personal data may have been exposed, take advice from a qualified person; this book does not tell you which duties apply.

::: {.endmatter}
::: {.takeaway}
::: {.box-title}
Key takeaways
:::

- Show the arithmetic.
- Check your working, not only the result.
- Judgement exercises have reasons, not one number.
:::

::: {.assignment}
::: {.box-title}
Practical assignment
:::

Complete all twelve exercises on paper, then mark them against the key and note any you got wrong.
:::
:::
:::


# Appendix: Visual Guides

Original diagrams for this edition. They show process logic only and contain no data.

![Anatomy of an automation](/home/user/Investing/digital-product-factory/ebooks/EB009/v2/diagrams/eb009-automation-anatomy.svg)

![The standard test cases](/home/user/Investing/digital-product-factory/ebooks/EB009/v2/diagrams/eb009-test-matrix.svg)

![Change control](/home/user/Investing/digital-product-factory/ebooks/EB009/v2/diagrams/eb009-change-control.svg)


# Appendix A: Practical Tutorial

**Tool:** Excel or Google Sheets, with the cost-and-test-log worksheet supplied in the package's worksheets folder. The expected-versus-actual test matrix is a text template in this tutorial, not a live automation.

**Functions used and their verification:** Division, IF, MAX, SUM, COUNT, MIN, INT, OR, COUNTIF. Each of IF, MAX, SUM, COUNT, MIN, INT, OR and COUNTIF was found with a one-line description on Google's published function list when checked on 8 December 2026.

**1. Business objective.** Check run-log arithmetic and cost estimates, and record each automation test as expected result, actual result and evidence before go-live.

**2. Required tools.** The tool above, and the worksheet in the package's worksheets folder.

**3. Synthetic input preparation.** Synthetic running cost: runs per day B2 = 20; days per month B3 = 22; billable steps per run B4 = 4; included units B6 = 2000; plan price B8 = 20; overage rate B9 = 0.01. Example values only, not prices. Synthetic log: Enquiry intake 180 runs, 166 success, 9 exception, 3 retried, 2 failed; Availability confirmation 120 runs, 101 success, 14 exception, 2 retried, 3 failed. Use synthetic values first. Do not enter real personal, client or confidential data until you have checked your tool's data settings.

**4. Step-by-step instructions.**

1. Running cost: B5 `=B2*B3*B4`; B7 `=MAX(0,B5-B6)`; B10 `=B7*B9`; B11 `=B8+B10`.
2. Log: G2 `=IF(B2=0,"",F2/B2)` (failure rate); H2 `=IF(B2=0,"",D2/B2)` (exception rate); same for row 3.
3. Row check: column I `=IF(COUNT(B2:F2)<5,"INCOMPLETE",IF(OR(MIN(B2:F2)<0,B2<>INT(B2),C2<>INT(C2),D2<>INT(D2),E2<>INT(E2),F2<>INT(F2)),"INVALID",IF(SUM(C2:F2)=B2,"YES","NO")))` (same for row 3). Enter every count, including genuine zeros: a blank cell gives INCOMPLETE, never YES. Aggregate check H4: `=IF(COUNTIF(I2:I3,"YES")=2,"YES","NO")`. The aggregate alone can hide offsetting errors across rows; the row check cannot.
4. Test matrix (copy into a new sheet): columns Case, Input, Expected, Actual, PASS/FAIL, Evidence. Write Expected before running the case. Mark PASS only if the whole expected result matches.
5. After any change, re-run every case in the matrix, not only the changed one (regression).

**5. Copy-ready prompt.** Not applicable. This tutorial uses no AI step.

**6. Expected output.** B5 = 1,760; B7 = 0; B11 = 20 (example values). Enquiry intake failure rate = 1.11%; availability exception rate = 11.67%; H4 = YES. (Expected values are calculated by hand or independently; they are not measured output.)

**7. Actual tested output.** Actual local test: LibreOffice headless recalculation, 29 Nov 2026. Normal case: B5, B11, G2, H3 and H4 match (pass). 120 runs per day: B7 = 8,560, B10 = 85.60, B11 = 105.60 (pass). Zero runs for Enquiry intake: G2 blank and H4 = NO, which correctly flags that the outcomes no longer add up to the runs (pass). The automation test matrix was NOT run on a live automation: none was built for this book.

**8. Common errors and edge cases.** A test marked PASS without its evidence (a screenshot, a log line, or a row export) is not a test record. Testing only the case that was changed misses breaks elsewhere: always re-run the full matrix. The plan price and overage rate are example values and must be replaced from the vendor's page with its date.

**9. Business implementation guidance.** Keep the matrix with the design card. Attach evidence for each FAIL and re-run it after the fix. Record the date and the tester.

**10. Limitations and unverified points.** No live automation was tested. Platform billing rules and prices were not verified; the cost sheet holds example values only.


# Appendix B: Case Studies (Hypothetical)

All case studies are hypothetical. Names, businesses and figures are invented to illustrate the method and do not describe real results.

## B1. A clinic builds an enquiry form intake

**Original problem and existing process.** A hypothetical dental clinic built a form-to-sheet intake with required fields. A duplicate case and a missing-field case were found in testing and fixed. The example is hypothetical.

**Result (hypothetical, in the example's own record).** All eight test cases passed before go-live; one live failure in the first month was logged.

**Risks and limitations.** The clinic handles personal data and checked its vendor's terms before use.

**Human verification.** A named person checks each output against its source before use.

## B2. A shop changes an automation safely

**Original problem and existing process.** A hypothetical shop changed its confirmation message by copying the live version, re-running the full matrix, and approving the change. The example is hypothetical.

**Result (hypothetical, in the example's own record).** The change passed all cases; the previous version was kept for restore.

**Risks and limitations.** A partial re-test would have missed the duplicate case.

**Human verification.** A named person checks each output against its source before use.



# Appendix C: Templates You Can Copy

Plain templates for the routines in this book. C1 and C8 are forms to copy; C2 to C7 list the columns of a sheet to set up, one row per item. They hold no example figures or recommendations, and none is a tested workbook. Record the date and initials on every use.

## C1. Design card

| Field | Entry |
|---|---|
| Name and purpose | |
| Owner and a second person | |
| Trigger and how fast it reacts (source and date read) | |
| Steps, each: when [condition], [action] using [data], record [result] in [log] | |
| Data map location | |
| AI step: task, fixed output, validation, approval point | |
| Human approval points | |
| Errors: exception, retry (count, waits, total), alert (who, one-line text) | |
| Expected runs and limits (exception rate, failure rate, oldest exception) | |
| Switch-off step (first switch; tested on) | |
| Version, last review date | |

## C2. Test plan

One row per test. Columns, in order:

| Column | What goes in it |
|---|---|
| Test | An ID such as T1 |
| Std case | Which of the eight standard cases it extends |
| What is tried | The synthetic input, with exact values |
| Expected | Written before Run 1 |
| Run 1, Run 2 | PASS or FAIL for each run |
| Evidence | A screenshot name, log line or row export |
| Date, initials | Who ran it and when |

## C3. Defect log

One row per failed test. Columns: ID; found by (test ID); what happened; cause; fix; date re-tested and result of the whole plan.

## C4. Change log

One row per change, written before the change. Columns: number; date; change and reason; version before and after; test result; approved by (name and date); outcome (done, rolled back, withdrawn).

## C5. Run log

One row per run. Columns: run number; date and time; automation and version; record ID (never a name); outcome (success, exception, retried, failed or duplicate); step that failed; message. The outcome counts must add up to the number of rows.

## C6. Connection register

One row per connection. Columns: ID; connection; access level granted; owner (role); last used; days idle at the review date; decision (keep, narrow, remove) with its date.

## C7. Weekly review line

One line per automation per week. Columns: week; runs expected; runs logged; outcomes as success / exception / retried / failed; row check (OK or does not add up); exception rate; failure rate; oldest open exception in days; flags; decision; initials.

## C8. Incident note

| Item | Entry |
|---|---|
| What happened, in one sentence | |
| First failed run and time | |
| Time found, and by what | |
| Items affected (list of identifiers) | |
| Switch used and time | |
| Fix and version | |
| Clean-up done, by whom, checked by | |
| One change to the design card | |


# References

Platform features, plans, limits and prices change frequently and are not stated as facts in this book; check each vendor's current documentation and price page before any decision. Data-protection, security and sector rules apply to automations that handle personal or financial data.

Sources used for statements of fact (all accessed 8 December 2026):

- MDN Web Docs, "429 Too Many Requests", developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/429.
- MDN Web Docs Glossary, "Idempotent", developer.mozilla.org/en-US/docs/Glossary/Idempotent.
- OWASP Cheat Sheet Series, "Secrets Management Cheat Sheet", cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html.
- Amazon Builders' Library, "Timeouts, retries, and backoff with jitter", aws.amazon.com/builders-library/timeouts-retries-and-backoff-with-jitter/.
- Google Docs Editors Help, "Google Sheets function list", support.google.com/docs/table/25273.

Every business, name, figure and result in the worked examples is invented for illustration. No automation or AI tool was run live for this book.

# Glossary

**AI step.** A point in an automation where a language model reads input and returns a bounded output.

**Alert.** A short message to a named person that an automation needs attention.

**Change control.** The routine for making, testing, approving and logging changes to a live automation.

**Data map.** A table recording each field, its source, destination, format and conversion rule.

**Design card.** A one-page specification for an automation, updated after testing.

**Exception route.** The path for records that fail validation; they go to a person for correction.

**Heartbeat check.** A comparison of the runs expected with the runs logged, used to find an automation that failed without an error.

**Idempotent.** Describes a step whose effect is the same whether it runs once or several times.

**Jitter.** A small random variation in the wait before a retry, so that many retries do not coincide.

**Key.** An identifier that is unique for each real item, used to detect duplicates.

**Kill switch.** The quickest safe way to stop an automation.

**Least privilege.** Giving a connection only the access its steps need.

**Rollback.** Restoring the previous working version of an automation.

**Secret.** A password, key or token that grants access and must not be written in cards, sheets, prompts or screenshots.

**Silent failure.** A failure that produces no error because nothing ran or nothing was done.

**Test matrix.** A list of test cases with expected and actual results, recorded for each run.

**Trigger.** The event that starts an automation.
