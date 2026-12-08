# Chapter 21: Four Worked Designs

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

**Prompt (untested in this environment):**

```
Input safety: use synthetic or redacted text only. Do not paste names, contact details, account numbers or passwords.
Below is my design card. Compare it with these fields: purpose, trigger, steps with conditions, AI step, approval, errors and retries, switch-off, expected runs and limits, test cases. For each field return one of PRESENT, VAGUE or MISSING and quote the words you used to decide. Do not rewrite the card or add steps. Card: [paste]
```

## Hypothetical example

*A hypothetical wedding-photographer's assistant ("Candid Line", a fictional name) drafted Design 2 for her own invoices and found that her "days overdue" column was typed by hand and sometimes blank. Under the rule that no draft is made from incomplete data, the first run produced nine exceptions and no drafts. She replaced the typed column with one computed from the due date, and the second run produced 31 drafts.*

## Checklist

- [ ] Each card names its trigger, steps with conditions, approval, errors, switch-off and expected runs.
- [ ] Units a month are computed for the whole portfolio, not one automation.
- [ ] The highest-volume automation is the first to have its cost checked.
- [ ] AI steps are limited to one bounded task with a fixed output.
- [ ] No design claims a tested result unless a test record exists.

## Common mistakes

- **Describing the tool's screens instead of the design.**
- **Adding an AI step where a fixed template does the job.**
- **Forgetting that a reminder draft still needs a check against payment status.**
