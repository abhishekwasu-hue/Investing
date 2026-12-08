# Chapter 18: Quality Sampling, Scorecards and Calibration

Chapter 9 introduced a five-item scorecard and a weekly sample. This chapter works through the arithmetic of sampling and scoring, shows how to find out whether two checkers score alike, and gives a method for turning the results into a fix rather than a ranking of people. The data is fictional.

## How many conversations to check

Chapter 9 suggests ten conversations or five percent, whichever is larger. As a rule that gives:

| Conversations in the week | 5% of them | Sample (ten or 5%, whichever is larger, never more than the total) |
|---|---|---|
| 40 | 2 | 10 |
| 120 | 6 | 10 |
| 300 | 15 | 15 |
| 400 | 20 | 20 |

A sample is a window, not a measurement of the whole. It finds patterns worth fixing. It cannot prove that a rate is low, and it is poor at finding rare serious errors. For serious categories (promises about price, refunds, legal or safety), check **every** case, not a sample.

**How to draw the sample.** Number the week's conversations in the record, then use a spreadsheet's random-number column to pick, so that nobody chooses the easy ones. Include both AI-assisted and human-only replies in fixed shares, as Chapter 9 says.

## Scoring a sample

Score each item YES (2 points), PARTLY (1) or NO (0), as in Chapter 9, for up to 10 points a conversation. One item works as a gate: a NO on **Promise-safe** fails the conversation whatever its points, because a wrong promise creates an obligation.

A fictional ten-conversation sample. AI means an AI-assisted reply and H a human-only reply. The columns are Accurate, Complete, Promise-safe, Tone and Next step, and Pts is the total of 10.

| Case | Acc. | Compl. | Promise | Tone | Next | Pts | Gate |
|-------------|-----------|------------|--------------|----------|----------|-------:|----------|
| Q01 AI | Yes | Yes | Yes | Yes | Yes | 10 | pass |
| Q02 AI | Yes | Yes | Yes | Partly | Yes | 9 | pass |
| Q03 AI | Yes | Partly | No | Yes | Yes | 7 | FAIL |
| Q04 AI | Yes | Yes | Yes | Yes | Partly | 9 | pass |
| Q05 AI | Partly | Yes | Yes | Yes | Yes | 9 | pass |
| Q06 H | Yes | Yes | Yes | Yes | Yes | 10 | pass |
| Q07 H | Yes | Partly | Yes | Yes | No | 7 | pass |
| Q08 H | Yes | Yes | Yes | Partly | Yes | 9 | pass |
| Q09 H | Yes | Yes | Yes | Yes | Yes | 10 | pass |
| Q10 H | No | Yes | Yes | Yes | Yes | 8 | pass |

- The ten conversations score 88 of 100 points, an average of 8.8 points (88.0%). The average hides the gate: case Q03 scores 7 points but fails on promise, which is the case that needs action.

Counting the Yes scores by item:

| Item | Yes (of 10) | Partly or No |
|-------------------------------------------|--------------------:|-------------------------:|
| Accurate | 8 | 2 |
| Complete | 8 | 2 |
| Promise-safe | 9 | 1 |
| Tone | 8 | 2 |
| Next step | 8 | 2 |

- Tone scored Yes in 8 of 10. The other two are the place to look for a pattern in the wording.
- AI-assisted replies scored 44 points over five conversations, and human-only replies 44 over five: the same. 4 of the five AI-assisted conversations had at least one imperfect item, against 3 of the five human-only. With five cases on each side, do not conclude anything about which is better. A single conversation moves a rate by 20 percentage points.

**Check:** what one extra error does. Two imperfect conversations in ten is 20%; three in ten is 30%. A change of ten percentage points can be one conversation.

## Do the checkers agree?

If two people score the same conversations differently, the scorecard is vague, and the results mean little. Calibration is a short routine to find out:

1. Both checkers score the same four conversations (20 item judgements) without talking.
2. Count the items on which they agree.
3. Meet and discuss every difference. Clarify the item wording.
4. Repeat next month.

A fictional calibration: the two checkers agree on 17 of 20 judgements, which is 85% agreement. Percent agreement can look good when most items are "Yes", because they would agree often by chance. A measure that adjusts for chance is Cohen's kappa. It is the observed agreement, less the agreement expected by chance, divided by one minus the chance agreement.

Here the observed agreement is 0.85. The chance agreement, from how often each checker used each score (A: 15 Yes, 3 Partly, 2 No. B: 14 Yes, 3 Partly, 3 No), is 0.5625. Kappa is 0.66. A kappa near one means strong agreement beyond chance; near zero means no better than chance. There are published rules of thumb for labelling the in-between values, but do not rely on a label. The practical test is to meet and discuss the 3 differences, then decide whether the item wording should change. The number tells you whether to hold that meeting.

## From scores to fixes

Chapter 9 says every error has one of four causes. Count them over a month. A fictional month of 14 errors:

| Cause | Errors | Share |
|-------------------------------------------------------|---------------:|------------------:|
| Knowledge base wrong or missing | 6 | 42.9% |
| Process unclear | 3 | 21.4% |
| Training needed | 3 | 21.4% |
| Tool drafted badly | 2 | 14.3% |

The knowledge base accounts for 42.9% of the errors, so the first fix is a knowledge-base fix (Chapter 17), not training. If the table had shown training as the main cause, the answer would change. Fix the largest cause first, then count again next month.

## The coaching note

Coaching works best when it is short, specific and based on the record. A template for a five-minute conversation:

| Part | Content |
|---|---|
| The case | Ticket number and the words in the reply |
| What the scorecard shows | The item and the score |
| What the standard says | The article, the voice card or the policy |
| What to do next time | One action |
| Support | What the person needs, such as an article, a template or time |

Never use scorecard results in public, and never treat one sample as a verdict on a person. The measure belongs to the process.

## Using AI as a first-pass checker

An AI checker can flag cases for a human to read first. Test it against conversations you have already scored (Chapter 9), and re-test whenever the scorecard or the articles change. A useful test: score twenty items yourself, ask the tool to score the same items, count the agreement, and calculate kappa as above. If the tool misses promise errors, do not use it to skip any case.

## Hypothetical example

*A fictional landscaping firm sampled ten conversations a week and found one promise error in the first week and none in the next three. The owner did not conclude the fault was fixed. She kept checking every message that mentioned a date or a price, which is a small number, and kept the random sample for everything else. The example is hypothetical.*

## Checklist

- [ ] The sample size rule is written and the sample is drawn at random.
- [ ] Promise-safe is a gate, and serious categories are checked in full.
- [ ] Two checkers calibrate at least quarterly, and differences are discussed.
- [ ] Errors are counted by cause, and the largest cause is fixed first.

## Common mistakes

- **Choosing which conversations to check.**
- **Comparing human and AI replies on a handful of cases.**
- **Scoring without agreeing what each item means.**
