# Chapter 19: The Rupee Cost and Benefit Worksheet

A tool is worth buying when the benefit it brings, in rupees you can see, is more than its full cost. That sounds obvious. The difficulty is that costs are scattered (the subscription, the tax, the usage charges, your own time, training, the checking) and benefits are soft (hours saved, fewer disputes, steadier cash). This chapter gives a worksheet that puts them on one page, with worked numbers, and shows how sensitive the answer is. It does not replace the cost worksheet in your package, which handles the monthly tool cost with tax and extra units; it uses that worksheet's result as one line.

All amounts in this chapter are invented examples, including the hourly values. Use your own. Tax is shown only as the worksheet in Appendix A computes it with an example percentage; confirm the treatment of tax on your invoices with your accountant.

## Step by step

**When:** after a pilot has produced time data (Chapter 18), and again at each renewal.

**Steps:**

1. Take the monthly tool cost from the cost worksheet: subscription plus extra units, with tax as on the vendor's invoice.
2. List one-off costs: your set-up time, staff training time, any paid help (for example a language reader), and any equipment. Value time at a rate you can defend, for instance what the person costs the business per hour. Write the rate down.
3. Spread the one-off costs over twelve months, or over the period you expect to use the tool, and add the result to the monthly cost.
4. Take the benefit from your pilot: hours saved a month. Multiply by the value of an hour. Count it only if you can say what the hour is used for.
5. Subtract the monthly cost from the monthly benefit. Compute the payback: one-off costs divided by the monthly benefit less the monthly tool cost.
6. Test it: halve the volume, double the usage charges, add an hour a week of checking. See where the answer turns negative.

**Check:** every figure has a source, an author and a date, and the test in step 6 is recorded next to the answer.

## The cost side, computed

| Line | Basis (all invented) | Rs |
|------------------------------|-----------------------------|------------:|
| Tool, per month with tax and extra units | Worksheet result in Appendix A | 1,445.50 |
| Owner set-up time | 6 hours at Rs 400 an hour | 2,400.00 |
| Staff training time | 5 people, 3 hours each, at Rs 150 an hour | 2,250.00 |
| Language reader's review of the phrase bank | One-off fee, invented | 1,500.00 |
| **One-off costs** |  | **6,150.00** |
| One-off costs spread over 12 months | 6,150.00 divided by 12 | 512.50 |
| **Monthly cost** | 1,445.50 plus 512.50 | **1,958.00** |

The one-off costs add to Rs 6,150.00; spread over 12 months that is Rs 512.50 a month, so the full monthly cost is Rs 1,958.00.

## The benefit side and the answer

The pilot in Chapter 18 saved 5.6 minutes a quote on 240 quotes a month, which is 22.4 hours a month. At the invented Rs 150 an hour, that is Rs 3,360.00 a month. The net is 3,360.00 less 1,958.00, which is Rs 1,402.00 a month. The one-off costs of Rs 6,150.00 are repaid in 3.21 months out of the benefit after the tool cost, so a little over three months.

## Test the answer

| Case | Hours saved a month | Value at Rs 150 an hour | Monthly cost | Net per month |
|-----------------|----------:|-------------:|-------------:|--------------:|
| Base case (Chapter 18 numbers) | 22.4 | 3,360.00 | 1,958.00 | 1,402.00 |
| Half the volume | 11.2 | 1,680.00 | 1,958.00 | -278.00 |
| Break-even | 13.05 | 1,958.00 | 1,958.00 | 0.00 |

At half the volume the net turns negative: a loss of Rs 278.00 a month, with the tool cost held at the same figure for simplicity. The break-even is 13.05 hours a month, which at 240 quotes a month needs about 3.26 minutes saved on each quote. The pilot saved 5.6, so there is a margin, but not a large one, and the answer depends on volume. A business with a quiet season should work out the answer for the quiet month too.

## Benefits and costs the worksheet cannot count

- Fewer disputes, steadier cash, calmer staff and faster answers to customers are real but hard to put in rupees. List them beside the numbers and do not fold them into the total.
- The cost of an error that is not caught is not in the worksheet. If a wrong quote could cost more than the monthly saving, the check step is the real cost; keep it.
- A tool that is cheap now may become dearer at renewal. Re-run the worksheet then.
- The value of an hour matters. If the person's time saved cannot be used for anything, the benefit in rupees is zero, whatever the arithmetic says. Say so in the file.

**Prompt (untested in this environment):**

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Using only the figures below, compute: one-off total, one-off cost per month over 12 months, monthly cost, monthly benefit (hours saved times value per hour), net per month, and payback months (one-off total divided by monthly benefit minus monthly tool cost). Show every step of the arithmetic and round money to two decimals. Do not add any figure I have not given. Figures: [paste] Return a table with one row per computed value (label and value in INR), then the arithmetic as a numbered list.
Mark any statement you cannot match to the input above as NOT IN INPUT.
```

## Worked example: a fictional diagnostic-lab front desk

*A fictional small diagnostic lab ("Sample Diagnostics", an invented name) priced a tool for drafting appointment confirmations. The owner's worksheet gave a small positive net in the base case and a negative net when the expected number of appointments fell by a third in the monsoon months. Rather than reject the tool, the owner took a plan that could be cancelled at the end of any month, and wrote a note to re-run the worksheet each quarter with the real counts.*

The example is fictional and describes a method, not a result.

## Checklist

- [ ] The monthly tool cost comes from the worksheet, with tax as invoiced.
- [ ] One-off costs, including my own time, are listed and spread over a stated period.
- [ ] Benefits count only hours that will be used.
- [ ] The answer is tested at lower volume and higher charges.
- [ ] The worksheet is re-run at each renewal.

## Common mistakes

- **Counting saved hours that are never used.**
- **Leaving out the checking time and the set-up time.**
- **Quoting a single net figure without testing it.**
