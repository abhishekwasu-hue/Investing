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

Copyright © 2026 Sharayu Gaigole. All rights reserved. No part of this publication may be reproduced for resale. Personal use of the templates in this book is permitted.

General educational guidance. Platform features, plans and prices change; check each vendor's current documentation and price page on the day you decide. Data-protection, security and sector rules apply to any automation that handles personal or financial data; take professional advice where needed.

*Author: Sharayu Gaigole.*


::: {.part-royal}
::: {.chapter-open}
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


::: {.part-royal}
::: {.chapter-open}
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


*This is a sample. The full edition contains all chapters, references and the glossary.*