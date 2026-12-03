# Chapter 12: Reporting and the Cash View

Reports turn bookkeeping into decisions. A profit figure tells you whether the business earns more than it spends in a period; a cash view tells you whether it can pay its bills next month. Small businesses often watch one and miss the other. This chapter sets out a short reporting pack and the cash view, with AI used to draft commentary on figures you have already checked.

## The reporting pack

Keep the pack to four pages:

1. **Profit and loss for the month and year to date**, compared with the same period last year or the budget.
2. **Cash movement:** cash in, cash out and closing cash by month.
3. **Receivables and payables:** totals and aging.
4. **Key notes:** the three items that changed most, with the reason, and any open queries.

Define each figure once and keep the definition in the pack. Changing a definition without a note breaks the comparison.

## The cash view

Cash is not profit. An invoice raised this month may be paid next month; a large purchase may be paid before any sale is recorded. A cash view shows what actually moved through the bank. Use it for planning payments and for the owner's personal decisions about drawings, with professional advice where needed.

The worksheet in this package (EB006_reconciliation_and_aging.xlsx) includes a monthly cash-movement table with formulas. Check the closing balance formula by hand for the first month.

## Commentary with AI

AI can help draft commentary from the figures. The commentary must quote the figures it uses, and it must not state causes that are not in the records.

**Prompt (untested in this environment):**

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Using only the figures below (for two months, with arithmetic already checked), write three sentences of commentary: the largest change in profit, the largest change in cash, and the receivable balance over 30 days. Do not state causes. Figures: [paste]
Mark any statement you cannot match to the input above as NOT IN INPUT.
Return the answer as short labelled sections, in plain text.
```

## Ratios worth tracking

A few measures, defined once and computed the same way every month, tell you more than a long list. The definitions below are common conventions, not rules; write the definition you use in the pack. The figures come from the fictional Meadowbrook Candles month in Chapter 11.

| Measure | Working | Result |
|---------------------------------------|---------------------------------|------------------------------:|
| Gross margin | 16,550 / 25,000 | 66.2% |
| Operating margin | 6,165 / 25,000 | 24.7% |
| Days sales outstanding | 13,900 / 21,400 x 30 | 19.5 days |
| Days payables outstanding | 4,800 / 7,800 x 30 | 18.5 days |
| Days of stock held | 8,350 / 8,450 x 30 | 29.6 days |

How to read each, using only what the arithmetic shows:

- **Gross margin** is the share of each unit of sales left after the direct cost of the goods: (25,000 - 8,450) / 25,000 = 66.2%. Compare it with the previous months in your own records; a fall points you to costs or prices, but it does not say which.
- **Operating margin** is profit after operating costs as a share of sales: 6,165 / 25,000 = 24.7%. In this example it includes every cost listed in the profit and loss.
- **Days sales outstanding** uses credit sales only (21,400), because shop sales do not create a receivable. 13,900 / 21,400 x 30 = 19.5 days.
- **Days payables outstanding** compares what you owe suppliers with what you bought on credit: 4,800 / 7,800 x 30 = 18.5 days.
- **Days of stock held**: 8,350 / 8,450 x 30 = 29.6 days.

### Margin and markup are different

People mix these up, and the confusion leads to underpricing. Margin is profit as a share of the *selling price*; markup is profit as a share of the *cost*. If an item costs 60 and sells for 100, the profit is 40. Margin is 40 / 100 = 40.0%. Markup is 40 / 60 = 66.7%. A 40% markup on a cost of 60 gives a price of 84 and a margin of 24 / 84 = 28.6%, not 40%. State which one your pricing and reports use.

### Burn and runway

For a business that spends more cash than it receives, two figures matter: the average monthly cash burn and the runway, which is how many months the cash will last at that rate. The calculation is simple, so the discipline lies in using actual cash movements rather than profit. A fictional example with three months of cash flows:

| Month | Cash in | Cash out | Net movement | Closing cash |
|--------------------------|-----------------------:|------------------------------:|-------------------------------------:|---------------------------------:|
| Month 1 | 9,000 | (14,200) | (5,200) | 18,800 |
| Month 2 | 9,500 | (14,600) | (5,100) | 13,700 |
| Month 3 | 8,800 | (14,100) | (5,300) | 8,400 |

Net cash movements are -5,200, -5,100 and -5,300, a total of -15,600; average burn is 15,600 / 3 = 5,200 a month. Closing cash is 8,400, so runway at that burn is 8,400 / 5,200 = 1.6 months. At the start, with 24,000, the same burn gave 24,000 / 5,200 = 4.6 months, which shows how quickly the figure falls. Runway is a projection from past movement: it does not account for payments you have promised but not made, for receipts you expect, or for any change in plan. Use it as an early warning, then build a forecast (Chapter 13).

## A four-page pack, page by page

| Page | Contents | Check before it goes out |
|---------------------------------------|----------------------------------------------------|----------------------------------------------------|
| 1. Profit and loss | Month and year to date, with comparison | Sales less costs equals profit; comparison uses the same definitions |
| 2. Cash | Opening, cash in, cash out, closing; bridge from profit | Closing cash equals the reconciled bank balance |
| 3. Receivables and payables | Totals and aging for each | Buckets add to the ledger balances |
| 4. Notes | Three biggest changes; open queries; decisions | Each note quotes its figures |

## Commentary that stays inside the data

A good note states what changed, by how much, and what the records show, and stops there. Using the walkthrough figures:

- **Acceptable:** "Profit was 6,165, 24.7% of sales. Cash rose by 735. Receivables rose by 7,700 to 13,900, of which 2,300 is more than 30 days overdue."
- **Not acceptable without evidence:** "Customers are paying slower because of the season." The records show the balance; they do not show the reason. Ask the customers or state "reason not yet known".

## Reporting traps

| Trap | Why it misleads | Remedy |
|------------------------------------------------|--------------------------------------------------|----------------------------------------------|
| Comparing a month with a quarter | Different lengths | Compare like with like |
| Changing a definition | Breaks the comparison | Note the change; restate the earlier figure |
| Reporting before reconciliation | The figures may move | Report from the closed month only |
| One large item hides a trend | A single invoice distorts the month | Show the item separately |
| Percentages without amounts | A 19% rise in a small cost is not important | Show both |

## The questions a report should answer

- Did the business make a profit this month, and is it larger or smaller than last year?
- Did cash go up or down, and by how much?
- How much is owed to us, and how old is it?
- How much do we owe, and when is it due?
- What must the owner decide before next month?

## Hypothetical example

*A hypothetical bakery ("Morning Crust", a fictional name) had a profit in three consecutive months but ran short of cash twice. Its cash view showed that large supplier payments fell due before a major customer paid. The owner moved one supplier to fortnightly payment terms agreed in writing, and added the cash view to the monthly pack.*

## Checklist

- [ ] The reporting pack has four pages with defined figures.
- [ ] Profit and cash are both reported each month.
- [ ] Commentary quotes its figures and does not state causes.
- [ ] Figures in the pack come from the reconciled close.

## Common mistakes

- **Reporting profit alone.**
- **Commentary that explains causes the records do not show.**
- **Changing definitions silently.**
