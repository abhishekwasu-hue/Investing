# About this edition

This guide shows a non-programmer how to design, build, test and maintain business automations that use no-code workflow tools and AI steps. It is platform-neutral: the method stays the same when any particular product changes its screens, plans or prices.

It assumes you can use a spreadsheet and a few business apps. It does not teach programming. It covers the data map, the trigger and action design, the AI step with its validation, the error and log design, the test matrix, the credentials rule, the running cost, and change control.

**How to use it.** Read Chapters 1–3 before building anything. Build your first automation using Chapter 4, test it with the matrix in Chapter 6, and then use Chapter 10 for the rollout. Part IV (Chapters 10–22) starts with that rollout and then covers choosing a platform, spreadsheets as a data store, forms, messages, documents, scheduled reports, approvals, privacy, reliability, documentation and handover, measuring value, and working with outside help.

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

Prompts in this edition have **not** been run against live AI services. Each is marked untested. Record your own results as you test them: the prompt, the date, the tool, the result and any corrections are enough.

# Copyright and disclaimer

Copyright © 2026. All rights reserved. No part of this publication may be reproduced for resale. Personal use of the templates in this book is permitted.

General educational guidance. Platform features, plans and prices change; check each vendor's current documentation and price page on the day you decide. Data-protection, security and sector rules apply to any automation that handles personal or financial data; take professional advice where needed.

*Author: Sharayu Gaigole.*


# Chapter 1: What No-Code Automation Is

::: {.part-royal}
::: {.chapter-open}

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

## Choosing what to automate: a scoring table

Not every repetitive task is worth automating. Before building, score each candidate process from 1 (low) to 3 (high) on five points, and reverse the score for risk:

| Point | Question |
|---|---|
| Frequency | How often does it happen? Daily scores 3; monthly scores 1. |
| Time per occurrence | How long does it take a person each time? |
| Data quality | Does the input arrive in a consistent, complete form? |
| Error cost (reversed) | If the automation gets it wrong, how much harm follows? Low harm scores 3. |
| Rule clarity | Can the rule be written in one or two plain sentences? |

*Hypothetical example.* An owner scores three candidates (column headings shortened from the five points above; error cost is the reversed score):

| Process | Freq. | Time | Data | Error cost | Rule | Total |
|---|---|---|---|---|---|---|
| Copy web enquiries to the sheet | 3 | 2 | 3 | 3 | 3 | 14 |
| Chase unpaid invoices | 2 | 2 | 2 | 1 | 2 | 9 |
| Draft replies to complaints | 2 | 3 | 1 | 1 | 1 | 8 |

The enquiry intake scores highest and is the natural first project. Chasing invoices can follow once the method is proven, with an approval point. Complaint replies stay with a person: the data is messy, the rule is unclear and a mistake is costly.

## Measuring the baseline before you build

Record how long the process takes by hand before you automate it, or you will not know whether the automation saved anything. For one or two weeks, note the number of occurrences and the minutes each takes. *Hypothetical example:* 110 enquiries in a week at about 3 minutes each is 330 minutes, or 5.5 hours. Keep this figure with the design card; Chapter 21 compares it with the measured time after go-live.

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


# Chapter 2: The Data Map

::: {.part-royal}
::: {.chapter-open}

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

:::

Every automation moves data from one place to another, and the most common cause of failure is data that does not match: a field called "phone" in one app and "mobile" in another, a date stored as text, an amount with a currency symbol that a calculation cannot read. A data map records each field, its source, its destination, and the rule that converts it. Building the map before the automation saves most of the debugging later.

## Build the map

For each automation, make a table with one row per field and these columns: source app, source field, format in source, destination app, destination field, format required, conversion rule, and whether the field is required. Where every field moves between the same two apps, write the apps once above the table. Three rows for a web form (source) that feeds a sheet (destination):

| Source field | Source format | Sheet field | Sheet format | Rule | Required? |
|---|---|---|---|---|---|
| Full name | Text | Customer name | Text, trimmed | Trim spaces | Yes |
| Enquiry date | Date and time | Date received | YYYY-MM-DD | Convert to date only | Yes |
| Budget | Dropdown text | Budget band | One of four bands | Map to band code | No |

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


## A complete map for an enquiry form

*Hypothetical example.* The map for a tutoring agency's enquiry form:

| Form field | Form format | Sheet field | Sheet format | Rule | Required? |
|---|---|---|---|---|---|
| Name | Text | Contact name | Text, trimmed | Trim spaces | Yes |
| Email | Text | Email | Valid email | Lower case; reject if no "@" and domain | Yes |
| Phone | Text | Phone | Digits with country code | Remove spaces and dashes; add the country code if missing | Yes |
| Subject | Dropdown | Subject code | One of six codes | Map by the subject list | Yes |
| Year group | Dropdown | Year | Number | Map label to number | Yes |
| Preferred days | Checkboxes | Days | Comma-separated list | Join selected days | No |
| Message | Long text | Notes | Text up to 1,000 characters | Trim; cut at 1,000 and flag | No |
| Submitted at | Date and time | Date received | YYYY-MM-DD | Convert to the business time zone, then to date | Yes |

## Recording the sample check

Apply the map by hand to ten records and record the result for each:

| Record | Fields mapped | Unmapped fields | Result |
|---|---|---|---|
| 1–7 | All | None | PASS |
| 8 | 7 of 8 | Phone: contains letters ("call after 5") | Exception |
| 9 | All | None | PASS |
| 10 | 7 of 8 | Subject: "other" typed into a free-text box on an older form | Exception |

Eight of ten records passed. The two exceptions are not errors in the map; they show where the form allows bad input. The fix belongs at the source: a phone field that accepts digits only, and an old form that is retired. Chapter 13 covers form design.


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


# Chapter 3: Design Cards

::: {.part-royal}
::: {.chapter-open}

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


## A design card, filled in

*Hypothetical example.* The card for the enquiry intake:

| Field | Entry |
|---|---|
| Name and purpose | Enquiry intake: copy each web enquiry to the enquiry sheet and notify the owner, to remove hand copying (baseline 5.5 hours a week). |
| Owner | The agency owner. |
| Trigger | New form submission; expected 80–150 a week. |
| Steps | 1. When a submission arrives, check required fields using the data map, and record the result in the log. 2. When all required fields pass, add a row to the enquiry sheet using the mapped values, and record the row ID in the log. 3. When the row is added, send the owner a one-line notification with the row ID, and record "notified" in the log. |
| Data map | Linked: Enquiry intake map, version 2. |
| AI step | None in version 1. |
| Human approval points | None: no message goes to the customer. |
| Errors and logs | Failed validation goes to the exception sheet; a temporary failure is retried 3 times, 5 minutes apart; anything unresolved alerts the owner. Log: run log sheet. |
| Test record | Matrix version 1: 8 cases passed and 1 not applicable (date recorded on the matrix). |
| Switch-off step | Turn off the flow in the builder; the form keeps collecting, and new submissions are copied by hand from the form's own response list. |
| Cost | About 440 runs a month × 3 billable steps = 1,320 units (Chapter 8). |
| Last review date | Recorded at each quarterly review. |

A person who has never seen the automation could switch it off, explain what it does and check its output from this card alone. That is the test of a good card.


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


# Chapter 4: Building Your First Automation

::: {.part-emerald}
::: {.chapter-open}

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

## Prompt: Check the build against the design card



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


## A build log

Keep a short build log as you add each step. It shows which steps were tested and helps later when something breaks:

| Step added | Test record | Expected | Actual | Result |
|---|---|---|---|---|
| Trigger: new submission | Test enquiry 1 | Flow runs once | Ran once | PASS |
| Validation of required fields | Test enquiry 2 (no phone) | Goes to exception sheet | Went to exception sheet | PASS |
| Add row to sheet | Test enquiry 1 | Row with mapped values | Date in wrong time zone | FAIL |
| Add row (time zone fixed) | Test enquiry 1 | Row with mapped values | As expected | PASS |
| Notification | Test enquiry 1 | One message with row ID | As expected | PASS |
| Log step | Test enquiry 1 | One log line | As expected | PASS |

## Triggers that run on a schedule or by checking

Some triggers fire as soon as the event happens; others check for new records at intervals, and the interval may depend on your plan. Read your platform's documentation on how each trigger you use works, and record it on the design card. A checking interval matters when the business needs a quick response, and it affects how duplicates are handled if a record changes between checks (Chapter 19).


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


# Chapter 5: AI Steps with Validation

::: {.part-emerald}
::: {.chapter-open}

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

## Reading the test results

*Hypothetical example.* A car-repair garage tested an AI step that labels service requests (the full case is at the end of this chapter). Its 30 test requests, recorded by the label the person expected and the label the AI step returned:

| Expected label | Tested | Correct | Incorrect | Unclear |
|---|---|---|---|---|
| Brakes | 8 | 8 | 0 | 0 |
| Engine | 7 | 6 | 1 | 0 |
| Electrical | 6 | 5 | 0 | 1 |
| Bodywork | 5 | 5 | 0 | 0 |
| Other | 4 | 2 | 1 | 1 |
| **Total** | **30** | **26** | **2** | **2** |

