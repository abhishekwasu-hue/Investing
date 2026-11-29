# About this edition

This guide shows a non-programmer how to design, build, test and maintain business automations that use no-code workflow tools and AI steps. It is platform-neutral: the method stays the same when any particular product changes its screens, plans or prices.

It assumes you can use a spreadsheet and a few business apps. It does not teach programming. It covers the data map, the trigger and action design, the AI step with its validation, the error and log design, the test matrix, the credentials rule, the running cost, and change control.

**How to use it.** Read Chapters 1–3 before building anything. Build your first automation using Chapter 4, test it with the matrix in Chapter 6, and then use Chapter 10 for the rollout.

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

Prompts in this edition have **not** been run against live AI services. Each is marked untested. Record your own results on the test-tracking sheet supplied with the book.

# Copyright and disclaimer

Copyright © 2026. All rights reserved. No part of this publication may be reproduced for resale. Personal use of the templates in this book is permitted.

General educational guidance. Platform features, plans and prices change; check each vendor's current documentation and price page on the day you decide. Data-protection, security and sector rules apply to any automation that handles personal or financial data; take professional advice where needed.

*Author and publishing imprint: pending owner decision. No author name or imprint is printed in this edition.*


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


# Appendix: Visual Guides

Original diagrams for this edition. They show process logic only and contain no data.

![Anatomy of an automation](/home/user/Investing/digital-product-factory/ebooks/EB009/v2/diagrams/eb009-automation-anatomy.svg)

![The standard test cases](/home/user/Investing/digital-product-factory/ebooks/EB009/v2/diagrams/eb009-test-matrix.svg)

![Change control](/home/user/Investing/digital-product-factory/ebooks/EB009/v2/diagrams/eb009-change-control.svg)


# Appendix A: Practical Tutorial

**Tool:** Excel or Google Sheets, file templates/EB009_cost_and_test_log.xlsx. The expected-versus-actual test matrix is a text template in this tutorial, not a live automation.

**Functions used and their verification:** Division, IF, MAX, SUM (IF confirmed on Google's function list; MAX and SUM not confirmed there in this review)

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

**7. Actual tested output.** Actual local test: LibreOffice headless recalculation, 29 Nov 2026. Normal case: B5, B11, G2, H3 and H4 match (pass). 120 runs per day: B7 = 8,560, B10 = 85.60, B11 = 105.60 (pass). Zero runs for Enquiry intake: G2 blank and H4 = NO, which correctly flags that the outcomes no longer add up to the runs (pass). The automation test matrix was NOT run: no automation exists in this environment. Results: ebooks/business_workbook_fixture_results_2026-11-29.md.

**8. Common errors and edge cases.** A test marked PASS without its evidence (a screenshot, a log line, or a row export) is not a test record. Testing only the case that was changed misses breaks elsewhere: always re-run the full matrix. The plan price and overage rate are example values and must be replaced from the vendor's page with its date.

**9. Business implementation guidance.** Keep the matrix with the design card. Attach evidence for each FAIL and re-run it after the fix. Record the date and the tester.

**10. Limitations and unverified points.** No live automation was tested. Platform billing rules and prices were not verified; the cost sheet holds example values only. Google's MAX and SUM were not confirmed on the function list in this review.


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



# References

Accessed 28 November 2026. Competitor and platform information is recorded in research/COMPETITOR_SCAN.md. Platform features, plans, limits and prices change frequently and are not stated as facts in this book; check each vendor's current documentation and price page before any decision. Data-protection, security and sector rules apply to automations that handle personal or financial data.

# Glossary

**AI step.** A point in an automation where a language model reads input and returns a bounded output.

**Change control.** The routine for making, testing, approving and logging changes to a live automation.

**Data map.** A table recording each field, its source, destination, format and conversion rule.

**Design card.** A one-page specification for an automation, updated after testing.

**Exception route.** The path for records that fail validation; they go to a person for correction.

**Test matrix.** A list of test cases with expected and actual results, recorded for each run.

**Trigger.** The event that starts an automation.
