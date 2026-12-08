# Chapter 19: Measuring the Pipeline Without Fooling Yourself

Chapter 5 asks for stages with exit criteria and a weekly review. Once the record is kept honestly, it can answer questions: where do leads drop out, which sources are worth their cost, how long does a sale take, and what is the open pipeline worth. This chapter shows how to calculate those from a simple record, and how not to read more into the numbers than they hold. All data is fictional and the sample is small on purpose, to show the limits.

## The funnel

Count how many leads reached each stage in a period, then divide. A fictional twelve-week funnel:

| Stage reached | Count | Share of the stage before | Share of all enquiries |
|-------------------------------------|----------:|--------------------:|--------------------:|
| Enquiries | 120 |  | 100.0% |
| Qualified (score 6 or more) | 66 | 55.0% | 55.0% |
| Discovery done | 44 | 66.7% | 36.7% |
| Proposal sent | 30 | 68.2% | 25.0% |
| Won | 12 | 40.0% | 10.0% |

Each stage conversion is the count divided by the count of the stage before. Of 120 enquiries, 12 were won, which is 10.0% of all enquiries and 40.0% of quotes. Both are legitimate, and they answer different questions. The first judges the whole system, and the second judges the proposal step.

The funnel shows where the loss is largest: the first filter drops 45% of enquiries (54 of 120), and a third of qualified leads (22 of 66) did not reach discovery done. That is a clue to investigate, not a conclusion. A strict qualification standard (Chapter 3) is supposed to remove leads early.

## Why they were lost

Of the 30 quotes, 18 were lost. Record a reason, in one of a few fixed categories, for each:

| Reason recorded for loss | Quotes | Share of the 18 lost |
|-----------------------------------------------|---------------:|--------------------------:|
| Price | 7 | 38.9% |
| Timing | 5 | 27.8% |
| Chose a competitor | 4 | 22.2% |
| No reply | 2 | 11.1% |

Price was the recorded reason for 7 of 18. Reasons are what the lead said, which may be polite rather than complete, so treat the table as the lead's stated reasons. It tells you which objection entries to write first (Chapter 13).

## Which sources deserve the spend

Record where each enquiry came from, and what you spent. A fictional table:

| Source | Leads | Qual. | Won | Spend | Revenue | Per win | Return |
|--------------|----------:|----------:|-------:|----------:|-------------:|---------:|-----------:|
| Referral | 22 | 15 | 6 | 300 | 9,600 | 50.00 | 32.0 |
| Directory listing | 40 | 20 | 3 | 600 | 4,200 | 200.00 | 7.0 |
| Paid social ads | 38 | 12 | 2 | 900 | 2,800 | 450.00 | 3.1 |
| Search / own website | 20 | 19 | 1 | 0 | 1,200 | none counted | n/a |
| **All** | 120 | 66 | 12 | 1,800 | 17,800 | 150.00 | 9.9 |

Qual. is leads that scored 6 or more. Per win is spend divided by wins, and Return is revenue divided by spend. Spend is the cost counted for that source; "none counted" means no spend was recorded, not that the source was free, because staff time is not in the table. The averages are: 50.00 per win from referral, 200.00 from the directory and 450.00 from paid social, against 150.00 overall.

What the table does and does not say:

- Search and the owner's own website brought only 1 win from 20 leads, but 95% of its leads qualified (19 of 20), against 31.6% for paid social ads (12 of 38), so its leads were better suited even though few closed.
- Referrals qualified at 68.2% and produced the most wins, but 6 wins is too few to rank sources with confidence. A single sale moves a source's figures a great deal.
- Revenue per unit of spend ignores profit, repeat business and the time each source consumes.

Use a table like this to ask where to look next, for example whether a few more referrals could be earned, not to cut a channel after one quarter.

## How long a sale takes

For won deals, count calendar days from enquiry to decision. Twelve fictional wins took 9 to 30 days. The mean is 17.0 days and the median is 15.5. Use the median to describe a typical sale, as in Chapter 12.

The median is also a stale-item rule. An open item that has been in its stage for more than twice the median, here more than 31 days, is reviewed. Of five open quotes with days in stage of 8, 20, 33, 14 and 5, only Q-103 (33 days) is flagged. A flagged item gets a dated action, a move to nurture, or closure with a reason (Chapter 5).

## What is the open pipeline worth

A weighted pipeline multiplies each open quote by the chance of winning it. The only honest source of that chance is your own history. The fictional shop won 12 of 30 quotes, 40%. Five open quotes total 8,950:

| Measure | Value |
|---|---|
| Open quotes (5), total value | 8,950 |
| Weighted at the historic 40% | 3,580.00 |
| Weighted at a pessimistic 25% | 2,237.50 |
| Weighted at an optimistic 55% | 4,922.50 |
| Largest quote | 3,200 (35.8% of the total) |
| Weighted at 40% without the largest quote | 2,300.00 |

One quote is 35.8% of the total, so the figure depends on one decision. The weighted value is an expectation over many quotes, and it does not describe any single quote: that quote is either won or not. A range and a note on the largest deal are more honest than a single number.

## Rules that keep the numbers honest

1. **Stage changes only on the exit criterion.** Otherwise conversion rates mean nothing.
2. **Close with a reason.** Items left open inflate the pipeline and distort every rate.
3. **Do not edit history.** If a stage was recorded wrongly, add a correction with the date.
4. **Define each measure once**, in writing, and keep the definitions fixed for the quarter.
5. **Report counts next to percentages.** A rate without its count hides how small the sample is.
6. **Do not set targets from one quarter's numbers.** Compare periods only when the definitions are unchanged.

## Using AI with pipeline data

AI is useful for summarising notes into the loss-reason categories you chose. It should not calculate rates or forecast. Do the sums in the spreadsheet and keep the tool for text.

**Prompt (untested in this environment):**

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
For each closed-lost note below, assign exactly one reason from this list: Price, Timing, Chose a competitor, No reply, Other. Quote the words that support each choice. If the note gives no reason, write "NO REASON RECORDED". Do not count or calculate. Notes: [paste]
Mark any statement you cannot match to the input above as NOT IN INPUT.
Return the answer as a table with columns Note, Reason, Quoted words.
```

Count the table in the spreadsheet, and spot-check ten rows against the notes.

## Hypothetical example

*A fictional bookkeeper's referral clients accounted for most of her wins, while a directory listing produced many enquiries and few wins. She did not cancel the listing after one quarter. She wrote down what she would need to see in two more quarters to keep it, such as a minimum number of wins, and she asked her referral clients whether they would introduce someone. The example is hypothetical.*

## Checklist

- [ ] The funnel is counted from stage exit criteria.
- [ ] Lost items carry a reason from a fixed list.
- [ ] Source tables show counts and spend, and note what is not counted.
- [ ] The weighted pipeline is shown as a range, with the largest deal named.

## Common mistakes

- **Reading trends into tiny counts.**
- **Weighting the pipeline with guessed probabilities.**
- **Changing definitions mid-quarter.**
