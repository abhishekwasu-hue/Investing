from h import *
SLUG = "ch15-the-decision-journal.md"

def build():
    bands = {60: (5, 3), 70: (5, 4), 80: (6, 5), 90: (4, 3)}   # confidence: (predictions, came true)
    n = sum(v[0] for v in bands.values()); hit = sum(v[1] for v in bands.values())
    assert (n, hit) == (20, 15)
    rows = []
    for c, (k, h_) in bands.items():
        rate = Dm(h_) / k * 100
        rows.append([f"{c}%", k, h_, f(rate, 1) + "%", f(rate - c, 1)])
    assert [r[3] for r in rows] == ["60.0%", "80.0%", "83.3%", "75.0%"]
    assert [r[4] for r in rows] == ["0.0", "10.0", "3.3", "-15.0"]
    brier = sum(h_ * (1 - Dm(c) / 100) ** 2 + (k - h_) * (Dm(c) / 100) ** 2 for c, (k, h_) in bands.items()) / n
    assert brier == Dm("0.1865") and q(brier, 3) == Dm("0.187")
    # reference score for always saying 50%
    assert Dm("0.25") == (Dm("0.5") ** 2)
    avg_conf = sum(Dm(c) * k for c, (k, _) in bands.items()) / n
    assert avg_conf == Dm("74.5") and Dm(hit) / n * 100 == 75
    t1 = tbl(["Stated confidence", "Predictions", "Came true", "Actual rate", "Gap (points)"], rows, [4, 3, 3, 3, 3])
    return f"""# Chapter 15: The Decision Journal

Chapter 7 introduced the decision log: the decision, the options, the reason and a review date. This chapter turns it into a working tool. A decision journal does three jobs. It records what you knew when you decided, so you cannot rewrite history. It separates the quality of a decision from the luck of its outcome. And, if you add a stated confidence, it shows over time whether your confidence is calibrated. It is not a diary and should take five minutes per entry.

## What to record, and when

Record at the moment of the decision, not afterwards. Use these fields:

| Field | What goes in it |
|---|---|
| **Decision** | One sentence: "I will do X." |
| **Options considered** | The alternatives, including "do nothing" |
| **What I know** | Facts, with where each came from |
| **What I do not know** | The gaps that would change the decision |
| **Reason** | Why this option, in two lines |
| **Expected result** | What you expect to see, measurable if possible |
| **Confidence** | Your chance, as a percentage, that the expected result happens |
| **Reversible?** | Yes, partly, or no, and the cost of reversing |
| **Review date** | When you will compare the result to the expectation |

## How much care a decision deserves

Match effort to the cost of being wrong and the cost of reversing. A decision you can undo cheaply, such as testing a subject line, deserves a short entry and a quick start. A decision that is expensive to reverse, such as signing a year-long contract or hiring, deserves the full entry, a night's delay where possible, and a second reader. The test is one sentence: "If this is wrong, what does it cost me to undo it?"

## The pre-mortem

Before an important decision, imagine that it is a year later and the decision has failed. Write down three reasons why it failed. Then ask whether the decision still stands as written, or needs a safeguard. The exercise forces you to look for weaknesses you might otherwise skip. Record the three reasons in the journal; at review time, check which actually occurred.

## Judging the decision, not only the result

When you review, ask two separate questions: was the decision reasonable given what I knew? and did the result match? These give four cases.

| | Result as expected | Result not as expected |
|---|---|---|
| **Reasoning sound** | Repeat the method | Bad luck or missing information; add what you learned to the "do not know" list |
| **Reasoning weak** | Lucky; do not copy it | Fix the method |

Judging only the result teaches you to repeat lucky guesses and abandon sound ones.

## Checking your confidence

If you write a percentage for each expected result, you can later check whether it means anything. Count, for each confidence level, how many predictions came true.

### Worked example: twenty fictional entries

{t1}

Fifteen of 20 came true, a 75% hit rate against an average stated confidence of 74.5%, so overall the confidence looks close to calibrated. But the bands tell a different story: the 90% band came true 3 of 4 times, 15 points below its label. A simple score, the average of (stated chance minus outcome) squared, where the outcome is 1 if it came true and 0 if not, gives {f(brier, 3)} here; saying 50% for everything would score 0.250, and lower is better. The sample is too small to conclude anything about your judgement. With four to six predictions in a band, one result moves the rate by 17 to 25 points. Treat it as a way of noticing a habit, and look for it again after you have many more entries before changing how you state confidence.

## Writing a good expected result

An expected result you cannot check cannot be reviewed. Compare:

| Weak | Checkable |
|---|---|
| "The new service will do well." | "At least 4 of my 20 current clients will ask about it within 30 days." |
| "The tool will save time." | "My weekly admin hours will fall from 9 to 7 for three weeks in a row." |
| "The hire will work out." | "By week 8 she will complete the handover checklist with no more than two corrections." |

## Reviewing the journal

Each month (the review in Chapter 10), take the entries that fell due. For each, write: result, hit or miss, and one line on what you would do differently. Count the misses where the cause was a fact you did not know; they feed your research habit (Chapter 16). Count the ones where you knew the fact and ignored it; those are habit, not information.

**Prompt (untested in this environment):**

```
{SAFE}
Here are my decision journal entries that are due for review, with the expected result, stated confidence and actual result: [paste]. Return a table with columns: entry, hit or miss, my stated confidence. Then list any entry whose expected result is not checkable as written, with one sentence on why. Do not judge my decisions, do not infer causes, and mark any figure you cannot match to my input as NOT IN INPUT.
```

Verify the hit and miss labels against your own records before you add them up.

## Hypothetical example

*A fictional agency owner ("Marta Silva") added "what do I not know?" to every entry. Reading back six months later, she saw that the same gap, how long clients take to pay, appeared in seven entries. She then measured it for a quarter.*

## Checklist

- [ ] Each important decision is written down before it is made.
- [ ] Every entry has an expected result that can be checked.
- [ ] The cost of reversing is stated.
- [ ] The review date is in the calendar.
- [ ] Reviews ask about the reasoning and the result separately.

## Common mistakes

- **Writing the entry after the outcome is known.**
- **Stating confidence without ever counting.**
- **Over-reading a score from a handful of entries.**
"""
