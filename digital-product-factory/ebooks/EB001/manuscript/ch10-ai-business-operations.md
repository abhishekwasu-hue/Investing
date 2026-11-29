# Chapter 10: AI Business Operations

Operations is everything that makes the product or service happen: ordering stock, scheduling jobs, tracking deliveries, managing suppliers and keeping records. AI helps most when the process is written down and the data is consistent. This chapter shows how to use AI for stock notes, supplier messages, standard operating procedures (SOPs) and exception reports.

## Start with a written process

AI can draft a procedure, but it cannot discover how your business really works. Watch one person do the task, write each step, and note the exceptions. Then turn that into an SOP with four parts: purpose, steps, owner, and what to do when something goes wrong.

## Prompt: Draft an SOP from your notes

**Prompt (untested in this environment):**

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Here are my rough notes on how we [describe task]: [paste notes].
Turn them into a one-page SOP with these headings: Purpose, Owner, Steps (numbered), Checks (what must be true before the next step), Exceptions (what to do when something is wrong).
Do not add steps that are not in my notes. Put any missing information in a list called "To confirm".
```

Review the result with the person who does the task. The "To confirm" list is often the most useful part.

## Prompt: Supplier order email

**Prompt (untested in this environment):**

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Supplier: [name]. Our account number: [number].
Order items (use exactly these quantities): [list].
Requested delivery date: [date]. Delivery address: [address].
Write a short order email under 100 words. Do not change quantities or prices. Ask the supplier to confirm receipt and any shortfall by [time].
```

**Check:** compare quantities in the email with your order list before sending.

## Prompt: Exception report from a stock sheet

**Prompt (untested in this environment):**

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Stock sheet (CSV): [paste columns: Item, Opening, In, Out, Closing].
Recalculate Closing = Opening + In − Out for each row. Report rows where the recalculated value differs from the sheet's Closing value.
Report items where Closing is below the reorder level: [paste reorder levels].
Do not estimate missing values; list them as "MISSING".
```

Recalculation matters because spreadsheets often contain manual errors. Check the report against the sheet yourself for the first few weeks.

## Build a weekly operations checklist

- [ ] Stock count reconciled to the sheet
- [ ] Open orders reviewed; late ones chased
- [ ] Supplier confirmations received
- [ ] Exceptions reviewed by the owner
- [ ] SOP changes logged with a date

## Measuring operations

Track: time per routine task before and after the change, number of order errors per month, number of stock discrepancies, and days from order to delivery. These numbers are your evidence; the AI tool's own estimate of improvement is not evidence.

## Hypothetical example

*A hypothetical florist drafted five SOPs with an AI tool from her notes. Staff found the "To confirm" list had nine items, including a missing cut-off time for same-day orders. After she supplied the answer and checked the SOP with each staff member, the number of same-day order errors in the following month fell from four to one in a hypothetical log. The numbers are illustrative, not a recorded result.*

## Checklist

- [ ] Every routine task has a written SOP with an owner.
- [ ] Stock and order calculations are checked by a person.
- [ ] Exceptions have a named person and a response time.
- [ ] SOP changes are dated.

## Common mistakes

- **Writing SOPs from imagination** instead of observation.
- **Letting AI change quantities or prices** in supplier messages.
- **Keeping SOPs in one person's head or chat history**, where they cannot be found when that person is away.
