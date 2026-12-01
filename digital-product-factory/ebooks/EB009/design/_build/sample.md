# About this book

This guide shows a non-programmer how to design, build, test and maintain business automations that use no-code workflow tools and AI steps. It is platform-neutral: the method stays the same when any particular product changes its screens, plans or prices.

It assumes you can use a spreadsheet and a few business apps. It does not teach programming. It covers the data map, the trigger and action design, the AI step with its validation, the error and log design, the test matrix, the credentials rule, the running cost, and change control.

**How to use it.** Read Chapters 1–3 before building anything. Build your first automation using Chapter 4, test it with the matrix in Chapter 6, and then use Chapter 10 for the rollout.

# Copyright and disclaimer

Copyright © 2026. All rights reserved. No part of this publication may be reproduced for resale. Personal use of the templates in this book is permitted.

Hypothetical examples are labelled as such. Named companies in examples are not real businesses. Figures are quoted from cited sources with their stated limitations (see References).

Prompts in this book were drafted for this edition. Prompts are marked **untested** unless a test record is given in the QA report. Test each prompt on your own examples before relying on it.

General educational guidance. Platform features, plans and prices change; check each vendor's current documentation and price page on the day you decide. Data-protection, security and sector rules apply to any automation that handles personal or financial data; take professional advice where needed.

Trademarks belong to their owners. Mention of a tool does not imply endorsement.


# Chapter 1: What No-Code Automation Is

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

## Checklist

- [ ] Every automation is described as trigger, steps and output.
- [ ] I know which decisions stay with a person.
- [ ] The data source is reliable, or I know how it will be cleaned.
- [ ] I have time in my week to watch the log.

## Common mistakes

- **Starting with the tool rather than the process.**
- **Automating a process nobody understands.**
- **No owner for the log.**


# Chapter 2: The Data Map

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

**Prompt (untested in this environment):**

```
Here is a data map (table below) and ten sample source records. For each record, apply the conversion rule for every field and write the destination value. Mark any field that cannot be converted under the rules as "UNMAPPED" with the field name. Do not guess. Map: [paste] Records: [paste]
```

## Hypothetical example

*A hypothetical property-cleaning business ("Fresh Keys", a fictional name) built its map for a quote-request form. Applying the map by hand to ten records showed that the "postcode" field sometimes contained a city name. The map was updated so that the form asked for postcode in its own field, and the automation was not switched on until the sample passed.*

## Checklist

- [ ] Every field in the automation is in the data map.
- [ ] Every field has a format and a conversion rule.
- [ ] The map has been checked by hand on ten real records.
- [ ] Unmapped values are recorded, not guessed.

## Common mistakes

- **Assuming two fields with similar names hold the same data.**
- **Dates without a time zone decision.**
- **Free text sent directly to fields that need a fixed list.**


---

*This is a sample of AI Business Automation Without Coding. The full book contains all chapters, references and a glossary.*
