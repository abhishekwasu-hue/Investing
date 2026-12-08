# Chapter 14: Quotes, Pricing and Margin Hygiene

A quote is a promise in writing. Chapter 4 gave the six-part proposal structure and said that the approver signs off price and terms. This chapter covers the part that causes the most avoidable damage in small businesses: the arithmetic and the checks around a quote. It shows a complete quote, how rounding works, what a discount really costs, and how to keep a quote safe when AI helps with the wording.

All figures are fictional, and the tax rate is invented for the arithmetic. Use your own rates and rules, and ask your adviser which apply to you.

## Anatomy of a safe quote

Every quote should show, in this order: what is included, what is excluded, the price basis, the total, how much is due when, how long the quote is valid, and what happens if the scope changes. Ten checks before it is sent:

| Check | What to look for |
|---|---|
| Customer details | Name, address and contact details match the record |
| Scope | Every item in the discovery notes is in or explicitly out |
| Quantities | Each quantity matches the scope list |
| Unit prices | Each price comes from the current price list, with its version |
| Arithmetic | Totals are produced by the spreadsheet or quoting tool, not typed or written by AI |
| Discount | Within the seller's limit, or approved, with the reason written |
| Tax | Applied by your rules, and shown separately where you must |
| Validity | A date, not "30 days", with the calendar date written |
| Payment terms | Deposit, balance and due dates stated |
| Exclusions and assumptions | Written, for example "site access is provided on the agreed day" |

## A worked quote

Kestrel Signs, a fictional shop, quotes for a shopfront. Prices are in an unnamed currency.

| Line | Qty | Unit price | Amount |
|---------------------------------------------------|-------:|-------------:|---------------:|
| Shopfront fascia sign, printed and framed | 1 | 640.00 | 640.00 |
| Window lettering, per window | 2 | 185.50 | 371.00 |
| Pavement A-frame sign | 3 | 74.90 | 224.70 |
| Installation labour (4 hours at 55.00) |  |  | 220.00 |
| **Subtotal** |  |  | **1,455.70** |
| Discount 5% (within seller's limit) |  |  | (72.79) |
| Delivery |  |  | 25.00 |
| **Net total** |  |  | **1,407.91** |
| Tax at an invented 12% |  |  | 168.95 |
| **Total payable** |  |  | **1,576.86** |

How each number is built:

- Goods are 1 × 640.00 + 2 × 185.50 + 3 × 74.90 = 1,235.70. Adding labour of 4 × 55.00 = 220.00 gives the subtotal 1,455.70.
- The discount is 5% of the subtotal. Exactly, that is 72.785, which rounds half up to 72.79. Rounding rules differ between businesses and tools; write down yours and apply it every time.
- The net total is the subtotal less the discount, plus delivery: 1,407.91.
- Tax at the invented 12% is the net total times 0.12 = 168.9492, shown as 168.95. The total payable is 1,576.86.

A 30% deposit is 473.06 and the balance is 1,103.80. The two add up to the total exactly because the balance is calculated as total minus deposit, not as a separate percentage that could round differently.

**Check:** whenever a quote is split into parts, calculate one part and subtract it from the total, so the parts always add up.

## Rounding differences are normal and must be handled

If tax is calculated on each line and then added, the answer can differ from tax calculated once on the total. Three lines of 10.45 total 31.35. Tax at the invented 12% on each line is 1.254, which rounds to 1.25, so three lines give 3.75. On the total of 31.35, tax is 3.762, which rounds to 3.76. The difference is one unit of the smallest coin. Decide which method your rules and tools use, use it consistently, and do not hand-edit totals to make them match.

## What a discount really costs

A discount comes straight out of margin, and margin is small compared with price. Using the fictional costs for this job:

| Measure | Without discount | With the 5% discount |
|---|---|---|
| Price before tax (including delivery) | 1,480.70 | 1,407.91 |
| Cost (goods 780.00, labour at 30.00 an hour for 4 hours, delivery 25.00) | 925.00 | 925.00 |
| Margin (price minus cost) | 555.70 | 482.91 |
| Margin as a share of price | 37.5% | 34.3% |

The 5% discount reduced the price by 72.79 but it reduced the margin by the same amount, which is 13.1% of the margin. To earn the same margin money after giving the discount, the shop would need to do 15.1% more jobs like this one (555.70 divided by 482.91, less one). A small discount is a large share of the margin.

A margin of 37.5% is not the same as a markup. Markup is margin divided by cost: 555.70 on a cost of 925.00 is 60.1%. People use the two words interchangeably, and quotes go wrong when a 60% markup is entered where a 60% margin was meant. Write which one you mean.

## Discount authority

Write the limits down, set by the owner:

| Discount on the subtotal | Who may approve | Evidence in the record |
|--------------------------------|---------------------|-------------------------------------|
| Up to 5% | Seller | Reason written on the quote |
| Over 5% and up to 10% | Approver | Reason, and the margin shown |
| Over 10%, or any change to terms | Owner | Written note of why |

The limits are examples. The point is that a seller never has to guess, and the record shows who decided.

## Win rates, with caution

Counting won quotes by size band is useful. A fictional shop's year to date:

| Quote value band | Quotes sent | Won | Win rate |
|-----------------------------------|--------------------:|-------------:|--------------------:|
| Under 500 | 12 | 8 | 66.7% |
| 500 to 2,000 | 15 | 6 | 40.0% |
| Over 2,000 | 8 | 2 | 25.0% |
| **All quotes** | 35 | 16 | 45.7% |

The overall win rate is 45.7%. Treat bands with few quotes with care. In the over-2,000 band, two wins out of eight is 25.0%, and a single further win would make it 37.5%, a change of 12.5 percentage points from one quote. Look at the counts, not only the percentages, and do not change prices on the strength of eight quotes.

## Using AI around quotes

AI should not do the arithmetic and should not choose prices. It can help with the wording of the scope and with a read-through that finds missing items. Keep the numbers in a spreadsheet or quoting tool, and paste only the scope text.

**Prompt (untested in this environment):**

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Compare the quote text with the scope list. List (1) scope items missing from the quote, (2) quote items not in the scope list, and (3) any sentence that promises a date, outcome or guarantee. Quote each item. Do not calculate or change any price. Scope list: [paste]. Quote text: [paste]
Mark any statement you cannot match to the input above as NOT IN INPUT.
Return the answer as three bullet lists.
```

A person then checks the total against the spreadsheet and checks every date against the record.

## When a quote needs to change

After sending, do not edit the quote. Issue a revised quote with a new number or version and the date, and mark the old one as superseded in the record. The customer should never hold two live quotes with different totals.

## Hypothetical example

*A fictional printer found that three quotes in a month had a wrong total because an assistant had typed the arithmetic by hand. The owner moved the totals to a spreadsheet with locked formulas and added the ten-point check above. In the next month's log, no quote needed a corrected total. The example is hypothetical.*

## Checklist

- [ ] Totals come from a spreadsheet or quoting tool.
- [ ] The rounding method is written down and applied consistently.
- [ ] Discount limits are written and the approver is named.
- [ ] Quotes have a calendar validity date and a version.

## Common mistakes

- **Discounting without looking at the margin.**
- **Confusing markup and margin.**
- **Editing a sent quote.**