26 of 30 correct is 86.7 percent. The breakdown shows where the misses fall: both incorrect labels and one unclear label involved "engine" or "other", where customers described symptoms rather than parts. The garage added two example descriptions to the prompt, repeated the full test with 30 new requests, and kept the review queue for anything unclear.

## Validation rules, written out

| Output | Rule | If it fails |
|---|---|---|
| Label | Exactly one value from the five labels | Review queue, reason "label not in list" |
| Extracted date | Valid date, not in the future | Review queue, reason "date invalid" |
| Extracted amount | Number greater than 0 | Review queue, reason "amount invalid" |
| Line items and total | Sum of lines equals total, to the cent | Review queue, reason "total mismatch" |
| Draft message | Contains no placeholder text and no figure not in the input | Approval queue with the difference highlighted |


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


# Chapter 6: The Testing Matrix

::: {.part-emerald}
::: {.chapter-open}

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


## A matrix, filled in

*Hypothetical example.* The enquiry intake matrix after the first full run, with the design card's own condition added as case 9:

| # | Case | Expected | Actual | Result | Evidence |
|---|---|---|---|---|---|
| 1 | Complete enquiry | Row added; owner notified; log "success" | As expected | PASS | Row ID and log line |
| 2 | No phone | Exception sheet; no row; log "exception" | As expected | PASS | Exception row |
| 3 | Date near midnight in another time zone | Date converted to the business time zone | Date one day early | FAIL | Row export |
| 4 | Submitted twice | One row; duplicate logged | As expected | PASS | Log lines |
| 5 | Message of 1,200 characters | Notes cut at 1,000 and flagged | As expected | PASS | Row export |
| 6 | Subject not in list | Exception sheet, "unmapped subject" | As expected | PASS | Exception row |
| 7 | Human route | Not applicable in version 1 (no approval point) | — | N/A | Card note |
| 8 | Sheet connection off | Retried 3 times; alert; no partial row | As expected | PASS | Alert and log |
| 9 | Year group missing | Exception sheet | As expected | PASS | Exception row |

Case 3 failed. After the time zone fix, all cases were re-run, not just case 3, and all passed. A case that does not apply is marked N/A with the reason, never PASS.

## Evidence that someone else can check

A PASS without evidence is an opinion. For each case, keep something another person could inspect: the log line with its run ID, an export of the row, a screenshot of the exception sheet, or the alert message. Store the evidence in one folder per matrix version, named with the automation, the version and the date.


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


# Chapter 7: Errors, Logs and Alerts

::: {.part-orange}
::: {.chapter-open}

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


## A log summary, worked

The worksheet supplied with this book contains a synthetic log for two automations. The summary a log check produces:

| Name | Runs | Success | Exception | Retried | Failed |
|---|---|---|---|---|---|
| Enquiry intake | 180 | 166 (92.22%) | 9 (5.00%) | 3 (1.67%) | 2 (1.11%) |
| Availability confirmation | 120 | 101 (84.17%) | 14 (11.67%) | 2 (1.67%) | 3 (2.50%) |
| **Both** | **300** | **267 (89.00%)** | **23 (7.67%)** | **5 (1.67%)** | **5 (1.67%)** |

*Synthetic data.* Each row's outcomes add up to its runs; the worksheet checks this for every row. The availability confirmation has more than twice the exception rate of the intake, which points to a data problem in its source. The next step is to read its 14 exceptions and group them by reason, not to adjust the threshold.

## Setting the thresholds

Write thresholds on each design card, based on the first month's log rather than a guess. *Hypothetical example:* the intake's exception rate was about 5 percent in its first month, so the owner sets an alert if the weekly rate exceeds 10 percent, or if any exception is older than two working days. The availability confirmation gets a temporary threshold while its data problem is fixed, with a review date.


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


# Chapter 8: Credentials and Running Cost

::: {.part-orange}
::: {.chapter-open}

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

**Monthly cost = plan price + (monthly units − units included in the plan) × overage rate**

The second part applies only when monthly units exceed the included units; otherwise the cost is the plan price. If your plan is priced differently, for example in fixed tiers with no overage rate, use the rule stated on its price page instead.

Keep the calculation with the design card. Recalculate when the plan, the volume or the number of steps changes.

The cost and test log workbook supplied with this book (EB009_cost_and_test_log.xlsx) includes a cost calculator with the formulas. Enter your platform's own figures; the book does not provide any.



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

## Running cost, worked from the worksheet

The worksheet's cost calculator uses synthetic plan figures (example values only, not any platform's prices):

| Item | Normal volume | High volume |
|---|---|---|
| Runs per day | 20 | 120 |
| Days per month | 22 | 22 |
| Billable steps per run | 4 | 4 |
| Monthly units | 20 × 22 × 4 = 1,760 | 120 × 22 × 4 = 10,560 |
| Included units | 2,000 | 2,000 |
| Units over the plan | 0 | 10,560 − 2,000 = 8,560 |
| Overage at 0.01 per unit | 0.00 | 85.60 |
| Plan price | 20.00 | 20.00 |
| **Monthly cost** | **20.00** | **105.60** |

Volume growth, not the plan price, drives the cost. If the business expects growth, recalculate at the expected volume before committing, and compare with the next plan up on the platform's current price page.

## Cost against value, worked

*Hypothetical example.* The enquiry intake replaced about 3 minutes of hand copying for each of 440 enquiries a month: 1,320 minutes, or 22 hours. After go-live, the owner logs 22 exceptions in the month at about 5 minutes each (110 minutes) and four weekly log checks at 15 minutes each (60 minutes): 170 minutes in all. The net time saved is 1,320 − 170 = 1,150 minutes, about 19.2 hours a month, against a monthly platform cost from the calculation above. Record both figures with the date, and repeat the comparison at each portfolio review (Chapter 10).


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


# Chapter 9: Change Control and Maintenance

::: {.part-orange}
::: {.chapter-open}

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


## A change log, filled in

*Hypothetical example.* The enquiry intake's change log over two quarters:

| Version | Change and reason | Matrix result | Approved | Watch period |
|---|---|---|---|---|
| 1.0 | First live version | 8 passed, 1 N/A | Owner | 3 days, no failures |
| 1.1 | Time zone fix after a near-midnight error | All re-run; passed | Owner | 3 days, no failures |
| 1.2 | New "preferred tutor" field added to the form | Duplicate case failed; fixed; all re-run, passed | Owner | 3 days, one exception (old form), resolved |
| 2.0 | AI step added to label the subject of free-text enquiries | Full matrix plus 30-item AI test; passed | Owner | 5 days with every label checked by hand |

The version number rises by a whole number when the automation's behaviour changes significantly (such as adding an AI step), and by a decimal for smaller changes. Whatever scheme you use, write it down and keep to it.

## Restoring a previous version

Test the restore once, before you need it: make a small change on a copy, restore the previous version, and run the normal case. Record how long the restore took and the steps, and add them to the runbook (Chapter 20).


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


# Chapter 10: Rollout and the Automation Portfolio

::: {.part-navy}
::: {.chapter-open}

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

:::

Automation is most useful as a portfolio: a set of automations, each with a design card, a test record and an owner, managed together. This chapter sets out a 90-day rollout that adds automations one at a time, and a portfolio review that decides what to keep, change or retire.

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


## A portfolio register, filled in

*Hypothetical example.* A business with four automations at its quarterly review:

| Name | Status | Exception rate | Monthly cost | Net time saved per month | Decision |
|---|---|---|---|---|---|
| Enquiry intake | Live | 5.0% | Within plan | 19.2 h | Keep |
| Availability confirmation | Live | 11.7% | Within plan | 6 h | Change: fix free-text calendar field |
| Invoice reminder drafts | Testing | — | — | Not yet measured | Continue testing; approval point stays |
| Weekly sales summary | Live | 0% | Within plan | 1.5 h | Keep; check totals monthly |

Each decision has a reason taken from the data in the row, and one owner. Decisions are revisited at the next review; nothing stays "under review" indefinitely.

## Choosing the next automation

After the first review, return to the scoring table in Chapter 1. Rescore the remaining candidates with what you have learned: data quality scores often fall once you look closely, and error-cost scores rise when customers are involved. Add one automation at a time, each with the full method.


::: {.example}
::: {.box-title}
Practical example (hypothetical)
:::


*A hypothetical events-hire business ("Stage Crew", a fictional name) completed the 90-day rollout with two live automations: enquiry intake and availability confirmation. The first portfolio review found that the availability confirmation had a higher exception rate than the intake, because one calendar field used free text. The owner changed the field to a fixed list, re-ran the matrix, and kept the automation.*

:::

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


# Chapter 11: Choosing a Platform

::: {.part-navy}
::: {.chapter-open}

