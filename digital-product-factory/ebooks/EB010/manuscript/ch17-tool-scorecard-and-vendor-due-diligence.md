# Chapter 17: A Tool Scorecard and Vendor Due Diligence

Chapter 6 gave a comparison sheet in rupees. This chapter adds two things an owner needs to choose well: a weighted scorecard that turns a messy comparison into a number you can defend, and a list of questions to put to any vendor before you pay or paste any real data. The tools in the example are invented and unnamed. No claim is made about any real product. Read the vendor's own pages and terms on the day you decide, and note the page and the date.

## Build the scorecard

**When:** after the five-task trial of each shortlisted tool (Chapter 6).

**Steps:**

1. Pick six or fewer criteria that matter for your business. A longer list spreads the weight too thin.
2. Give each criterion a weight so that the weights add to 100. Write the weights down before you score the tools, so the numbers do not follow a favourite.
3. Score each tool 1 to 5 on each criterion, using the trial record and the vendor pages, with a one-line reason for each score.
4. Multiply each score by its weight, add up, and compare. The most any tool can reach is 500, which is a score of 5 on everything.
5. Apply any gating rule you wrote first. A common one: a score below 3 on data terms removes a tool whatever its total.

**Check:** the weights add to 100, every score has a written reason, and the gating rule was written before the scoring.

## A scorecard, computed

The scores below are invented for three invented tools. Weights reflect an invented business that cares most about cost, then data and language.

| Criterion | Weight | Tool A | Tool B | Tool C |
|------------------------------|----------:|:--------:|:--------:|:--------:|
| Total cost in rupees, with tax and usage | 25 | 3 | 5 | 4 |
| Data terms and exit | 20 | 4 | 2 | 4 |
| Language fit on my samples | 20 | 5 | 3 | 4 |
| Ease for my staff | 15 | 4 | 5 | 3 |
| Support | 10 | 3 | 2 | 4 |
| Fit with my records and exports | 10 | 3 | 3 | 4 |

| Result | Tool A | Tool B | Tool C |
|---------------------------------------|---------:|---------:|---------:|
| Weighted total (out of 500) | 375 | 350 | 385 |
| As a percentage | 75.0% | 70.0% | 77.0% |
| Data score below 3? | no | yes | no |
| Weighted total if cost weight is 40 and data weight is 5 | 360 | 395 | 385 |

Tool C leads with 385 against Tool A at 375 and Tool B at 350. Tool B scores 5 on cost and on ease, and yet it ranks last at 350, and its data score of 2 would remove it under the gating rule even if it ranked first. That is the point of a gate: a cheap, easy tool that handles your data badly should not win on the total.

## Test the weights

A scorecard is only as honest as its weights, and weights are a judgement. Test them. In the last row of the table, the owner moves 15 points of weight from data terms to cost, giving cost 40 and data 5. Now Tool B totals 395 and tops the ranking, ahead of Tool C at 385 and Tool A at 360. The ranking changed because a cost-heavy view favours the cheapest tool. If a small change in weights flips the winner, say so in your decision note and decide on the gate and on the criteria you trust most, rather than on a total that is fragile. Here, the gate on data terms keeps Tool B out under either set of weights.

## Vendor due diligence: 18 questions

Put these questions in writing to each vendor you are seriously considering, and keep the answers with the date. Where a vendor answers in sales language, ask again for the page of the terms that says it. Do not accept a verbal assurance about data.

**Price and billing**

- What is the price in rupees, and does it include tax? On which page and date did I read it?
- What charges apply beyond the plan (per message, per document, per user, extra storage)?
- In which currency am I billed, and is there a card conversion charge?
- How do I cancel, and is there any charge or lock-in period?

**Data**

- Where is my data stored, and does the vendor say so in its terms?
- Is my content used to improve the vendor's models by default, and can I switch that off?
- How long is my content kept, and how do I delete it?
- Can I export all my records in a standard file before I leave?
- Who at the vendor can see my content, and under what conditions?

**Security and access**

- Does the tool support a second login step and separate user accounts?
- Can I remove a staff member's access the same day they leave?
- Is there a log of who did what?

**Language and fit**

- Which of my languages does it handle on my own samples (not the vendor's demo)?
- Does it handle Indian number grouping and rupee amounts correctly in my test messages?
- Can it work with my existing files and the formats my accountant uses?

**Support and continuity**

- When is support available, in which languages, and how fast is a reply promised in writing?
- What happens to my records if the vendor changes terms or shuts down?
- Who do I contact about a data problem, and is that person named?

## Red flags

- No named place where the terms and privacy information can be read.
- Reluctance to say in writing whether your content is used to train models, or how to turn that off.
- No way to export your records.
- Price that cannot be stated in rupees, or that changes by usage in a way you cannot estimate.
- Pressure to decide quickly or to enter real customer data before the trial.

## The decision note

Write a half-page note for the file: the tools compared, the scorecard, the gate result, the questions asked and their dates, and the decision with the reason. Review it at each renewal. Prices and terms change, and a note that is a year old describes a different product.

**Prompt (untested in this environment):**

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Below are my criteria with weights (summing to 100) and my scores for each tool (1 to 5). Compute each tool's weighted total out of 500 and its percentage, showing the arithmetic. Then apply this gate: any tool with a data-terms score below 3 is marked EXCLUDED. Do not change any score or weight, and do not recommend a tool. Criteria, weights and scores: [paste] Return a table with the columns tool, weighted total, percentage and status (INCLUDED or EXCLUDED), then the arithmetic for each tool as a list.
Mark any statement you cannot match to the input above as NOT IN INPUT.
```

## Worked example: a fictional accountant's office chooses a drafting tool

*A fictional small accounting office ("Sample Associates", an invented name) shortlisted three drafting tools. The partner wrote the weights first, with data terms and exit at 25 because the office handles client papers. After the trial, one tool scored highest on the total but its terms did not state whether content was kept for improving the vendor's models, and the vendor's reply was a general statement with no page reference. The partner scored it 2 on data and the gate removed it. The office chose the second-ranked tool, wrote the decision note and set a calendar reminder to re-read the vendor's terms before renewal.*

The example is fictional and describes a method, not a result.

## Checklist

- [ ] Weights are written before scores and add to 100.
- [ ] Every score has a written reason and a source or trial record.
- [ ] A gating rule on data terms is written and applied.
- [ ] The ranking is retested with different weights.
- [ ] A dated decision note is kept, with a renewal date to review it.

## Common mistakes

- **Setting the weights after seeing the totals.**
- **Letting a low price outweigh a weak data answer.**
- **Accepting a verbal assurance about data.**
