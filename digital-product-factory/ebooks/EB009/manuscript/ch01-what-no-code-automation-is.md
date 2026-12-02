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

## Checklist

- [ ] Every automation is described as trigger, steps and output.
- [ ] I know which decisions stay with a person.
- [ ] The data source is reliable, or I know how it will be cleaned.
- [ ] I have time in my week to watch the log.

## Common mistakes

- **Starting with the tool rather than the process.**
- **Automating a process nobody understands.**
- **No owner for the log.**
