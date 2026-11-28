# Chapter 10: AI Business Operations

Operations is the work that delivers the product or service: receiving stock, placing orders, scheduling jobs, tracking deliveries and keeping records accurate. AI helps most in operations where the steps are written down and the inputs are consistent. It helps least where the owner has never written the process and relies on one person's memory.

This chapter does three things. It shows how to turn a task into a written procedure that an AI tool can draft against. It gives a decision table for exceptions, so that the tool does not decide what matters. And it sets a weekly operations routine with time limits and a measure for each step.

## Step 1: Write the process by observing it

AI can draft a procedure, but it cannot discover how your work actually runs. Do this first:

1. Choose one recurring task (for example, receiving a delivery or sending a weekly supplier order).
2. Watch the person who does it, on three separate occasions, and write each action as it happens.
3. Note every point where the person checks something, asks someone, or changes course. Those are the decision points.
4. Compare your three notes. Where they disagree, the procedure has a gap; write down what the person actually does in each case.

Only then ask a tool to turn the notes into a one-page SOP. Its job is to format and to list gaps in a "To confirm" list. The person who does the task reviews the result line by line.

**Prompt (untested in this environment):**

```
Here are my notes from three observations of how we [task] (below). Turn them into a one-page SOP with these headings: Purpose, Owner, Steps (numbered, one action each), Checks (what must be true before the next step), Exceptions (what to do when something is wrong). Do not add a step that is not in my notes. Put any gap or contradiction between the notes under "To confirm". Notes: [paste]
```

The "To confirm" list is often the most useful part of the output. Each item there is a question for the person who does the work.

## Step 2: Decide which exceptions need a person

Most operational errors are small and recoverable. A few are costly or affect a customer. Use this table to decide who handles each exception, and write it into the SOP.

| Exception | Who decides | Time limit | Why |
|---|---|---|---|
| Quantity differs from the order by under 5% | Stock lead records and continues | Same shift | Low value, easy to correct at next order |
| Quantity differs by 5% or more, or any item is missing | Owner | Same working day | Affects a customer commitment |
| Price on the supplier invoice differs from the order | Owner | Before payment | Money leaves the business |
| Damaged goods on arrival | Stock lead photographs, owner decides on return or credit | Same day | Needs evidence and a supplier claim |
| A new supplier or a changed bank detail | Owner, with a call to a number already on file | Before any order | Common route for payment fraud |
| Any change to an order already sent | Owner | Immediately | The supplier has committed stock |

The thresholds (5% here) are examples. Set your own, write them down, and review them after a quarter. A threshold nobody uses is worse than none, so check that the people involved can apply it from the SOP alone.

## Step 3: Check a supplier order before sending it

An AI tool can draft an order email from a list. The check that follows is where errors are caught, so make it explicit:

1. Compare each line of the draft with the stock list you were given, quantity by quantity.
2. Check the unit price against the last confirmed price, and note its date.
3. Recalculate the order total yourself: quantity times unit price, summed over the lines.
4. Confirm the delivery date with the receiving person, not with the tool's assumption.
5. Send only when steps 1–4 are complete. Record who checked and when.

**Prompt (untested in this environment):**

```
Supplier: [name]. Our account reference: [number]. Order lines (use exactly these quantities and unit prices, with the price date): [list]. Requested delivery date: [date]. Write an order email under 100 words. Do not change any quantity or price. List each line with its line total and the order total, with the arithmetic shown, after the email. Mark any line missing a unit price as MISSING.
Use synthetic or redacted data only: remove names, contact details and account numbers first.
```

Verify the arithmetic in the output against your own calculation. A tool may state a total that does not match its own lines.

## Step 4: Run the weekly operations routine

Set a fixed routine rather than handling operations when they become urgent. A workable weekly pattern, for a business with one operations owner:

- **Monday, 30 minutes:** review open orders and deliveries due this week. Chase any supplier confirmation that is more than two working days late.
- **Wednesday, 30 minutes:** count the items that were flagged as low. Record any quantity that differs from the system, using the exception table in Step 2.
- **Friday, 45 minutes:** review exceptions opened this week, close the ones with a decision, and update the SOP for any step that caused confusion.

Keep the routine to the same times each week. If a routine task consistently overruns its time box, the procedure is too large; split it rather than extending the time.

**Prompt (untested in this environment):**

```
Stock sheet (CSV): [paste columns Item, Opening, In, Out, Closing]. Recalculate Closing = Opening + In − Out for each row. List every row where the recalculated value differs from the sheet's Closing, with both values. List any row with a blank value under MISSING. Do not estimate. Sheet: [paste]
```

## Step 5: Measure the operation

Choose three measures and define each one before you start:

| Measure | Definition | Source | Good direction |
|---|---|---|---|
| Orders corrected after sending | Orders with a correction within 7 days, divided by all orders sent in the period | Order log | Down |
| Exception resolution time | Median hours from opening an exception to a recorded decision | Exception log | Down |
| Routine time per week | Minutes actually spent on the three routine blocks | Timer, two weeks | Stable or down |

Record the baseline for two weeks before you change the process. Without it, any later improvement is a guess.

## Worked example (hypothetical)

*A hypothetical stationery distributor ("Paper Route", a fictional name) sent 40 supplier orders in a month. Six needed a correction within seven days, so its correction rate was 6 ÷ 40 = 15%. The owner introduced the order check in Step 3 and the exception table in Step 2. Over the next month the same measure was 3 ÷ 42, which is 7.1%. The example is illustrative: the sample is small, and the owner recorded it as a trend to watch, not as proof.*

## Decision framework: keep, change or stop an operations change

| Result after 4–6 weeks against the baseline | Decision |
|---|---|
| The measure improved and the routine stayed within its time boxes | Keep the change |
| The measure improved but a routine overran its time box | Change: split the task, keep the measure |
| The measure did not move | Change one step, then measure again |
| The measure worsened | Stop the change and return to the previous SOP |

## Checklist

- [ ] The procedure was written from three observations, not from memory.
- [ ] Every decision point has a named owner and a time limit.
- [ ] Each supplier order is checked line by line and its total recalculated.
- [ ] The weekly routine has fixed times, and an overrun is treated as a signal to change the process.
- [ ] Three measures have written definitions and a two-week baseline.

## Common mistakes

- **Writing the SOP from imagination.** The gaps show up at the first exception.
- **Letting a tool decide exception thresholds.** Thresholds are a business decision.
- **Trusting a stated total without recalculating it.**
- **Changing the process without a baseline**, so no one can tell whether it helped.