::: {.chapter-tag}
PART IV · CHAPTER 11
:::

::: {.objectives}
::: {.box-title}
Learning objectives
:::

- Write platform requirements before comparing products.
- Check each platform on its own dated pages.
- Run a trial with the full matrix.
:::

:::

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


::: {.example}
::: {.box-title}
Practical example (hypothetical)
:::


*A hypothetical yoga studio compared two platforms for its booking intake. One had a longer list of connectors, but its run history on the affordable plan was kept for a short period only, and the studio needed a month of history for its weekly checks and monthly review. The other kept a longer history and allowed log export. The studio chose the second, recorded the reasons and the page dates, and set a reminder to recheck the terms at the quarterly review. The details are invented for illustration.*

:::


::: {.checklist}
::: {.box-title}
Implementation checklist
:::


- [ ] Requirements were written before looking at platforms.
- [ ] Each candidate was checked on its own current pages, with dates.
- [ ] Unanswered questions are recorded as "not stated".
- [ ] A trial ran the full matrix on test data.
- [ ] Design cards, maps and matrices are kept outside the platform.

:::


::: {.warning}
::: {.box-title}
Warning: common mistakes
:::


- **Choosing by the length of the connector list.**
- **Assuming what counts as a billable step.**
- **Keeping the only copy of the design inside the platform.**

:::

::: {.endmatter}
::: {.takeaway}
::: {.box-title}
Key takeaways
:::

- A blocker rules a platform out.
- Record 'not stated' rather than assuming.
- Keep the design outside the platform.
:::

::: {.assignment}
::: {.box-title}
Practical assignment
:::

Write your requirements and check two candidate platforms against the question table, recording page addresses and dates.
:::
:::
:::


# Chapter 12: Spreadsheets as a Data Store

::: {.part-navy}
::: {.chapter-open}

::: {.chapter-tag}
PART IV · CHAPTER 12
:::

::: {.objectives}
::: {.box-title}
Learning objectives
:::

- Structure a sheet as a reliable data store.
- Read and write rows by identifier.
- Recognise when to move to a database.
:::

:::

Many small-business automations read from or write to a spreadsheet. A spreadsheet is a sensible place to start: everyone can see it, and it needs no new software. But a sheet designed for people to read is often hard for an automation to use reliably. Merged cells, totals in the middle of data, colours that carry meaning, and columns that change order all break automations. This chapter sets out the rules that make a sheet a dependable data store, and the signs that it is time to move to a proper database.

## Structure rules

1. **One header row,** in row 1, with short, unique column names that never change without a change request (Chapter 9).
2. **One record per row,** with nothing else in the data area: no blank rows, subtotals or notes.
3. **A unique identifier** in the first column, created once and never reused.
4. **One kind of value per column:** dates in a date column, numbers without currency symbols in a number column (Chapter 2).
5. **Fixed lists through validation,** so that people choose from a list rather than typing.
6. **No merged cells, and no meaning in colour alone;** if a colour means something, add a status column.
7. **Formulas in separate, protected columns,** or on a separate sheet, so that an automation never writes over them.
8. **Separate sheets** for data, lookups, exceptions and the run log.

## Reading and writing safely

Automations should find rows by the identifier, not by row number, because row numbers change when someone sorts or deletes. When an automation updates a row, it should change only the columns it owns, listed on the design card. Columns that people edit should be separate from columns the automation writes, so that both do not change the same cell.

## Protecting the sheet

Limit edit access to the people who need it. Protect the header row, the identifier column and formula columns. Keep version history switched on and know how to restore a version. Before any change to the columns, make a copy and follow the change routine.

## Checking the sheet regularly

Add a simple check row or check sheet that counts records, blank required cells and duplicate identifiers. *Hypothetical example:* a check sheet shows 412 records, 3 blank required cells and 0 duplicate identifiers. The owner fixes the three blanks at the weekly check. A rising count of blanks usually means a form or a person is bypassing validation.

## Signs it is time to move

A spreadsheet stops being the right store when:

- several people and automations edit it at the same time and changes collide;
- it is large enough that it becomes slow to open or recalculate;
- you need relationships between records that lookups cannot handle reliably;
- you need detailed control over who can see which rows.

Moving is a project in its own right: run it through the change routine (Chapter 9), with a data map (Chapter 2) from the old structure to the new.


::: {.example}
::: {.box-title}
Practical example (hypothetical)
:::


*A hypothetical cleaning company kept its jobs in a sheet with colour-coded statuses and a total row under each week. Its first automation failed whenever a new week was added, because the total row sat in the data. The owner moved the totals to a summary sheet, added a status column instead of colours and an identifier column, and the automation then ran without those failures. The details are invented for illustration.*

:::


::: {.checklist}
::: {.box-title}
Implementation checklist
:::


- [ ] One header row, one record per row, a unique identifier.
- [ ] Fixed lists use validation; meaning is never in colour alone.
- [ ] Formulas sit in protected columns or a separate sheet.
- [ ] Automations find rows by identifier and write only their own columns.
- [ ] A check sheet counts records, blanks and duplicates.

:::


::: {.warning}
::: {.box-title}
Warning: common mistakes
:::


- **Totals and notes inside the data area.**
- **Finding rows by row number.**
- **People and automations writing to the same cells.**

:::

::: {.endmatter}
::: {.takeaway}
::: {.box-title}
Key takeaways
:::

- One header row, one record per row, one identifier.
- People and automations should not write the same cells.
- A check sheet shows blanks and duplicates.
:::

::: {.assignment}
::: {.box-title}
Practical assignment
:::

Restructure one sheet used by an automation to the eight rules and add a check sheet.
:::
:::
:::


# Chapter 13: Forms and Intake Design

::: {.part-navy}
::: {.chapter-open}

::: {.chapter-tag}
PART IV · CHAPTER 13
:::

::: {.objectives}
::: {.box-title}
Learning objectives
:::

- Design form fields to match the data map.
- Write clear confirmations and notices.
- Test and retire forms properly.
:::

:::

Most automations begin with an intake: a web form, a booking request, an order or an email. The quality of everything after it depends on the quality of what comes in. Fixing data at the source is cheaper than catching it later in validation. This chapter shows how to design forms that produce clean, complete data, tell people what will happen next, and collect only what the business needs.

## Ask only for what you need

Every field should have a purpose on the design card. Fields that are not used downstream add effort for the person filling in the form and may add data-protection obligations (Chapter 18). Remove them.

## Design each field for its data

| Need | Field design |
|---|---|
| A choice from a known set | Dropdown or option buttons with the exact list from the data map |
| A date | A date picker, not free text |
| A number | A number field with a minimum and maximum |
| An email address | An email field with format checking |
| A phone number | A field with format guidance and an example |
| Free description | A long-text field with a character limit |

Mark required fields clearly and make the form refuse to submit without them. Where a field is optional, decide what the automation does when it is empty and write it in the data map.

## Help the person filling it in

Use plain labels and a short example where the format matters. Group related fields. Keep the form as short as the purpose allows. After submission, show a confirmation that says what happens next and when: "We reply within one working day." If the automation sends a confirmation message, it should repeat the key details so the person can spot a mistake.

## Consent and notices

If the form collects personal data, tell people who you are, what you will use the data for and how to contact you, in plain words near the submit button, with a link to your privacy notice. Where you want to send marketing messages, ask separately and do not tick the box in advance. The rules differ by country; check them with a qualified adviser (Chapter 18).

## Protecting against spam and duplicates

Public forms attract automated spam. Use the spam protection your form tool offers, and add a check in the automation for obvious junk, routing it to the exception list rather than deleting it unseen. To reduce duplicates, show a clear confirmation so people do not submit twice, and give each submission an identifier that the automation checks (Chapter 19).

## Testing a form

Test a form as you would an automation: submit complete, incomplete, oddly formatted and duplicate entries, and check what arrives. Ask one person who has never seen it to fill it in while you watch, without helping. Their hesitations show where labels are unclear.

## Retiring old forms

Old versions of a form, still linked from old pages or emails, are a common source of bad data. When you replace a form, close the old one with a message pointing to the new one, and search your website and templates for links to it.


::: {.example}
::: {.box-title}
Practical example (hypothetical)
:::


*A hypothetical tutoring agency found that a tenth of its enquiries arrived with a subject typed as free text. The cause was an old form still linked from a newsletter. The owner closed the old form with a pointer to the new one, and the share of unmapped subjects in the exception list fell sharply over the following month, by its own log. The details are invented for illustration.*

:::


::: {.checklist}
::: {.box-title}
Implementation checklist
:::


- [ ] Every field has a purpose on the design card.
- [ ] Field types match the data map; required fields are enforced.
- [ ] The confirmation says what happens next.
- [ ] Notices and consent are clear; marketing consent is separate and not pre-ticked.
- [ ] Old forms are closed and their links removed.

:::


::: {.warning}
::: {.box-title}
Warning: common mistakes
:::


- **Free-text fields where a list would do.**
- **Collecting data nobody uses.**
- **Leaving old forms open.**

