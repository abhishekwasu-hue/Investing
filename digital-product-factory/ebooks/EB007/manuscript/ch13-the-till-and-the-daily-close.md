# Chapter 13: The Till and the Daily Close

Every automation in this book depends on accurate sales data. In a shop, that data starts at the till: each sale, refund, discount and void becomes a line in the sales record that feeds stock, replenishment and reporting. If the till data is wrong, the errors spread into every later step. This chapter sets out a daily close routine that checks the till and the sales data at the end of each trading day, so that problems are found within hours rather than weeks.

## What the daily close checks

| Check | What to compare | Why |
|---|---|---|
| Cash | Counted cash against the till's expected cash | Finds counting errors, missing cash or unrecorded refunds |
| Card and other payments | The till's card total against the payment provider's daily report | Finds failed or duplicated payments |
| Refunds and voids | Each refund and void against its reason and approval | Refunds are a common route for errors and misuse |
| Discounts | Discounts given against the approved discount rules | Prevents unapproved price changes at the till |
| Unusual sales | Items sold far above normal quantity, or at a price different from the price list | Finds keying errors before they distort stock |

Record the results of each check, signed by the person who closed the till.

## Cash differences

A small difference between counted and expected cash is common and usually innocent: wrong change given, a miscount. Set a threshold. Differences below it are recorded; differences above it are investigated the same day, while memories are fresh. A pattern of small differences on the same till or shift is investigated even if each one is below the threshold.

## Refunds, voids and approvals

Require a reason and an approval for every refund and every void above a set value, recorded at the till. Review the day's refunds at the close: each one should match a return record (Chapter 8) or a written approval. Refunds without a return record are the first thing to check if cash differences recur.

## Feeding clean data to stock and replenishment

The daily close is also the moment to catch errors that would affect stock: an item sold under the wrong code, a quantity keyed as 10 instead of 1, a sale recorded twice. Correct them in the sales record with a note, before the data reaches the stock source and the replenishment worksheet. An AI tool can list unusual lines for review (for example, quantities far above the item's normal sale); a person decides each correction.

**Prompt (untested in this environment):**

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
From today's sales lines below, list for human review: (1) any line whose quantity is more than three times the item's normal single-sale quantity, (2) any line whose price differs from the price list, (3) any identical lines within two minutes of each other. Do not correct anything. Sales lines: [paste] Price list: [paste] Normal quantities: [paste]
```


## A weekly till review

The daily close catches individual errors; a weekly review catches patterns. Once a week, look across the week's closes for: repeated cash differences on the same till or shift; refunds concentrated on one person or one time of day; discounts above the usual level; and items with repeated unusual-sales flags. A pattern is a reason for a conversation and a process check, not an accusation. Record what was found and what was changed.

## Hypothetical example

*A hypothetical bakery's replenishment worksheet kept suggesting huge orders of one type of bread roll. The daily close had only counted cash. When the owner added an unusual-sales check, it showed that staff had been keying "12" for a dozen rolls on an item set up as a single roll and also on the dozen-pack item, depending on the till. The item codes were tidied, the till buttons relabelled, and the sales history corrected with notes. The details are invented for illustration.*

## Checklist

- [ ] The daily close checks cash, card payments, refunds, voids, discounts and unusual sales.
- [ ] Cash differences above the threshold are investigated the same day.
- [ ] Every refund and void above a set value has a reason and an approval.
- [ ] Sales data errors are corrected with notes before they reach stock and replenishment.
- [ ] The close is signed by the person who did it.

## Common mistakes

- **Counting cash but not checking the sales data.**
- **Refunds with no return record or approval.**
- **Correcting stock instead of the sales error that caused it.**
