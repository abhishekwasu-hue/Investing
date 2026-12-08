# Chapter 18: Returns Analysis and Channel Buffers

Chapters 7 and 8 gave routines for channels and returns. This chapter adds the numbers. Returns data tells you which products and pages cause problems; grading turns a return from a loss into recovered value; and buffer arithmetic shows how many units to hold back from a channel that updates slowly. The figures are invented.

## Return rate and reasons

A return is a record, not just a refund. Log the reason from a fixed list at the time of the return. For a month with {{orders}} orders and {{n_ret}} returns:

{{T:ch18_reasons}}

The return rate is {{n_ret}} ÷ {{orders}} = {{ret_rate}}%. Wrong size and not as described together make {{prev_n}} of {{n_ret}} returns, or {{prev_pct}}%. These two reasons can sometimes be reduced by better size information and photos on the product page, which is a data problem, not a customer problem. Damaged on arrival points to packing or to the supplier's packaging, and "arrived too late" points to the delivery method. Do not compare your return rate with a figure from outside unless you know how that figure was counted (per order, per item or per value).

## Grading and recovered value

Chapter 8 introduced grading. Here the grades are given values. The selling price of each returned unit is 18.00 in this example. Items graded "resaleable with a mark" are sold at 70% of the price, and items graded for repair or disposal are not counted as stock and recover nothing in this example.

{{T:ch18_grade}}

Forty-five returned units at 18.00 would be 810.00 if all could be resold at full price. The units that can be sold recover {{g_rec}}, so {{g_loss}} of selling value is lost to marks, repairs and disposal. A shop can check which grade is the largest and whether the cause (packaging, handling, no inspection) can be changed. A repair is worth doing only if its cost, with time, is less than the value of the unit after repair. Work that out before you set a repair routine.

## What the law may say about returns

Statutory rights differ widely, so check them for your market. As examples only: the European Union's consumer information portal says that for most distance purchases a buyer can cancel within 14 days without giving a reason, counted from delivery for goods, with listed exceptions such as made-to-order or personalised goods and audio, video or software media once unsealed. The UK government's guidance for businesses selling online says that customers can cancel up to 14 days after delivery, and that if a seller does not tell the customer about this right, the customer may cancel within 12 months. Those pages were checked on 8 December 2026; rules change, and they apply to particular kinds of sale. This book is general guidance, prepared with AI assistance and not reviewed by a lawyer, so confirm what applies to your shop with the official source for your country or a professional adviser, and write the result into your return policy.

## Channel buffers by arithmetic

Chapter 7 defined a buffer. Here is a way to size it. A channel updates every so many days. During that gap, other channels can sell units that the slow channel still shows. A buffer of "peak daily sales through other channels times days between updates" holds back enough.

{{T:ch18_buffer}}

The cushion cover has 11 units in the single source. The shop and website sell at most 3 a day between them, and the marketplace updates once a day, so the buffer is 3 × 1 = 3 and the marketplace shows 8. The gift tags have a buffer of 8 × 2 = 16, because the marketplace updates every 2 days, and show 14 of 30. The wool rug has 1 unit and no buffer, so the marketplace shows 1; if the shop sells it first, an oversell follows. For a single-unit item the right rule may be to not list it on the slow channel. That is the owner's decision.

### How an oversell happens

{{T:ch18_oversell}}

The update at 09:00 shows 3 units. Two sell at the till and the marketplace is not told until its next update. Two more sell on the marketplace. The source stock is 3 − 2 − 2 = −1. One order cannot be filled. Chapter 7's rule applies: the order is held, not cancelled automatically, and the owner decides whether to find the unit, offer a substitute the customer accepts, or refund. The incident goes in the log with its cause, "update gap".

The buffer will not remove every oversell. It reduces them at the price of showing fewer units for sale. Review the buffers every month against the oversell log, and relax a buffer only when the log shows no incidents for that item.

## Using AI here

**Prompt (untested in this environment):**

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
From this return log (date, SKU, reason from the fixed list, grade), count the returns by reason and by grade, calculate each reason as a share of all returns and as returns per 100 orders (orders this month: [number]), and list the SKUs with more than [number] returns. Do not state causes or recommend changes. Log: [paste]
Return two tables (by reason, by grade) and a list of SKUs, with the arithmetic for the first reason.
Verify that the counts add up to the total number of rows; mark anything you cannot match as NOT IN INPUT.
```

## Hypothetical example

*A hypothetical shop ("Lantern Lane") logged return reasons for three months. Wrong size was the largest reason and was concentrated in two garments. The owner added a measurement chart to those two product pages and recorded the date. The next months' log was then compared with the earlier months, with the number of orders written alongside.*

## Checklist

- [ ] Each return has a reason from a fixed list and a grade.
- [ ] Return rate is stated per order and the base is written down.
- [ ] Statutory rights are checked for your market and written into the policy.
- [ ] Each channel has a buffer worked out from its update gap and the other channels' peak sales.
- [ ] Every oversell is logged with a cause and decided by the owner.

## Common mistakes

- **Reading a return rate without knowing the base.**
- **Restocking graded repair items into sellable stock.**
- **Assuming the same return rights apply everywhere.**
- **Setting buffers once and never reviewing them.**