:::

::: {.endmatter}
::: {.takeaway}
::: {.box-title}
Key takeaways
:::

- Fix data at the source.
- Collect only what has a purpose.
- Close old forms.
:::

::: {.assignment}
::: {.box-title}
Practical assignment
:::

Review one intake form against the field table and test it with five awkward entries.
:::
:::
:::


# Chapter 14: Email and Message Automations

::: {.part-navy}
::: {.chapter-open}

::: {.chapter-tag}
PART IV · CHAPTER 14
:::

::: {.objectives}
::: {.box-title}
Learning objectives
:::

- Build message templates with fallbacks.
- Separate service and marketing messages.
- Test messages safely.
:::

:::

Sending a message automatically is one of the most common uses of no-code tools: booking confirmations, payment reminders, follow-ups and internal notifications. It is also one of the riskiest, because a mistake reaches a customer at once and cannot be recalled. This chapter covers templates with merge fields, the difference between service and marketing messages, approval points, sending limits and testing with safe addresses.

## Templates with merge fields

A message template has fixed text and merge fields that are filled from the data, such as the customer's first name, the booking date or the invoice number. Write each template once, check it, and give it a version number. For every merge field, decide what happens if the value is empty: a sensible fallback ("Hello,") or routing to the exception list. A message that says "Dear [First name]" or "Dear ," damages trust.

## Service messages and marketing messages

Distinguish two kinds of message:

- **Service messages** are needed to deliver what the customer asked for: a booking confirmation, a receipt, a reminder of an appointment.
- **Marketing messages** promote products or offers.

Many countries have rules on marketing messages, such as needing consent and offering a simple way to unsubscribe, and some apply rules to service messages too. Keep the two separate in your automations, record consent where it is needed, and check the rules that apply to you with a qualified adviser.

## When a person must approve

Put an approval point before messages that:

- contain AI-drafted text (Chapter 5);
- mention money owed, penalties or legal matters;
- respond to a complaint;
- go to a large list at once.

The approver sees the message exactly as it will be sent, with the data it came from.

## Sending limits and timing

Email and messaging services often limit how many messages an account can send in a period, and sending too many too quickly can harm delivery. Check the limits on your services' own pages and record them on the design card. Schedule bulk sends in batches. Respect the time of day: an automated reminder at midnight may be accurate and still annoying.

## Testing with safe addresses

Never test a message automation against real customer addresses. Use a test list of addresses you control, covering each template and each fallback. Check the subject, sender name, every merge field, links, and how the message looks on a phone. Add the message cases to the matrix: empty merge field, very long name, special characters, and a forced failure of the sending step.



::: {.prompt}
::: {.box-title}
Copy-ready prompt — untested in this environment
:::

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Here is a message template with merge fields in [square brackets], and five test records. For each record, write the message as it would be sent, and list any merge field that is empty or would produce odd text. Do not change the template wording. Template: [paste] Records: [paste]
```
:::


## Logging what was sent

Log each message sent with the run identifier, template version, recipient identifier (not the full address where an identifier will do) and time. If a customer asks what they were sent, or a template turns out to contain an error, the log tells you who received which version.


::: {.example}
::: {.box-title}
Practical example (hypothetical)
:::


*A hypothetical physiotherapy practice automated appointment reminders. Testing with its own addresses showed that patients booked by phone had no first name in the system, so reminders began "Hello ,". The practice added a fallback greeting and a matrix case for the empty name. It kept reminders as service messages only and sent its newsletter separately to people who had agreed to receive it. The details are invented for illustration.*

:::


::: {.checklist}
::: {.box-title}
Implementation checklist
:::


- [ ] Every template is versioned, with a fallback for each merge field.
- [ ] Service and marketing messages are separate; consent is recorded where needed.
- [ ] Sensitive messages pass an approval point.
- [ ] Sending limits are on the design card; bulk sends are batched.
- [ ] Tests use only addresses I control.

:::


::: {.warning}
::: {.box-title}
Warning: common mistakes
:::


- **Testing on real customers.**
- **Merge fields with no fallback.**
- **Mixing marketing into service messages.**

:::

::: {.endmatter}
::: {.takeaway}
::: {.box-title}
Key takeaways
:::

- Never test on real customers.
- Sensitive messages need approval.
- Log the template version sent.
:::

::: {.assignment}
::: {.box-title}
Practical assignment
:::

Add a fallback for each merge field in one template and test it with your own addresses.
:::
:::
:::


# Chapter 15: Documents and Files

::: {.part-navy}
::: {.chapter-open}

::: {.chapter-tag}
PART IV · CHAPTER 15
:::

::: {.objectives}
::: {.box-title}
Learning objectives
:::

- Generate documents from locked templates.
- Name and route files by identifier.
- Validate extracted fields.
:::

:::

Automations can create documents from templates, file incoming attachments in the right folder, and extract information from receipts or forms. These tasks save a great deal of handling, and they also create risks: a document with a wrong figure, a file in the wrong client's folder, or an extracted amount that nobody checked. This chapter covers document generation, file naming and routing, extraction with validation, and keeping files under control.

## Generating documents from templates

A document template, such as a quote, a letter or a certificate, has fixed text and fields filled from your data, like a message template (Chapter 14). Keep templates in one folder, with version numbers, and lock the fixed text. For documents that commit the business to anything, such as quotes, contracts or invoices, put an approval point before the document is sent, with the source data shown beside it.

## Naming and routing files

Decide a naming rule and apply it in every automation: for example, client identifier, document type, date in year-month-day order and version, such as C0142_quote_2026-03-14_v1. Route files to folders by the identifier, never by a name typed by a person, because two clients can share a name. Log the destination of every file the automation saves.

## Extracting information from documents

Extracting fields from receipts, invoices or forms is a common AI step. Treat it like any other AI step (Chapter 5): a fixed list of fields, a fixed output format, and validation before use. Useful checks include:

| Field | Check |
|---|---|
| Date | Valid, not in the future, within the expected period |
| Supplier | On the approved supplier list, or routed to review |
| Total | Greater than zero; equal to the sum of lines plus tax where both are extracted |
| Tax amount | Consistent with the rate rules you have set with your adviser, or routed to review |
| Reference number | Matches the expected pattern; not already recorded (duplicate check) |

*Hypothetical example.* Of 50 test receipts, extraction passed validation on 43. The 7 that failed went to review: 4 had handwritten totals, 2 were photos taken at an angle, and 1 was a duplicate. The owner kept the review queue and asked staff to photograph receipts flat.

## Keeping files under control

- Store originals as well as extracted data, so any figure can be checked against its source.
- Keep files for the period your record rules require, and delete them when that period ends, following a written rule.
- Limit access to folders holding personal or financial documents.
- Back up the folders, and test a restore (the companion book *AI Productivity for Entrepreneurs*, Chapter 16, covers backups for the owner's own files).

## Testing document automations

Add document cases to the matrix: a template field empty, a very long value, special characters in names, a file with the same name as an existing file, and an unreadable attachment. Open every generated test document and read it in full before go-live.


::: {.example}
::: {.box-title}
Practical example (hypothetical)
:::


*A hypothetical training provider generated completion certificates from a sheet. A test revealed that course names longer than 40 characters ran off the edge of the certificate. The template was changed to allow two lines, a matrix case was added for long names, and every certificate in the first live week was checked by hand. The details are invented for illustration.*

:::


::: {.checklist}
::: {.box-title}
Implementation checklist
:::


- [ ] Templates are versioned and locked; committing documents pass approval.
- [ ] Files follow one naming rule and are routed by identifier.
- [ ] Extracted fields are validated, with a review queue.
- [ ] Originals are kept for the required period and access is limited.
- [ ] Generated test documents were read in full.

:::


::: {.warning}
::: {.box-title}
Warning: common mistakes
:::


- **Routing files by names people type.**
- **Using extracted figures without validation.**
- **Discarding the original after extraction.**

:::

::: {.endmatter}
::: {.takeaway}
::: {.box-title}
Key takeaways
:::

- Keep originals with extracted data.
- Committing documents need approval.
- Read every generated test document.
:::

::: {.assignment}
::: {.box-title}
Practical assignment
:::

Write a naming rule and an extraction validation table for one document automation.
:::
:::
:::


# Chapter 16: Scheduled Reports and Summaries

::: {.part-navy}
::: {.chapter-open}

::: {.chapter-tag}
PART IV · CHAPTER 16
:::

::: {.objectives}
::: {.box-title}
Learning objectives
:::

- Design reports around a decision.
- Show freshness and check totals.
- Use AI summaries safely.
:::

:::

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



::: {.prompt}
::: {.box-title}
Copy-ready prompt — untested in this environment
:::

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Write three sentences summarising the table below for the owner. Use only numbers that appear in the table and state each one exactly as written. Do not give reasons or advice. Table: [paste]
```
:::


## Testing a report

