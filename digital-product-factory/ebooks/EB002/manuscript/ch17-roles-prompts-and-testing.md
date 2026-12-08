# Chapter 17: Job Cards, Prompt Recipes and Testing a Role

Chapter 3 introduced roles and job cards. This chapter completes them: four filled-in job cards you can copy, the parts of a prompt that make it checkable, a data-safety rule you can apply in seconds, a test you can run on any role, and ten recipes for work a solo owner repeats. Every prompt in this book is untested on a live AI service by the author. Treat each as a draft to test on synthetic data, and record your own results.

## A data-safety rule in three classes

Before any text goes to an AI tool, give it one of three labels:

| Class | Examples | Rule |
|---|---|---|
| **Open** | Your own published text, generic templates, invented examples | May be pasted |
| **Redacted** | Real work with names, contact details and numbers replaced by labels such as [CLIENT 1] | May be pasted after you have checked the redaction yourself |
| **Closed** | Passwords, payment card or bank details, health or identity documents, signed contracts, anything under a confidentiality promise | Never pasted |

Do the redaction yourself with find and replace. Do not paste unredacted text into a tool and ask it to redact the text for you. Check your tool's settings and its terms for how your data is stored and used, record the date you checked, and check again when the terms change. This book makes no claim about any vendor's terms.

## Five parts of a checkable prompt

1. **Role and task** in one sentence.
2. **Inputs**, in marked places such as [paste text], so that you know what you supplied.
3. **Rules** that limit invention: use only the inputs, mark gaps, do not add.
4. **Output format** so that the result can be compared with a checklist.
5. **A verification line** that tells you what to check and how.

A prompt that omits part 3 invites invented content. A prompt that omits part 4 produces output you cannot compare quickly.

## Four filled-in job cards

| | Researcher | Drafter | Checker | Administrator |
|---|---|---|---|---|
| **Purpose** | Summarise documents I supply | Produce a first draft inside a template | Test a draft against the brief and checklist | Turn notes into records and reminders |
| **Inputs allowed** | Open or redacted documents only | Brief, template, approved facts | Brief, source documents, checklist; not the drafter's reasoning | Redacted notes |
| **Output format** | Bullets, each with the source line | Template headings in order | YES, NO or UNKNOWN per checklist item with a quote | Table: item, owner, date |
| **Rules** | No claim without a quote; list gaps | No invented facts, prices or dates | Do not correct; do not mark YES without a quote | Do not add items not in the notes |
| **Escalation to me** | Conflicting sources | Missing inputs | Any NO or UNKNOWN | Dates in the past; unclear owner |
| **Human owner** | Me | Me (approve) | Me (decide) | Me |

## Testing a role before you rely on it

A role is ready for routine use only after it has been tested on cases that include the awkward ones. Build ten synthetic test cases: normal inputs, missing inputs, conflicting inputs, an unsupported question and a long input. Run the role. Record pass or fail and what failed.

| Test case | Type | Result | What failed |
|-----------------------|---------------------------------------|------------------------------|------------------------------|
| 1 | Normal | Pass |  |
| 2 | Normal | Pass |  |
| 3 | Normal | Pass |  |
| 4 | Missing input | Pass |  |
| 5 | Missing input | Fail | Invented a delivery date |
| 6 | Conflicting inputs | Pass |  |
| 7 | Conflicting inputs | Fail | Chose one value silently |
| 8 | Unsupported question | Pass |  |
| 9 | Unsupported question | Pass |  |
| 10 | Long input | Pass |  |

Result: 80% pass on this ten-case set (8 of 10). Both failures were of the kind the rules should have prevented (an invented date, a silent choice between conflicting values), so the rules were tightened and the same ten cases were run again.

**What this test shows and does not show.** Eight passes on ten cases is a result on these ten cases. If all ten had passed, the 95% upper bound on the true failure rate would still be about 25.9% (Chapter 18 explains the calculation). A small test finds gaps. It does not certify a role. Keep sampling live outputs.

## Version your prompts

