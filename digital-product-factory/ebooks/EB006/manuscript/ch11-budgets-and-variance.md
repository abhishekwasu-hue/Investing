# Chapter 11: Budgets and Variance

A budget is a written plan for income and costs over a period, usually a year split into months. For a small business it does two jobs: it makes the owner decide in advance what the year should look like, and it gives the monthly figures something to be compared with. The comparison, the variance, is where the budget earns its keep. This chapter shows how to build a simple budget from your own records, how to read variances, and how to use AI tools to draft explanations without letting them invent reasons.

## Building the budget from records, not hopes

Start from last year's actual figures, by account and by month, if you have them. For each line, decide what will be different this year, and write the reason beside it: a price change already agreed, a new subscription, a contract that ended. A budget line without a reason is a guess. Keep the budget at the same level of detail as your chart of accounts (Chapter 1), so that the monthly comparison is like with like.

If you have no history, build the budget from known commitments (rent, subscriptions, insurance) and conservative estimates for income, and mark the estimates clearly. Replace them with actual figures as the months pass.

## Reading a variance

Variance = actual − budget. Express it both as an amount and as a percentage of the budget, because a large percentage on a small line may matter less than a small percentage on a large one.

| Line | Budget | Actual | Variance | Variance % | Over the threshold? |
|---|---|---|---|---|---|
| Software subscriptions | 2,600 | 3,000 | +400 | +15.4% | Yes (above 10%) |
| Travel | 2,000 | 1,800 | −200 | −10.0% | No (a saving, at the threshold) |

*Synthetic figures for one quarter.* For costs, a positive variance means you spent more than planned. Decide a threshold in advance — for example, any line more than 10% above or below budget — and explain every line that crosses it. A large under-spend needs an explanation too: it may be a saving, or a bill that has not been recorded yet. If you want a ready template, any spreadsheet with budget, actual, variance and variance % columns will do.

## Explaining variances honestly

Every explanation should name a cause you can evidence: a document, a decision, a timing difference. Common causes are:

- **Timing.** A cost budgeted for one month arose or was recorded in another. The variance reverses later.
- **Volume.** More or less activity than planned (more customers served, more materials used).
- **Price.** The same activity cost more or less per unit.
- **A decision.** Something was bought or stopped that the budget did not include.
- **An error.** A miscategorised entry. Correct the books, not the explanation.

An AI tool can draft the explanation from your figures and notes, but it does not know the causes. Ask it to use only the notes you provide and to write "no explanation provided" where none exists. The owner confirms every explanation before it goes into the management summary (Chapter 7).

**Prompt (untested in this environment):**

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
For each budget line below whose variance is more than [threshold] percent, write one sentence explaining the variance using only the notes provided. If there is no note for a line, write NO EXPLANATION PROVIDED. Show the variance arithmetic. Do not suggest tax treatment. Lines: [paste] Notes: [paste]
```

## Reforecasting during the year

Keep the original budget unchanged for comparison, and add a forecast column that you update each quarter with what you now expect for the rest of the year. Comparing actual figures with both shows two things: how good the original plan was, and how the year is now likely to end. Write the reason for every forecast change.

## Hypothetical example

*A hypothetical design studio built its first budget from the previous year's records. In the first quarter, software subscriptions ran 15% over budget. The variance explanation, confirmed by the owner, was a decision: two new design tools had been added mid-quarter for a large project. The owner kept the original budget, updated the forecast for the rest of the year, and set a rule that any new subscription above a set amount needs a note in the budget file before purchase. The figures are invented for illustration.*

## Checklist

- [ ] The budget is built from records, with a reason for every change from last year.
- [ ] Variances are shown as amounts and percentages, with a threshold set in advance.
- [ ] Every variance above the threshold has an evidenced explanation, confirmed by the owner.
- [ ] AI-drafted explanations use only the notes provided.
- [ ] The original budget is kept; a forecast column is updated quarterly.

## Common mistakes

- **Budgets built on hopes rather than records.**
- **Explaining a variance that is really an error.** Correct the books first.
- **Overwriting the budget with the forecast.** You lose the comparison.
- **Accepting a plausible AI explanation without evidence.**