Test the report with a known data set where you have calculated the expected figures by hand, with an empty period, with a source that has not updated, and with a deliberately mismatched total. Each should produce the expected output or alert.


::: {.example}
::: {.box-title}
Practical example (hypothetical)
:::


*A hypothetical florist received a daily orders report that looked normal for a week while the source sheet had stopped updating after a column was renamed. After the incident, the report added "data last updated" at the top and a check that refused to send if the source was more than a day old, alerting the owner instead. The details are invented for illustration.*

:::


::: {.checklist}
::: {.box-title}
Implementation checklist
:::


- [ ] Each report states the decision it supports.
- [ ] Reports show the period, data freshness and record counts.
- [ ] Totals are checked against an independent count.
- [ ] Layout is stable; distribution lists are reviewed quarterly.
- [ ] AI summaries use only the report's own numbers and are labelled.

:::


::: {.warning}
::: {.box-title}
Warning: common mistakes
:::


- **Reports that run on stale data without saying so.**
- **Adding figures nobody uses.**
- **Trusting an AI summary over the table.**

:::

::: {.endmatter}
::: {.takeaway}
::: {.box-title}
Key takeaways
:::

- A report on stale data must say so.
- The table is the record.
- Keep the layout stable.
:::

::: {.assignment}
::: {.box-title}
Practical assignment
:::

Add freshness, record counts and a totals check to one scheduled report.
:::
:::
:::


# Chapter 17: Approvals and Human Steps

::: {.part-navy}
::: {.chapter-open}

::: {.chapter-tag}
PART IV · CHAPTER 17
:::

::: {.objectives}
::: {.box-title}
Learning objectives
:::

- Design an approval queue with context.
- Set time limits and escalation.
- Apply separation of duties for money.
:::

:::

Earlier chapters place approval points before customer messages, money actions and decisions about people. This chapter shows how to design those human steps so that they work in practice: a clear approval queue, enough context to decide quickly, time limits and escalation, a record of every decision, and separation of duties where money is involved.

## The approval queue

Approvals should arrive in one place the approver checks regularly, such as a sheet, a task list or the platform's own approval feature. Each item shows:

- what the automation proposes to do;
- the source data it used, side by side with the proposal;
- any validation warnings;
- the options: approve, reject with a reason, or edit and approve.

The approver should be able to decide most items in under a minute. If decisions regularly take longer, the queue is missing context or the task is not suited to automation.

## Time limits and escalation

Decide what happens if nobody acts. For each approval point, set a time limit and the action at the limit: remind the approver, pass the item to a deputy, or hold it and alert the owner. Never let an item proceed automatically because the time ran out, unless the design card says that is safe and the owner has approved that rule.

## Recording decisions

Log every decision with the item identifier, the approver, the decision, the time and any reason or edit. The record shows who approved what if a question arises later, and it is the data for improving the automation: if approvers keep making the same edit, the template or the rule should change.

*Hypothetical example.* In a month, an approver handled 120 drafted invoice reminders: 96 approved unchanged, 18 edited and approved, and 6 rejected. The edits were mostly the same correction to a payment-terms sentence, so the template was changed. The approve-unchanged rate was 96 ÷ 120 = 80 percent before the change; the owner will compare it the following month.

## Separation of duties for money

Where an automation prepares a payment, a refund or a change to bank details, the person who requests or prepares it should not be the only person who approves it. In a very small business this may mean the owner approves what an assistant prepares, or a second person reviews a sample afterwards. Changes to supplier bank details deserve particular care: confirm them through a known contact method, not the message that requested the change. Your accountant can advise on controls suited to your size.

## Avoiding approval fatigue

If every item needs approval, approvers start clicking without reading. Reduce the load by:

- approving only the items that need it (customer-facing, money, exceptions);
- moving low-risk, well-tested items to sample checks once their record supports it;
- grouping similar items so they can be checked together.

Write the rule for moving from full approval to sampling on the design card, with the evidence required (for example, no rejections in the last 200 items) and the owner's sign-off.

## Testing human steps

Add matrix cases for each approval outcome: approve, reject, edit and approve, and no action within the time limit. Check that a rejected item never proceeds and that the log records each decision.


::: {.example}
::: {.box-title}
Practical example (hypothetical)
:::


*A hypothetical property manager automated repair requests to contractors, with approval for any job over a set amount. Approvals were sent to the manager's personal email and were often missed during holidays, so jobs stalled. The approval queue was moved to a shared task list with a deputy, a two-day time limit and an alert to the owner, and stalled jobs became rare by the business's own log. The details are invented for illustration.*

:::


::: {.checklist}
::: {.box-title}
Implementation checklist
:::


- [ ] Approvals arrive in one queue with source data and warnings.
- [ ] Each approval point has a time limit and an escalation action.
- [ ] Every decision is logged with approver, time and reason.
- [ ] Money actions have separation of duties.
- [ ] The rule for moving to sampling is written and approved.

:::


::: {.warning}
::: {.box-title}
Warning: common mistakes
:::


- **Items that proceed automatically when time runs out.**
- **Approvals without the source data.**
- **Approving bank-detail changes on the strength of the requesting message.**

:::

::: {.endmatter}
::: {.takeaway}
::: {.box-title}
Key takeaways
:::

- Nothing proceeds because time ran out.
- Repeated edits mean the template should change.
- Move to sampling only on evidence.
:::

::: {.assignment}
::: {.box-title}
Practical assignment
:::

Map the approval points in one automation and add time limits, escalation and decision logging.
:::
:::
:::


# Chapter 18: Privacy and Data Protection in Automations

::: {.part-navy}
::: {.chapter-open}

::: {.chapter-tag}
PART IV · CHAPTER 18
:::

::: {.objectives}
::: {.box-title}
Learning objectives
:::

- Map where personal data goes.
- Minimise the data each step receives.
- Cover copies in retention and deletion.
:::

:::

Automations move data between systems, often including personal data about customers, staff and suppliers. Every new connection is a new place where data is copied, stored or processed, sometimes by a provider in another country. Data protection laws in many countries set duties for how personal data is collected, used, shared, kept and deleted. This chapter gives general practices that support those duties. It is not legal advice: the rules depend on your country, sector and customers, and you should confirm your obligations with a qualified adviser.

## Map where personal data goes

Extend the data map (Chapter 2) with three columns for each field: is it personal data, which systems receive it, and why. Then draw the flow for each automation from intake to storage, including AI steps, logs, notifications and backups. Many owners are surprised by how many places a single enquiry ends up.

## Collect and copy less

- Collect only the fields the purpose needs (Chapter 13).
- Pass only the fields each step needs; a notification needs a record identifier, not the full enquiry.
- Use identifiers in logs (Chapter 7).
- Do not send personal data to an AI step unless the task needs it and the provider's terms allow it; redact or replace names where the task does not.

## Check each provider

For each platform and app in the flow, record from its own current pages, with the date: where data is processed and stored, whether it acts as a processor on your behalf and offers terms for that, how it handles security, whether content sent to AI features is kept or used for training, and how you can delete data. If any answer is unclear, ask the provider in writing, and do not send personal data through that step until you are satisfied.

## Retention and deletion

Decide how long each kind of data is kept, with your adviser, and write it on the design card. Automations often leave copies behind: in run history, exception lists, notification emails and test sheets. Include these in your retention rule and in a deletion routine. When a person asks you to delete or correct their data, you need to find every copy; the data flow map makes that possible.

## Security basics

- Use minimum access for every connection (Chapter 8).
- Turn on two-step sign-in for every platform account.
- Limit who can see run histories that contain personal data.
- Remove access promptly when people leave.

## When something goes wrong

If personal data is sent to the wrong person or system, or an account is compromised, act quickly: stop the automation, record what happened and which data was involved, and take advice on whether you must tell the people affected or an authority. Some laws set short time limits for notification: in the UK, for example, a notifiable breach must be reported to the regulator within 72 hours of becoming aware of it (see References). Then fix the cause and add a matrix case so it cannot recur unnoticed.


::: {.example}
::: {.box-title}
Practical example (hypothetical)
:::


*A hypothetical dental clinic mapped the flow for its booking automation and found that full booking details, including the reason for the visit, were copied into notification emails to three staff members and kept in the platform's run history. The clinic changed notifications to show only a booking identifier and time, limited run-history access to the practice manager, and set a retention rule for the exception list after taking advice. The details are invented for illustration.*

:::


::: {.checklist}
::: {.box-title}
Implementation checklist
:::


- [ ] The data map marks personal data and every system that receives it.
- [ ] Each step receives only the fields it needs.
- [ ] Provider terms are recorded with dates; unclear answers are resolved before use.
- [ ] Retention covers run histories, exception lists and notifications.
- [ ] I know the steps to take if data goes to the wrong place.

:::


::: {.warning}
::: {.box-title}
Warning: common mistakes
:::


- **Full personal details in notifications and logs.**
- **Forgetting copies in run history and test sheets.**
- **Sending personal data to an AI step by default.**

:::

