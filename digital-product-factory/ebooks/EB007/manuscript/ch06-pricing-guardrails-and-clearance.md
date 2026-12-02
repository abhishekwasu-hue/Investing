# Chapter 6: Pricing Guardrails and Clearance

Price is the most sensitive lever in a shop. A wrong price on a shelf label or online can lose money for days, create complaints, and in some markets breach pricing rules. This chapter does not recommend any pricing strategy. It sets out guardrails: what must never change without a person's decision, how to check price consistency, and how to plan clearance with explicit limits.

## What must never be automated

- Changing the selling price of any product without an approved change record.
- Changing a price shown in an advertisement or a marketplace listing without matching the shelf and till price.
- Offering a discount that is not in the approved promotion sheet.
- Setting a price below cost without a written decision by the owner.

## The price change record

Each change records: product SKU, old price, new price, effective date and time, the reason, the approver, and the channels to update (shelf label, till, online, marketplace). A change is not complete until every listed channel shows the new price, checked by a person.

## Consistency check

Compare the price list with the till export and the online listing each week. Differences are listed for review. The tool lists differences; the owner decides which price is correct, and the correction is recorded as a price change.

**Prompt (untested in this environment):**

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Compare these three price lists by SKU: price list (approved), till export, online listing. For each SKU where any two differ, list the three prices and the difference between the approved price and each other. Do not decide which price is correct. Lists: [paste]
Mark any statement you cannot match to the input above as NOT IN INPUT.
```

## Clearance with limits

Clearance plans need four limits, set in writing before the sale:

1. **Stock to clear:** SKUs and quantities.
2. **Minimum price:** the lowest price allowed, which must not be below cost unless the owner decides otherwise in writing.
3. **Dates:** start and end of the clearance.
4. **Stop rule:** the condition under which the clearance ends early (for example, sales below a set count in a week).

Calculate the margin at each proposed price from the cost on the record. Check the calculation by hand before approval.

**Prompt (untested in this environment):**

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
For SKU [code], unit cost [amount], proposed clearance prices [list]. For each price, calculate the gross margin per unit (price minus cost) and the margin percentage (margin divided by price), with arithmetic. Mark any price below cost. Do not recommend a price.
Mark any statement you cannot match to the input above as NOT IN INPUT.
```


## A margin floor, calculated

A pricing guardrail is easiest to apply as a minimum price per item. If the owner sets a minimum gross margin of 35% on an item that costs 12.50:

**Minimum price = cost ÷ (1 − minimum margin), rounded up to your next price step = 12.50 ÷ 0.65 = 19.2308, rounded up to 19.24.**

Round up, never to the nearest: 19.23 would give a margin of 34.997%, just below the 35% floor, while 19.24 gives 35.03%. The formula only works when the minimum margin is below 100% and the cost is above zero; a margin of 100% or more has no valid price.

Any proposed price below 19.24 breaks the guardrail and needs the owner's written approval with a reason. The margin floor is the owner's decision; 35% here is only an example.

## Clearance, worked

A clearance markdown should still be checked against cost. For the same item at a normal price of 30.00:

| Price point | Price | Margin on cost of 12.50 |
|---|---|---|
| Normal | 30.00 | 58.3% |
| 20% markdown | 24.00 | 47.9% |

*Hypothetical figures.* Margin = (price − cost) ÷ price. The 20% markdown still clears the 35% floor. Record every clearance price with its start and end date in the price change record, and check that the end date is applied on every channel listed in the record.


## A price change record, filled in

Each change is one record. Two hypothetical records, shown side by side:

| Field | Change 1 | Change 2 |
|---|---|---|
| Item | HM-101 | HM-205 |
| Old price | 29.00 | 9.00 |
| New price | 30.00 | 7.20 |
| Reason | Supplier cost increase | Clearance, 20% |
| Effective date | (date) | (date) |
| End date (if temporary) | — | (date) |
| Approved by | Owner | Owner |
| Channels updated | Shop, website, marketplace | Shop, website |

*Hypothetical rows.* Every change has a reason, an approver and the channels updated. Temporary prices carry an end date, and someone is named to restore the price on that date.

## Hypothetical example

*A hypothetical kitchen-goods shop ("Pan & Pantry", a fictional name) found that three online listings showed prices different from the shelf labels for two weeks. The price-consistency check caught them. The owner corrected the listings through the change record and added the consistency check to the weekly routine.*

## Checklist

- [ ] Price changes require an approved record.
- [ ] Weekly consistency check across the price list, till and online.
- [ ] Clearance plans have stock, minimum price, dates and a stop rule.
- [ ] Margins are calculated and checked by hand before approval.

## Common mistakes

- **Letting a tool push price updates to channels.**
- **Clearance without a minimum price.**
- **Changing one channel and not the others.**