Keep a short log for each job card: version number, date, what changed and why, and the test result. When an output goes wrong, look at the last change first. Without the log you cannot tell whether the tool, the prompt or the input changed.

## Ten recipes for solo operators

The prompts below are drafts. Each states inputs, an output format and a check. Test on synthetic data before real use.

**Prompt (untested in this environment):**

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Source text: [paste]. Task: summarise in under 150 words as bullets.
Quote the source line that supports each bullet. If a point is not in the source, leave it out.
```

Check three bullets against the source before using the summary.

**Prompt (untested in this environment):**

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Client brief: [paste]. Return a table with columns: question, why it matters, answered in brief (YES or NO).
List only questions the brief does not answer. Do not invent answers or assume scope.
```

Compare the questions with your own brief form from Chapter 16.

**Prompt (untested in this environment):**

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
My notes from a client call: [paste]. Return three lists with these labels: Decisions, Actions with owner and date, Open questions.
Use only the notes. If a date or owner is missing, write MISSING. Keep each item under 20 words.
```

Read the notes and the lists side by side; confirm every action.

**Prompt (untested in this environment):**

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Proposal text: [paste]. Checklist: deliverables with counts, exclusions, revision rounds, price, start condition, deadline.
Return a table with each checklist item, YES or NO, and the supporting line. Quote the line exactly. Do not rewrite the proposal. If an item is missing from the proposal, write NO.
```

Verify each NO against the proposal yourself before editing.

**Prompt (untested in this environment):**

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Draft: [paste]. Source facts: [paste]. List every statement in the draft that has no support in the source facts.
Return a numbered list and quote each statement. Do not fix or reword. If every statement is supported, write NONE FOUND.
```

Spot-check two statements marked supported. A tool can miss an unsupported one.

**Prompt (untested in this environment):**

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Error log rows (date, deliverable, what went wrong, root cause): [paste].
Return a table that counts rows per root cause, sorted from highest to lowest count. Show the counts only; do not suggest fixes. Do not guess a root cause: if a row has none, write MISSING.
```

Recount two causes by hand.

**Prompt (untested in this environment):**

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
A rough note on how I do [task]: [paste]. Return a numbered list of steps using only the note, then a list titled To confirm for anything unclear.
Keep it under 200 words. Do not add steps.
```

Run the steps yourself once; mark where they fail.

**Prompt (untested in this environment):**

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Weekly review answers: [paste]. Return exactly four lines: what finished, what did not and the cause, hours of unplanned work, one change for next week.
Use only my answers; if one is missing, write NOT ANSWERED.
```

Compare the four lines with your own plan.

**Prompt (untested in this environment):**

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Two versions of a document: [paste version 1] and [paste version 2]. Return a table with columns: section, what changed, effect on price, dates or deliverables.
Quote the changed text. If nothing changed in a section, leave the section out.
```

Open both versions and verify three rows.

**Prompt (untested in this environment):**

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
A client message: [paste]. List the questions asked as a numbered list, then mark each as INSIDE SCOPE, CHANGE or OWNER TO ANSWER using this scope: [paste].
Do not draft a reply. If the scope does not decide a question, mark it OWNER TO ANSWER.
```

Check each label against the scope text.

## Worked example

*A fictional consultant ("Vikram Rao") ran the ten-case test above on a checker role and found the two failures. He added two rules to the job card ("if inputs conflict, list both and stop"; "if a date is missing, write MISSING") and re-ran the same ten cases, where all ten passed. He then sampled live outputs weekly for a month. Version 2 of the card, the date and the two test results went into his log.*

## Checklist

- [ ] Every input has a class: open, redacted or closed.
- [ ] I redacted by hand and did not ask a tool to redact for me.
- [ ] Each role has a filled job card and a version log.
- [ ] Each role passed a ten-case test including missing, conflicting and unsupported inputs.
- [ ] I check live outputs by sampling (Chapter 18).

## Common mistakes

- **Testing only with easy cases.** The failures are in the awkward ones.
- **Changing a prompt without logging the change.**
- **Treating a passed test as permanent.** Tools and inputs change.