::: {.endmatter}
::: {.takeaway}
::: {.box-title}
Key takeaways
:::

- Logs and notifications need identifiers, not details.
- Check provider terms with dates.
- Take advice on legal duties.
:::

::: {.assignment}
::: {.box-title}
Practical assignment
:::

Add personal-data columns to one data map and draw the full data flow.
:::
:::
:::


# Chapter 19: Reliability: Duplicates, Retries and Reconciliation

::: {.part-navy}
::: {.chapter-open}

::: {.chapter-tag}
PART IV · CHAPTER 19
:::

::: {.objectives}
::: {.box-title}
Learning objectives
:::

- Prevent duplicates with identifiers.
- Write retry and partial-failure rules.
- Run a daily reconciliation.
:::

:::

Automations run in a world of dropped connections, slow services, double clicks and changing records. A reliable automation produces the right result once, even when its input arrives twice or a step fails halfway. This chapter explains the main reliability problems in plain terms and the no-code techniques that handle them: duplicate checks, careful retries, handling partial failures, and a daily reconciliation that compares what came in with what went out.

## Duplicates

The same event can reach an automation more than once: a person submits a form twice, a trigger fires again after a record is edited, or a retry repeats a step that had in fact succeeded. Protect against duplicates by:

- giving each incoming record a unique identifier and checking it against the destination before creating anything;
- choosing triggers carefully, for example new records only rather than new or updated (Chapter 4);
- logging duplicates rather than silently ignoring them, so that a rising count is visible.

An automation that can safely receive the same input twice and produce one result is much easier to retry and repair.

## Retries

A temporary failure, such as a service that is briefly unavailable, often succeeds if tried again. Retry rules should state the number of attempts, the wait between them (waiting longer each time is gentler on busy services), and what happens after the last attempt: the item goes to the exception list and the owner is alerted. Never retry a step that failed because of bad data; it will fail again. Check before retrying a step that may have partly succeeded, such as sending a message.

## Partial failures

When a flow has several steps, a failure in the middle can leave things half done: a row created but no notification sent, or a message sent but not logged. For each step on the design card, write what state the business is in if the flow stops right after it, and how to complete or undo the work. Where possible, order steps so that the most important record is created first and the log records each step as it completes.

## Limits and timeouts

Platforms and apps limit how many requests can be made in a period, and how long a step may run. Large batches can hit these limits and fail partway. Check the limits on each provider's own pages, record them on the design card, and process large jobs in smaller batches with a log line for each.

## Daily reconciliation

A reconciliation compares counts at each end. *Hypothetical example:* yesterday the form received 64 submissions. The run log shows 64 runs: 59 success, 4 exceptions and 1 duplicate. The enquiry sheet gained 59 rows. In = 64; accounted for = 59 + 4 + 1 = 64; rows added match successes. If the numbers do not balance, something was lost or duplicated, and the reconciliation shows where to look. A simple version can itself be automated as a scheduled report (Chapter 16), with an alert when the counts differ.

## Testing reliability

Add matrix cases for: the same record sent twice, a record edited after creation, a step forced to fail on the first attempt and succeed on the second, a step that fails on every attempt, and a batch larger than usual. Check the log and the reconciliation after each.


::: {.example}
::: {.box-title}
Practical example (hypothetical)
:::


*A hypothetical online craft shop found occasional double shipments. The order automation's trigger fired again when an order was edited to add a gift note. The shop changed the trigger to new orders only, added a check of the order identifier against the shipping sheet, and began a daily reconciliation of orders received against shipping rows. Double shipments stopped appearing in its records. The details are invented for illustration.*

:::


::: {.checklist}
::: {.box-title}
Implementation checklist
:::


- [ ] Every record has an identifier checked before creating anything.
- [ ] Retry rules state attempts, waits and the final route.
- [ ] Each step's partial-failure state and recovery are written.
- [ ] Provider limits are recorded; large jobs run in batches.
- [ ] A daily reconciliation balances inputs and outcomes.

:::


::: {.warning}
::: {.box-title}
Warning: common mistakes
:::


- **Retrying data errors.**
- **Triggers that fire on updates as well as new records.**
- **No count comparing what came in with what went out.**

:::

::: {.endmatter}
::: {.takeaway}
::: {.box-title}
Key takeaways
:::

- Never retry a data error.
- Every input must be accounted for.
- Batch large jobs.
:::

::: {.assignment}
::: {.box-title}
Practical assignment
:::

Add a duplicate check and a daily reconciliation to one automation.
:::
:::
:::


# Chapter 20: Documentation, Runbooks and Handover

::: {.part-navy}
::: {.chapter-open}

::: {.chapter-tag}
PART IV · CHAPTER 20
:::

::: {.objectives}
::: {.box-title}
Learning objectives
:::

- Keep one folder per automation.
- Write and test a runbook.
- Hand over with a checklist.
:::

:::

An automation that only one person understands is a risk to the business. If that person is ill, on holiday or leaves, a failure can go unnoticed or unfixed for days. Good documentation is short, kept in one place, and written for the person who has to act in a hurry. This chapter describes the automation folder, the runbook for each automation, the access list, and a handover checklist.

## One folder per automation

Keep, for each automation, one folder outside the platform (Chapter 11) holding:

- the design card (Chapter 3) and data map (Chapter 2);
- the current testing matrix and evidence (Chapter 6);
- the change log (Chapter 9);
- the runbook (below);
- the cost calculation (Chapter 8).

A portfolio register (Chapter 10) links to each folder.

## The runbook

A runbook tells someone what to do when something happens. Keep it to one or two pages:

| Situation | What to do |
|---|---|
| Pause the automation | Exact steps, and what happens to new inputs while it is paused |
| An alert arrives | Where to look in the log; the three most common causes and fixes |
| The exception list grows | How to work through it; when to pause |
| Restore the previous version | Steps, and the test to run after restoring (Chapter 9) |
| A connected account stops working | Who owns the account; how to reconnect with minimum access |
| A customer complains about a message or document | How to find what was sent from the log (Chapter 14) |

Write the runbook in plain steps and test it once: ask someone else to pause and restart the automation using only the runbook, and note where they hesitate.

## The access list

Record who can view, edit and approve each automation, which accounts each connection uses, and who owns those accounts. Review it at the quarterly review alongside credentials (Chapter 8). The access list is what makes it possible to remove a departing person's access completely.

## Handover

When ownership of an automation changes, use a checklist:

1. The new owner reads the design card, runbook and change log.
2. The old and new owners run the weekly check together.
3. The new owner pauses and restarts the automation using the runbook.
4. Connections made with the old owner's accounts are moved to a service account or the new owner's, with minimum access (Chapter 8).
5. Alerts and approval queues are redirected to the new owner.
6. The portfolio register and access list are updated.
7. The old owner's access is removed when the handover is complete.

## Keeping documents current

Documentation goes out of date quietly. Link updates to events that already happen: every change request updates the card and the runbook; every quarterly review checks the last-review dates; every incident adds its cause and fix to the runbook.


::: {.example}
::: {.box-title}
Practical example (hypothetical)
:::


*A hypothetical accountancy practice's office manager built six automations and then left. Two of them used connections made with her personal account, which stopped working when her account was closed, and nobody knew how to pause the invoice-filing automation that began failing. Afterwards, the practice created a folder and runbook for each automation, moved every connection to a service account, and added the handover checklist to its leaver process. The details are invented for illustration.*

:::


::: {.checklist}
::: {.box-title}
Implementation checklist
:::


- [ ] Each automation has a folder with card, map, matrix, change log, runbook and cost.
- [ ] The runbook was tested by someone other than its author.
- [ ] An access list records viewers, editors, approvers and connection accounts.
- [ ] Handover follows the checklist, including access removal.
- [ ] Documents are updated at every change, review and incident.

:::


::: {.warning}
::: {.box-title}
Warning: common mistakes
:::


- **Connections tied to one person's account.**
- **Runbooks nobody has tried.**
- **Documentation updated only when someone remembers.**

:::

::: {.endmatter}
::: {.takeaway}
::: {.box-title}
Key takeaways
:::

- Connections must not depend on one person.
- A runbook is tested by someone else.
- Update documents at every change.
:::

::: {.assignment}
::: {.box-title}
Practical assignment
:::

Write a runbook for one automation and ask someone else to pause and restore it using only the runbook.
:::
:::
:::


# Chapter 21: Measuring Value

::: {.part-navy}
::: {.chapter-open}

::: {.chapter-tag}
PART IV · CHAPTER 21
:::

::: {.objectives}
::: {.box-title}
Learning objectives
:::

- Measure time, errors, response time and cost before and after.
- Include checking time.
- Report mixed results honestly.
:::

:::

Automation is worth doing when it saves time, reduces errors or makes the business faster for customers, at a cost that is lower than those gains. The only way to know is to measure before and after. This chapter sets out a small set of measures, a worked comparison, and how to report results honestly, including when they are mixed.

## The measures

