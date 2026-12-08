# Chapter 16: Pricing Arithmetic and Markdown Plans

Chapter 6 sets out the guardrails around prices: what must not change without approval, how to check consistency and what a clearance plan must contain. This chapter supplies the arithmetic behind those guardrails. It does not recommend a pricing strategy or a price. It shows how to calculate margin, how to work back from a tax-inclusive shelf price, how to compare a markdown ladder with a single cut, and how many extra units a promotion has to sell to earn what the full price would have. All figures are invented.

## Margin and markup

Two words are often mixed up. **Markup** is the extra added to cost, as a share of cost. **Margin** is the difference between price and cost, as a share of price. For the same price they give different percentages.

{{T:ch16_markup}}

A markup of 50% gives a margin of 33.3%, and a markup of 100% gives a margin of 50.0%. If a supplier says "we work on 50%" and you hear 50% margin, the price will be wrong. State which one you mean every time.

To work from a target margin to a price, divide cost by (1 − margin):

{{T:ch16_margin}}

A 40% margin on a cost of 10.00 needs a price of 16.67 (10.00 ÷ 0.60), which is a markup of 66.7%. A 60% margin needs 25.00 (10.00 ÷ 0.40), a markup of 150.0%.

## Working back from a tax-inclusive price

Many shelf prices include a sales tax. Margin must be calculated on the price before tax, because the tax is not yours to keep. This example uses a tax rate of 10%, which is an invented number for the exercise and not a rate of any country. Check the rule for your own market with your accountant.

{{T:ch16_tax}}

The margin on the price before tax is {{mg_net}}%. Calculated on the tax-inclusive price, the same item appears to have a margin of {{mg_wrong}}%, which overstates what the shop earns. Make sure that every report states whether prices are with or without tax.

## Price points

A shelf price is often chosen from a short list of endings. The arithmetic of each ending is easy to check. With a cost of 6.10:

{{T:ch16_points}}

The difference between 11.99 and 12.99 is 1.00 per unit, and in this example it moves the margin from 49.1% to 53.0%. Whether customers respond to that difference is a question for your own sales records. This book does not claim that any price ending sells better.

## How many more units does a promotion need?

A price cut reduces the margin on every unit. To earn the same total margin, you must sell more units. The extra volume needed is the old margin divided by the new margin, minus 1. With a cost of 12.00 and a price of 29.00:

{{T:ch16_vol}}

At a 20% cut the new price is 23.20, and the margin falls from 17.00 to 11.20. The shop must sell {{need20}}% more units to earn the same margin money. At a 30% cut it must sell {{need30}}% more, which is more than double. Compare these numbers with your own record of what past promotions added. If a promotion has never lifted units by that much, it has lowered your margin. A promotion can still be right (to clear stock, to bring in customers), but that is a decision with a known cost.

## Markdown ladder or single cut

A shop has 60 units of an item with a cost of 12.00 and a price of 29.00. Plan 1 is a ladder: 20% off in week 1, 35% in week 2, 50% in week 3. Plan 2 is one cut of 40% for the same three weeks. The units sold below are invented. They are the owner's assumptions, because nothing in this book can predict sales.

{{T:ch16_ladder}}

{{T:ch16_compare}}

The ladder sold {{lad_rev}} of revenue and made a margin of {{lad_m}} on the 48 units sold, leaving {{left_lad}} units (cost {{lcost}}). The single cut sold 38 units for {{one_rev}} with a margin of {{one_m}}, leaving {{left_one}} units (cost {{ocost}}). With these assumptions, the ladder earns more and leaves less. With other assumptions it might not. Compare plans on the same measures, and use the plan's stop rule (Chapter 6) to end early if weekly sales are lower than the plan assumed.

Four checks before approving any markdown:

1. The lowest price is not below cost, unless the owner has decided so in writing.
2. The price is changed in every channel (shelf label, till, online, marketplace) on the same day.
3. The reason for the markdown is recorded: overstock, damage, end of season or other.
4. The date of review is set.

## Some markets regulate how you show discounts

Some markets have rules about how a shop may show a reduced price, such as what the earlier price may be, how long it must have been charged, or what a "was" price means. Rules differ by country and change. This book does not state any such rule. Before you show "was" and "now" prices, check the rules for your market with the official consumer-protection body or a professional adviser.

## Using AI here

**Prompt (untested in this environment):**

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
For SKU [code] with unit cost [amount] and original price [amount], and these planned markdown steps (price cut percentage, units expected to sell): [paste], calculate for each step the price, revenue, margin per unit, margin on units sold, then the total revenue, total margin, units left and the cost of the units left. Mark any step where the price is below cost. Do not recommend a plan and do not change any number.
Return a table with one row per step plus a totals row, then show the arithmetic for step 1.
Check that the units sold plus units left equal the starting units; mark anything missing as NOT IN INPUT.
```

## Hypothetical example

*A hypothetical shop ("Lantern Lane") planned a 30% discount on a slow ceramic range. The owner used the volume formula and saw that the shop would need to sell more than double the usual units to earn the same margin. She chose a smaller cut on two items, and a bundle for the rest, and recorded the decision and the stop rule.*

## Checklist

- [ ] Every report says whether prices include tax, and margin is calculated before tax.
- [ ] Margin and markup are labelled, and the right one is used for the price.
- [ ] Each promotion has its break-even volume calculated and compared with past results.
- [ ] A markdown plan shows price, units, revenue, margin and units left at each step.
- [ ] Rules about showing reduced prices are checked for your market before use.

## Common mistakes

- **Using markup and margin as if they were the same.**
- **Calculating margin on the tax-inclusive price.**
- **Assuming a promotion pays for itself.**
- **Comparing plans on different measures.**
