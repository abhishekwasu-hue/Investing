# Chapter 11: Choosing What to Automate

Chapters 1 to 10 gave you the method for one automation. The harder question comes before it: with a dozen jobs that could be automated, which one first, which later, and which not at all? Part V adds tools for design, and this chapter gives the first of them, a scoring method you can run in an hour with a pencil or a spreadsheet. Every business name, number and score in this chapter is invented to show the arithmetic. They are not benchmarks and they are not measurements of any real business.

## Four questions and a gate

For each candidate process, answer four things on a scale of 1 to 5.

- **F, frequency.** How often does it happen? 1 is a few times a year; 5 is several times a day.
- **R, rule clarity.** Could you write the rule on one page so that a stranger would get the same answer? 1 is "it depends on my judgement"; 5 is a plain if-then rule.
- **D, data readiness.** Is the input already in a structured place with consistent values? 1 is scattered messages and paper; 5 is a form or sheet with required fields.
- **S, error safety.** If the automation gets one case wrong and nobody notices for a week, how bad is it? 5 means a cheap, visible, easily reversed mistake. 1 means money moves, a customer is wrongly refused, or a legal or personal-data issue follows.

A fifth number is computed, not guessed. **V, value band.** Multiply runs per month by minutes per run to get minutes a month. Then use the bands: under 60 minutes is 1; 60 to 179 is 2; 180 to 479 is 3; 480 to 959 is 4; 960 or more is 5. Use your own measured minutes where you have them, and a stated estimate where you do not.

The **score** is a weighted sum, with weights written down before you score: F x 1, R x 2, D x 2, S x 2, V x 1, for a maximum of 40. The weights say that clear rules, ready data and safe errors matter more than raw volume. Change the weights if your situation differs, but change them before you look at the results.

Then apply the **gate**, in this order:

1. If S is 2 or lower, the verdict is **Keep with a person**, whatever the score. An automation may still prepare information, but a person decides and acts.
2. Otherwise, if R or D is below 3, the verdict is **Fix first**: clarify the rule or clean the data, then score again.
3. Otherwise, a score of 33 or more is **Build now**, and anything lower is **Later**.

The 33-point line is an example; set yours so that no more than two or three processes land in "Build now" at once, because the 90-day plan in Chapter 10 adds one automation at a time.

## Ten processes, scored

The table scores ten invented processes for an invented business. The minutes columns come from the runs and minutes in the note below the table; the scores come from the weights above and were computed by a script, then spot-checked by hand.

| Process | Minutes a month | Value band | F | R | D | S | Score of 40 | Verdict |
|----------------------|-----------:|:--------:|:----:|:----:|:----:|:----:|---------:|--------------|
| Website enquiry to enquiry sheet | 960 | 5 | 5 | 5 | 4 | 4 | 36 | Build now |
| Invoice reminder when 7 days overdue | 360 | 3 | 4 | 5 | 4 | 3 | 31 | Later |
| File scanned documents into client folders | 880 | 4 | 5 | 4 | 3 | 4 | 31 | Later |
| Booking confirmation message | 540 | 4 | 5 | 5 | 4 | 3 | 33 | Build now |
| Weekly sales summary from the order sheet | 180 | 3 | 2 | 4 | 4 | 4 | 29 | Later |
| Label support emails by topic (AI step) | 450 | 3 | 5 | 3 | 3 | 3 | 26 | Later |
| Approve a refund | 250 | 3 | 3 | 2 | 3 | 1 | 18 | Keep with a person |
| Update stock counts from supplier file | 400 | 3 | 3 | 4 | 2 | 3 | 24 | Fix first |
| Onboard a new employee (accounts and access) | 270 | 3 | 1 | 3 | 3 | 1 | 18 | Keep with a person |
| Post-event thank-you email | 150 | 2 | 3 | 5 | 5 | 4 | 33 | Build now |

Inputs behind the first column, in the order shown: runs per month times minutes per run were 240 x 4, 60 x 6, 440 x 2, 180 x 3, 4 x 45, 300 x 1.5, 25 x 10, 20 x 20, 3 x 90 and 30 x 5.

Check one row by hand. "Website enquiry to enquiry sheet" has F=5, R=5, D=4, S=4. Its 240 runs of 4 minutes make 960 minutes, which is value band 5. The score is 5x1 + 5x2 + 4x2 + 4x2 + 5x1 = 5 + 10 + 8 + 8 + 5 = 36 of 40, and it passes both gates, so the verdict is Build now. Check another: "Approve a refund" has S=1, so the gate returns Keep with a person before the score (18 of 40) is even considered.

Result of the rule on these ten: 3 Build now, 4 Later, 1 Fix first, 2 Keep with a person.

## What the scores do and do not tell you

The scores put a conversation on paper. They do not prove that a process is a good automation. Three cautions follow.

**The inputs are opinions.** Two people can give the same task a 3 and a 5 for rule clarity. Score together, and write one sentence of reason beside any 1, 2 or 5.

**Small changes can move a process across the line.** In the example, "Invoice reminder" and "File scanned documents" each score 31 of 40, two points under the line, while "Booking confirmation" and the thank-you email score 33 and sit on it. One point on one question would reorder them. A process within two or three points of the line is a judgement call; look at the reasons, not the number.

**A high score does not remove the need for the other chapters.** A "Build now" process still needs a data map (Chapter 2), a design card (Chapter 3) and the full test matrix (Chapter 6).

## Prompt: turn a rough list into a scoring sheet

**Prompt (untested in this environment):**

```
Input safety: use synthetic or redacted text only. Do not paste names, contact details, account numbers or passwords.
Below is my list of business processes, each with runs per month and minutes per run. Make a table with one row per process and these columns: process, minutes per month (runs x minutes), and value band using these bands: under 60 = 1, 60 to 179 = 2, 180 to 479 = 3, 480 to 959 = 4, 960 or more = 5. Show the arithmetic for each row. Leave the F, R, D and S columns empty for me to fill in. Mark any row with a missing number as MISSING INPUT. Do not guess any number. List: [paste]
```

## Worked example: a one-point disagreement

*An invented dental-lab office ("Bright Cast", a fictional name) scored "Invoice reminder when 7 days overdue" as S=3, because a reminder sent to a customer who has already paid is embarrassing but easily corrected. The office manager argued for S=2, because one wrong reminder to a large customer could cost goodwill. At S=3 the process scores 31 and lands in Later; at S=2 the gate sends it to Keep with a person. Either way it is not built first. They wrote down a middle path: start with the thank-you email and the enquiry sheet, and revisit the reminder as a draft that a person approves (Chapter 5) once those have four weeks of logged errors. The score did not settle the matter; it showed exactly what they disagreed about.*

## Checklist

- [ ] The scoring weights and the gate are written before any process is scored.
- [ ] Minutes a month come from measured or clearly estimated runs and minutes.
- [ ] Every process with S of 2 or lower is marked Keep with a person.
- [ ] No more than two or three processes are marked Build now at one time.
- [ ] Every 1, 2 and 5 has a one-sentence reason.

## Common mistakes

- **Scoring the exciting process instead of the repeated one.**
- **Moving the line after seeing the results.**
- **Treating a computed score as more reliable than the opinions behind it.**