| Measure | How to record it | Before | After |
|---|---|---|---|
| Time spent | Minutes per occurrence × occurrences, from a short log | Manual handling | Exceptions, approvals and checks |
| Error rate | Errors found ÷ items handled | From a sample check | From the log and complaints |
| Response time | Time from input to output | From records or a sample | From the log |
| Running cost | Platform and app costs per month (Chapter 8) | Zero or existing tools | Current plan at current volume |

Measure the "before" figures for one or two weeks before go-live (Chapter 1). Measure the "after" figures for at least a month after the automation has settled, because the first weeks include extra checking.

## A worked comparison

*Hypothetical example.* For an invoice-reminder automation with an approval point:

| Measure | Before | After |
|---|---|---|
| Invoices needing reminders per month | 60 | 60 |
| Minutes per reminder | 6 (find invoice, write, send) | 1.5 (review and approve the draft) |
| Total minutes | 60 × 6 = 360 | 60 × 1.5 = 90, plus 30 for checks and exceptions = 120 |
| Reminders sent late (more than 3 days after due) | 18 of 60 | 2 of 60 |
| Running cost per month | 0 | Within the existing plan |

Time saved is 360 − 120 = 240 minutes, or 4 hours a month. Late reminders fell from 30 percent (18 ÷ 60) to about 3 percent (2 ÷ 60). Whether payments arrived sooner is a separate question, and needs its own measure from payment dates over several months; the reminder data does not show it.

## Reporting honestly

- State the period, the volume and how each figure was measured.
- Separate what the data shows from what you expect it to show.
- Include the time spent on checks and exceptions; leaving it out overstates the saving.
- Note other changes in the same period, such as a quiet season or a new staff member, that could explain part of the difference.

## When results are mixed

An automation may save time and raise errors, or cost more than it saves and still reduce late responses. Record the trade-off and decide at the portfolio review (Chapter 10) with the owner's priorities in view. Possible decisions include improving the automation, narrowing its scope to the cases it handles well, or retiring it.


::: {.example}
::: {.box-title}
Practical example (hypothetical)
:::


*A hypothetical recruitment agency measured its candidate-intake automation after two months. Handling time fell by about a third, but the error rate in candidate records rose, because the AI step mislabelled some job categories. Rather than reporting only the time saved, the owner recorded both results, added validation against the agency's category list, and measured again the following month. The details are invented for illustration.*

:::


::: {.checklist}
::: {.box-title}
Implementation checklist
:::


- [ ] Baseline figures were measured before go-live.
- [ ] After figures cover at least a month after settling.
- [ ] Checking and exception time is included.
- [ ] Reports separate what the data shows from expectations.
- [ ] Mixed results are recorded and decided at the review.

:::


::: {.warning}
::: {.box-title}
Warning: common mistakes
:::


- **Claiming savings without a baseline.**
- **Leaving out checking time.**
- **Assuming one improvement causes another without measuring it.**

:::

::: {.endmatter}
::: {.takeaway}
::: {.box-title}
Key takeaways
:::

- No baseline, no claim.
- Separate what the data shows from expectations.
- Decide trade-offs at the review.
:::

::: {.assignment}
::: {.box-title}
Practical assignment
:::

Measure the baseline for your next automation for one week before building it.
:::
:::
:::


# Chapter 22: Working with a Freelancer or Developer

::: {.part-navy}
::: {.chapter-open}

::: {.chapter-tag}
PART IV · CHAPTER 22
:::

::: {.objectives}
::: {.box-title}
Learning objectives
:::

- Brief outside help with the design card.
- Accept work only on the matrix.
- Keep ownership and access with the business.
:::

:::

As the portfolio grows, you may hire a freelancer to build no-code automations, or hand a complex one to a developer. Outside help can save time and add skill, but only if the work is specified clearly, tested against your own standard, and handed back in a form you can run without them. The method in this book provides most of what you need: the design card is the brief, the matrix is the acceptance test, and the folder and runbook are the handover.

## Write the brief from the design card

Give the freelancer the design card, the data map, sample test data (synthetic or redacted, never live customer data), the matrix you will use to accept the work, and your rules on credentials, logs and approvals. State what is not included. Ask for questions in writing before work begins, and update the card with the answers.

## Agree how acceptance works

Agree in advance that the work is accepted when every case in the matrix passes on your test data, with evidence, in your own account. Add cases for anything specific to the request. If you pay in stages, link each payment to a milestone you can check, such as the first matrix pass. Take advice on contract terms where the work is significant.

## Keep ownership and access with the business

- The automations should be built in the business's own platform account, not the freelancer's.
- Give the freelancer their own user access at the lowest level needed, never your password (Chapter 8).
- Connections should use the business's accounts or service accounts.
- Remove the freelancer's access when the work is accepted, or set an end date.

## What to receive at handover

1. The updated design card and data map.
2. The completed matrix with evidence.
3. A runbook covering the situations in Chapter 20.
4. A list of every connection, its account and its permissions.
5. A note of any limits, costs or provider settings they relied on, with the pages and dates.

Before final acceptance, pause and restore the automation yourself using the runbook.

## Reviewing the work

You do not need to be a builder to review the work. Check that each step on the card exists in the flow, that the log records every run, that exception and alert routes work in the forced-failure case, and that no credentials appear in any step's text. An AI tool can help compare the card with a written description of the flow, using the prompt in Chapter 4.

## When to bring in a developer

Consider a developer when an automation needs complex logic that the no-code builder handles poorly, very high volumes, detailed security controls, or connections the platform does not offer. Give the developer the same folder. The matrix and the log standard still apply, whatever technology they use.


::: {.example}
::: {.box-title}
Practical example (hypothetical)
:::


*A hypothetical events company hired a freelancer to build a supplier-booking automation. The brief was the design card and a twelve-case matrix. At the first review, two cases failed: a duplicate booking and a missing alert on forced failure. The freelancer fixed both, the full matrix passed with evidence in the company's own account, and the company removed the freelancer's access after paying the final milestone. The details are invented for illustration.*

:::


::: {.checklist}
::: {.box-title}
Implementation checklist
:::


- [ ] The brief includes the card, map, synthetic test data and acceptance matrix.
- [ ] Acceptance means every case passes, with evidence, in my account.
- [ ] The work is built in the business's account with personal, minimal access.
- [ ] Handover includes card, matrix, runbook, connection list and notes.
- [ ] The freelancer's access is removed at the end.

:::


::: {.warning}
::: {.box-title}
Warning: common mistakes
:::


- **Automations built in the freelancer's own account.**
- **Accepting work on a demonstration instead of the matrix.**
- **No runbook at handover.**

:::

## Closing note

No-code automation is a set of ordinary business disciplines applied to workflows: clear purpose, clean data, tests, controls, costs and review. The tools will change. The method in this book is designed to outlast any single product.

::: {.endmatter}
::: {.takeaway}
::: {.box-title}
Key takeaways
:::

- Build in the business's own account.
- Handover includes a runbook.
- Remove access at the end.
:::

::: {.assignment}
::: {.box-title}
Practical assignment
:::

Prepare a brief and acceptance matrix for one automation you might hand to a freelancer.
:::
:::
:::


::: {.chapter-open}
# Appendix: Visual Guides

Original diagrams for this edition. They show process logic only and contain no data.

![Anatomy of an automation](/home/user/Investing/digital-product-factory/ebooks/EB009/v2/diagrams/eb009-automation-anatomy.svg)
:::

![The standard test cases](/home/user/Investing/digital-product-factory/ebooks/EB009/v2/diagrams/eb009-test-matrix.svg)

![Change control](/home/user/Investing/digital-product-factory/ebooks/EB009/v2/diagrams/eb009-change-control.svg)


# Appendix A: Practical Tutorial

**Tool:** Excel or Google Sheets, with the cost and test log workbook supplied with this book (EB009_cost_and_test_log.xlsx). The expected-versus-actual test matrix is a text template in this tutorial, not a live automation.

**Functions used:** division, IF, MAX, MIN, SUM, COUNT, COUNTIF, OR and INT. All eight named functions appear on Google's Sheets function list and on Microsoft's list of Excel functions (see References).

**1. Business objective.** Check run-log arithmetic and cost estimates, and record each automation test as expected result, actual result and evidence before go-live.

**2. Required tools.** The tool above, and the cost and test log workbook supplied with this book (sheets Running cost and Test and run log summary).

**3. Synthetic input preparation.** Synthetic running cost: runs per day B2 = 20; days per month B3 = 22; billable steps per run B4 = 4; included units B6 = 2000; plan price B8 = 20; overage rate B9 = 0.01. Example values only, not prices. Synthetic log: Enquiry intake 180 runs, 166 success, 9 exception, 3 retried, 2 failed; Availability confirmation 120 runs, 101 success, 14 exception, 2 retried, 3 failed. Use synthetic values first. Do not enter real personal, client or confidential data until you have checked your tool's data settings.

**4. Step-by-step instructions.**

