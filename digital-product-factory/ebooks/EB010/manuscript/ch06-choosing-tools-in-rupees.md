# Chapter 6: Choosing Tools in Rupees

Choosing an AI or business tool for an Indian MSME involves more than the headline price. You need to know the price in rupees, whether it includes tax, what it costs in use, where your data is stored, how support is provided, and whether the tool fits your language and records. This chapter gives a comparison method. It does not name tools or prices, because prices are changing and must be read on the vendor's page on the day you decide.

## The comparison sheet

For each candidate tool, record:

- **Price in rupees** from the vendor's page, with the date and the plan name.
- **Tax:** whether the displayed price includes tax, and what your invoice will show. If the vendor bills from outside India, your business may have to pay the GST itself even though the invoice shows no Indian tax. Confirm both with your accountant.
- **Usage charges:** any charge per message, per document, per user or per transaction.
- **Currency of billing:** whether you pay in rupees or in another currency, and any conversion charge on your card.
- **Data:** where data is stored, whether it is used for model training by default, and how to opt out, from the vendor's own terms.
- **Language:** the languages the tool supports for your work, tested on your own examples.
- **Support:** the support hours and languages, and how a problem is escalated.
- **Exit:** how you export your records if you stop using the tool.

## Cost in use

The monthly cost of a tool is the subscription plus all usage charges, plus the time spent checking its output. Calculate it with the rupee cost worksheet supplied with this book (Appendix A shows how it works), entering each figure from the vendor's page with the date.

**Prompt (untested in this environment):**

```
Here are the vendor's plan details I have read on [date]: plan price in rupees, tax shown (yes/no) and rate, included usage, charge per extra unit. My expected monthly usage: [number of units]. Calculate the monthly cost before and after tax, and the cost with extra units. Show arithmetic. Do not assume any figure I have not entered.
Return the answer as short labelled sections, in plain text.
```

## Trial

Test each shortlisted tool on five real tasks, in the language your team uses, and record the time and the number of corrections. The trial, not the brochure, decides.

## Cost in use, worked from the worksheet

The worksheet uses example values only, not any vendor's prices: plan price ₹1,000 before tax, a tax figure of 18 entered for the example (confirm the real treatment with your accountant), 500 included units, 650 expected units, and ₹1.50 per extra unit before tax.

| Line | Calculation | Result (₹) |
|---|---|---|
| Extra units | 650 − 500 | 150 units |
| Subscription with tax | 1,000 × 1.18 | 1,180.00 |
| Extra units with tax | 150 × 1.50 × 1.18 | 265.50 |
| **Monthly cost** | 1,180.00 + 265.50 | **1,445.50** |

## Comparing two plans at different volumes

*Hypothetical example.* Plan A is the worksheet plan above. Plan B costs ₹1,400 before tax and includes 1,000 units. With the same example tax figure:

| Expected units | Plan A (₹) | Plan B (₹) | Lower |
|---|---|---|---|
| 650 | (1,000 + 150 × 1.50) × 1.18 = 1,445.50 | 1,400 × 1.18 = 1,652.00 | A |
| 900 | (1,000 + 400 × 1.50) × 1.18 = 1,888.00 | 1,652.00 | B |

The plans cost the same before tax when 1,000 + 1.50 × (units − 500) = 1,400, that is, at about 767 units. Below that, Plan A is cheaper; above it, up to Plan B's 1,000 included units, Plan B is cheaper. Estimate your volume honestly, including growth, and recalculate when the vendor changes its prices. If your business can claim the tax as input tax credit, your accountant may tell you to compare and budget on the price before tax.

## The trial record

| Task | Minutes without the tool | Minutes with the tool, including checking | Corrections needed |
|---|---|---|---|
| Reply to a price enquiry in Hindi | 6 | 3 | 1 (unit) |
| Order confirmation in English | 4 | 2 | 0 |
| Payment reminder in Marathi | 5 | 4 | 2 (date, amount format) |
| Summary of a long chat | 10 | 5 | 1 (missed a promise) |
| Delivery note from the order sheet | 7 | 3 | 0 |
| **Total** | **32** | **17** | **4** |

*Hypothetical trial.* The tool saved 15 of 32 minutes over five tasks but needed four corrections, two of them in Marathi. The owner decides to use it first for English and Hindi, where the reviewer is strongest.

## A hypothetical example

*A hypothetical stationery distributor ("Paper Route", a fictional name) compared two tools for drafting customer replies. The plan with the lower headline rupee price required a separate charge for each reply above a monthly allowance; the owner's trial showed the expected volume would exceed the allowance. The choice was made on the calculated monthly cost, not the headline price.*

## Checklist

- [ ] Each price is recorded in rupees, with the date and plan.
- [ ] Tax treatment is confirmed with my accountant.
- [ ] Usage charges are included in the cost.
- [ ] Data terms are read on the vendor site, with the date.
- [ ] A trial on my own tasks is recorded.

## Common mistakes

- **Comparing headline prices only.**
- **Ignoring usage charges.**
- **Choosing a tool whose data terms I have not read.**
