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

Chapter 16 supplies the arithmetic: margin and markup, tax-inclusive prices, markdown ladders and the extra volume a promotion needs.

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
