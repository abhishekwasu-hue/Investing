# Chapter 11: Where AI Helps and Where It Should Not

The first ten chapters took you from readiness to a 90-day rollout. The rest of this book is a working toolkit for Part V, a set of playbooks you can use once the rollout has started: step-by-step routines, worked examples with checked arithmetic, scorecards and exercises. Chapters 11 to 21 are the playbooks. Chapters 22 and 23 are scenarios, and Chapter 24 is practice with answer keys. Every rupee figure in them is an invented example. Every name is fictional. None of them is a price list, a tax statement or a promise of a result.

This first playbook answers a question that comes before any tool: which tasks in your business are suitable for AI help at all, and how closely must a person check the result? The aim is a short written list, not a slide.

## Score each task on four questions

Take every task you are thinking of handing to an AI tool. Score it from 1 (low) to 5 (high) on four questions. Do the scoring with the person who does the task today.

- **Volume.** How many times a week does the task happen?
- **Repetition.** How similar is each round to the last?
- **Error cost.** If the output is wrong and nobody notices, how much damage follows in rupees, in goodwill or in records?
- **Sensitivity.** How much personal, financial or confidential information does the task touch?

Then apply a rule, written down before you see the scores so you do not bend it to fit a favourite idea. The rule used in this book is only an example; change the thresholds to suit your business and keep the changed rule in writing.

- If error cost is 4 or 5, or sensitivity is 4 or 5: **Keep with a person.** An AI tool may help with wording, but a person decides and does the work.
- Otherwise, if volume and repetition are both 3 or more and error cost and sensitivity are both 3 or less: **Pilot with a check.**
- Everything else: **Occasional help only.** Not worth a pilot yet.

## A scored example

The table scores twelve typical tasks for an invented small business. The scores are the publisher's illustration, not measurements. Your own scores will differ, and the differences are the point.

| Task | Volume | Repeat | Error cost | Sensitivity | Verdict (rule below) |
|------------------------|:---------:|:---------:|:--------:|:--------------:|------------|
| Draft a routine WhatsApp reply from the rate card | 5 | 5 | 2 | 2 | Pilot with a check |
| Summarise the day's chats into the order record | 4 | 4 | 2 | 3 | Pilot with a check |
| Pull fields from supplier bills for entry | 4 | 4 | 3 | 3 | Pilot with a check |
| Suggest matches between UPI credits and invoices | 4 | 4 | 3 | 3 | Pilot with a check |
| Draft payment reminder messages | 3 | 4 | 2 | 2 | Pilot with a check |
| Translate a product description | 3 | 3 | 3 | 1 | Pilot with a check |
| Write a one-page staff training card | 2 | 3 | 2 | 1 | Occasional help only |
| Set a price that is not on the rate card | 2 | 1 | 4 | 3 | Keep with a person |
| Decide a credit limit for a new customer | 2 | 2 | 5 | 4 | Keep with a person |
| Calculate staff salaries | 3 | 5 | 5 | 5 | Keep with a person |
| Answer a customer's request about their personal data | 1 | 1 | 4 | 5 | Keep with a person |
| Reply to a legal notice | 1 | 1 | 5 | 5 | Keep with a person |

By the rule, 6 tasks are pilot candidates, 1 are occasional help only and 5 stay with a person. Notice what the rule does. It does not reward the most exciting task. It rewards the dull, frequent, low-damage ones, which is where a first pilot usually belongs. Notice too that salary calculation scores high on volume and repetition and still stays with a person, because an error is costly and the data is sensitive.

## Three levels of checking

Once a task is a pilot candidate, decide how it will be checked. Write the level next to the task.

| Level | What the person does | Suits | Never suits |
|-----------------|--------------------|--------------------|--------------------|
| 1 Spot check | Reads a sample of outputs each week and logs errors | Internal drafts, summaries, training cards | Anything that reaches a customer with a price or a promise |
| 2 Check every output | Reads each output against its source before it is used or sent | Customer replies, quotes, field extraction, match suggestions | High-volume tasks where the check takes longer than the task |
| 3 Person decides | The tool may suggest wording; a person makes the decision and the record | Credit limits, exceptions, staff pay, legal and data-rights matters | Nothing: this is the safe default when in doubt |

Start every pilot at Level 2. Move a task down to Level 1 only after your own log shows a stable low error count over several weeks, and only for tasks where a rare error is cheap. Move it up to Level 3 at once if a serious error appears.

## Tasks that never leave a person

Whatever the scores, some duties stay with a named person: signing or approving a payment, setting a price outside the rate card, deciding whether a customer is creditworthy, replying to a legal or tax notice, answering a request that concerns someone's personal data (Chapter 7), and anything involving a complaint that could become a dispute. The tool may draft; the person owns the words and the consequence.

## A question for every task: what if the tool is wrong, quietly?

AI tools can produce fluent text that is wrong, and the fluency hides the error. Ask for each pilot task: if the tool were wrong in the most believable way, who would notice, how soon, and what would it cost? If the honest answer is "nobody, for weeks", the task needs a check built into the process (Chapter 16) or should not be a pilot.

**Prompt (untested in this environment):**

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
I will give you a list of tasks with four scores each (volume, repetition, error cost, sensitivity, each 1 to 5). Apply exactly this rule and nothing else: if error cost is 4 or 5, or sensitivity is 4 or 5, the verdict is "Keep with a person"; otherwise if volume and repetition are both 3 or more and error cost and sensitivity are both 3 or less, the verdict is "Pilot with a check"; otherwise "Occasional help only". Return a table with the task, the four scores and the verdict. Do not change my scores or add tasks. Tasks: [paste]
Mark any statement you cannot match to the input above as NOT IN INPUT.
```

## Worked example: scoring in a fictional workshop

*A fictional furniture workshop ("Sample Woodworks", an invented name) listed its eight weekly tasks and scored them with the foreman and the accounts clerk. The owner had expected the first pilot to be quotation drafting for large orders. The scores put it at error cost 5, because a mistaken quote on a large order commits real money, so the rule placed it with a person. The shortlist instead held two tasks: drafting the weekly status message to customers whose orders were in progress, and tidying the foreman's voice notes into a job-card summary. Both were Level 2: the foreman read every output against the job card before it was used. The owner wrote the quotation task into the file as "revisit after the pilot", with the reason.*

The example is fictional and shows the method, not a result.

## Checklist

- [ ] Every candidate task is scored on volume, repetition, error cost and sensitivity, with the person who does it.
- [ ] The verdict rule is written down before the scores are seen.
- [ ] Each pilot task has a check level, starting at Level 2.
- [ ] The list of tasks that never leave a person is written and shared.

## Common mistakes

- **Choosing the exciting task rather than the frequent, low-damage one.**
- **Scoring alone, without the person who does the task.**
- **Moving to a lighter check because the tool sounds confident.**
