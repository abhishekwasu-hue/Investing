# Chapter 12: Mapping the Process Before You Build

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

**Prompt (untested in this environment):**

```
Input safety: use synthetic or redacted text only. Do not paste names, contact details or account numbers.
Below are my notes on one process. Turn them into a table with columns: number, who, action (one verb and one object), touch minutes, wait minutes before the step, and decision or copy marked yes or no. Use only what the notes say. Mark any missing time as MISSING and do not guess it. After the table, add the totals of touch minutes and wait minutes and show the arithmetic. Notes: [paste]
```

## Hypothetical example

*A hypothetical garden-centre office ("Green Row", a fictional name) mapped its special-order process and found a step nobody had listed: an assistant re-typed each order into a second sheet kept "for the van driver". The second sheet was the cause of two wrong-quantity deliveries in a quarter. The fix needed no tool: the driver's list became a filtered view of the first sheet, and the typing step disappeared before anything was automated.*

## Checklist

- [ ] The map follows a real recent case, not the written procedure.
- [ ] Every step has a who, one action, a touch time and a wait before it.
- [ ] Handoffs, decisions and copies are marked.
- [ ] Totals are added and the arithmetic is written down.
- [ ] The to-be map keeps human decisions and unchangeable waits as they were.

## Common mistakes

- **Mapping the procedure document instead of what happens.**
- **Counting only touch time and ignoring waits.**
- **Assuming the tool will react instantly without measuring it.**