1. Running cost: B5 `=B2*B3*B4`; B7 `=MAX(0,B5-B6)`; B10 `=B7*B9`; B11 `=B8+B10`.
2. Log: G2 `=IF(B2=0,"",F2/B2)` (failure rate); H2 `=IF(B2=0,"",D2/B2)` (exception rate); same for row 3.
3. Row check: column I `=IF(COUNT(B2:F2)<5,"INCOMPLETE",IF(OR(MIN(B2:F2)<0,B2<>INT(B2),C2<>INT(C2),D2<>INT(D2),E2<>INT(E2),F2<>INT(F2)),"INVALID",IF(SUM(C2:F2)=B2,"YES","NO")))` (same for row 3). Enter every count, including genuine zeros: a blank cell gives INCOMPLETE, never YES. Aggregate check H4: `=IF(COUNTIF(I2:I3,"YES")=2,"YES","NO")`. The aggregate alone can hide offsetting errors across rows; the row check cannot.
4. Test matrix (copy into a new sheet): columns Case, Input, Expected, Actual, PASS/FAIL, Evidence. Write Expected before running the case. Mark PASS only if the whole expected result matches.
5. After any change, re-run every case in the matrix, not only the changed one (regression).

**5. Copy-ready prompt.** Not applicable. This tutorial uses no AI step.

**6. Expected output.** B5 = 1,760; B7 = 0; B11 = 20 (example values). Enquiry intake failure rate = 1.11%; availability exception rate = 11.67%; H4 = YES. (Expected values are calculated by hand or independently; they are not measured output.)

**7. Actual tested output.** The workbook was recalculated in LibreOffice Calc when this edition was prepared. Normal case: B5, B11, G2, H3 and H4 match (pass). 120 runs per day: B7 = 8,560, B10 = 85.60, B11 = 105.60 (pass). Zero runs for Enquiry intake: G2 blank and H4 = NO, which correctly flags that the outcomes no longer add up to the runs (pass). A row left blank showed INCOMPLETE and H4 = NO; a row with every count entered as zero showed YES; two rows with errors that cancel out in the totals each showed NO, and H4 = NO (pass). The automation test matrix in step 4 was not run, because it is a template for your own automation; no live automation was built for this book.

**8. Common errors and edge cases.** A test marked PASS without its evidence (a screenshot, a log line, or a row export) is not a test record. Testing only the case that was changed misses breaks elsewhere: always re-run the full matrix. The plan price and overage rate are example values and must be replaced from the vendor's page with its date.

**9. Business implementation guidance.** Keep the matrix with the design card. Attach evidence for each FAIL and re-run it after the fix. Record the date and the tester.

**10. Limitations.** No live automation was tested. The formulas were recalculated in LibreOffice only; they were not run in Excel or Google Sheets, so check the results against step 6 the first time you open the workbook in your own tool. Platform billing rules and prices are not stated in this book; the cost sheet holds example values only.


# Appendix B: Case Studies (Hypothetical)

All case studies are hypothetical. Names, businesses and figures are invented to illustrate the method and do not describe real results. Each case shows the starting problem, the steps taken with the chapters they draw on, the figures in the case's own records, the result, the risks and limitations, and how a person checked the work.

## B1. A clinic builds an enquiry intake

**Original problem and existing process.** A hypothetical dental clinic's receptionist copied web enquiries into a sheet by hand, about 70 a week at 3 minutes each: 210 minutes a week.

**What it did.** The clinic wrote a data map and design card (Chapters 2–3), made the phone and reason fields required on the form (Chapter 13), and built the intake on test copies (Chapter 4). Notifications showed only an enquiry identifier, not the reason for the visit (Chapter 18).

**Test record.** The first matrix run passed 7 of 8 cases; the duplicate case failed when a patient submitted twice. After a check on the submission identifier, the full matrix was re-run and all 8 passed (Chapter 6).

**Result (hypothetical, in the case's own record).** In the first live month, one run failed when the sheet connection dropped; it was retried and alerted as designed. Weekly handling fell to exceptions and checks.

**Risks and limitations.** The clinic handles health-related personal data, so it checked the platform's processing terms and took advice before go-live.

**Human verification.** The practice manager checked every row by hand on the first live day and the weekly log thereafter.

## B2. A shop changes an automation safely

**Original problem and existing process.** A hypothetical gift shop wanted to add a delivery-date field to its order confirmation messages.

**What it did.** The owner copied the live automation, made the change on the copy, and re-ran the full matrix rather than only the message case (Chapter 9). The duplicate case failed because the new field was not included in the duplicate check; this was fixed and all cases were re-run.

**Result.** The change went live as version 1.1 with the previous version kept. During the three-day watch period, no failures were logged.

**Risks and limitations.** A partial re-test would have missed the duplicate failure, which would have sent some customers two confirmations.

**Human verification.** The owner read every confirmation sent during the watch period.

## B3. A garage adds an AI labelling step

**Original problem and existing process.** A hypothetical car-repair garage's manager sorted service requests by hand into five types each morning.

**What it did.** The garage added an AI step that returned exactly one of five labels or OTHER, with validation against the list and a review queue for anything unclear (Chapter 5). It tested 30 requests, recorded expected and returned labels, then added two example descriptions to the prompt and tested 30 new requests.

**Figures (hypothetical).** First test: 26 of 30 correct (86.7%), 2 incorrect, 2 unclear. Second test: 28 of 30 correct (93.3%), 0 incorrect, 2 unclear routed to review.

**Result.** Labels were used only to sort the morning list; no message to customers depended on them.

**Risks and limitations.** Thirty items per test is a small sample; the garage set a rule to re-test after any change to the prompt or model.

**Human verification.** The manager reviewed every unclear item and a weekly sample of ten labelled items.

## B4. A florist fixes a silent report

**Original problem and existing process.** A hypothetical florist's daily orders report ran on time for a week while its source sheet had stopped updating after a column was renamed.

**What it did.** The report gained a "data last updated" line and a refusal to send if the source was more than a day old (Chapter 16). A daily reconciliation compared form submissions with rows added (Chapter 19), and column names were placed under change control (Chapter 12).

**Figures (hypothetical).** In the first reconciliation after the fix: 41 submissions in, 38 successes, 2 exceptions and 1 duplicate: 38 + 2 + 1 = 41, balanced.

**Result.** Two later source problems were caught on the day they occurred, by the florist's own record.

**Risks and limitations.** The reconciliation catches lost records, not wrong values; the weekly sample check still matters.

**Human verification.** The owner reads the reconciliation line each morning before the report.

## B5. A practice hands over its automations

**Original problem and existing process.** A hypothetical accountancy practice's office manager, who had built six automations, gave notice.

**What it did.** Before she left, the practice created a folder and runbook for each automation (Chapter 20), moved every connection from her personal account to a service account with minimum access (Chapter 8), and used the handover checklist. The new owner paused and restored each automation using only the runbook.

**Figures (hypothetical).** Six automations handed over; two runbooks were corrected after the new owner hesitated at the same step; all six restore tests passed.

**Result.** No automation stopped when the leaver's account was closed.

**Risks and limitations.** Runbooks go out of date; the practice now updates them at every change request.

**Human verification.** The practice partner signed off the access list after the leaver's access was removed.


# References

This guide names no platform and states no platform features, plans, limits or prices as facts: these change frequently, so check each vendor's current documentation and price page before any decision. Data-protection, security and sector rules apply to automations that handle personal or financial data; take advice from a qualified adviser. The few factual statements in this book about spreadsheet functions and data-protection rules were checked on 2 December 2026 against the pages below.

- Google Docs Editors Help, *Google Sheets function list*: https://support.google.com/docs/table/25273 (IF, MAX, MIN, SUM, COUNT, COUNTIF, OR and INT; Appendix A).
- Microsoft Support, *Excel functions (alphabetical)*: https://support.microsoft.com/en-us/office/excel-functions-alphabetical-b3944572-255d-4efb-bb96-c6d90033e188 (the same eight functions; Appendix A).
- European Commission, *Data protection explained*: https://commission.europa.eu/law/law-topic/data-protection/data-protection-explained_en (an example of a data-protection law that sets principles for collecting, using and keeping personal data, and rights including erasure; Chapter 18).
- UK Information Commissioner's Office, *Personal data breaches: a guide*: https://ico.org.uk/for-organisations/report-a-breach/personal-data-breach/personal-data-breaches-a-guide/ (an example of a short time limit: a notifiable breach must be reported without undue delay and not later than 72 hours after becoming aware of it; Chapter 18).

# Glossary

**AI step.** A point in an automation where a language model reads input and returns a bounded output.

**Change control.** The routine for making, testing, approving and logging changes to a live automation.

**Data map.** A table recording each field, its source, destination, format and conversion rule.

**Design card.** A one-page specification for an automation, updated after testing.

**Exception route.** The path for records that fail validation; they go to a person for correction.

**Test matrix.** A list of test cases with expected and actual results, recorded for each run.

**Trigger.** The event that starts an automation.
