# Chapter 6: Quality Control for Solo Work

When one person produces everything, quality control cannot depend on a colleague reading the work. It has to be built into the process as checks that you can run quickly, and as a point at which you stop a process that is failing. This chapter shows how to set a quality gate, sample outputs, and decide when a process needs changing.

## Three levels of checking

1. **Automatic checks:** rules a tool or a spreadsheet can apply, such as required fields, word limits, and totals that must reconcile.
2. **Structured review:** you read the output against a written checklist, every time, for the first several uses.
3. **Sampling:** once a process is stable, you check a fixed share of outputs, and increase checking again after any error.

Each level costs less time than the one above. Use the cheapest level that catches your error types.

## Build a checklist per deliverable

A checklist is a list of yes-or-no questions drawn from your past errors. Begin with the errors you have actually made. For example:

- Are all names and dates matched to the intake?
- Do all figures reconcile to the source?
- Is every claim supported by a source or a confirmed input?
- Is the tone right for this client?
- Does the file open and print correctly?

Add a question each time an error reaches a client. Remove a question only after it has caught nothing for twenty deliveries.

## Error log and root cause

Record each error: date, deliverable, what went wrong, where it was caught, and the root cause (tool error, input error, process gap, or your own slip). Review the log monthly. Look for root causes that repeat; fixing a repeated cause is worth more than checking harder.

## When to stop a process

Stop using a tool or process for a task when:

- two errors reach a client in one month from the same root cause, or
- the checking time exceeds the time saved over a four-week period, or
- you cannot explain the error.

A stop is not a failure. It is the quality gate working.

## Prompt: Check a draft against a checklist

**Prompt (untested in this environment):**

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Checklist (answer each item YES, NO or UNKNOWN, with the line or section that supports your answer):
[paste checklist]
Source documents: [paste]
Draft: [paste]
Rules: Do not correct the draft. Do not mark YES unless you can quote supporting text from the source documents. Use UNKNOWN when the source does not answer the question.
```

Use this as a second pass only. The owner decides what to change.


## Reading an error log: a worked analysis

A log is useful only when you read it for patterns. The example below shows ten errors recorded over one quarter by a hypothetical solo consultant, and how to analyse them.

| # | Deliverable | What went wrong | Caught where | Root-cause category |
|--|-----|------|-----|-----|
| 1 | Report | Client's revenue figure from last year used | Client | Input missing |
| 2 | Proposal | Wrong delivery date | Checker | Checklist gap |
| 3 | Report | Chart labels mismatched | Self, before sending | Checklist gap |
| 4 | Email | Promised a call slot that was taken | Client | Input missing |
| 5 | Report | Statistic with no source | Checker | AI invented a fact |
| 6 | Proposal | Price for an old package | Client | Input missing |
| 7 | Summary | Quoted a statement the client never made | Checker | AI invented a fact |
| 8 | Report | Late change not carried to the summary | Self | Late change |
| 9 | Proposal | Exclusions missing | Checker | Checklist gap |
| 10 | Report | Client's new logo not used | Client | Input missing |

*Hypothetical log.*

**Step 1: count by category.** Input missing: 4. Checklist gap: 3. AI invented a fact: 2. Late change: 1.

**Step 2: find the few causes behind most errors.** Two categories, input missing and checklist gap, account for 7 of the 10 errors (70%). Fixing these two first will remove most of the problems.

**Step 3: look at where errors were caught.** Four reached the client. All four were "input missing" errors: the draft was correct for the inputs it was given, but the inputs were out of date. The checker cannot catch these, because the checker compares the draft with the same out-of-date sources.

**Step 4: change the process, not the effort.** The consultant adds an intake step that asks the client to confirm current figures, prices and branding before work starts, and adds three lines to the proposal and report checklists: delivery date checked against the calendar, exclusions present, every chart label matched to its data. The two invented-fact errors were caught by the checker, which shows the drafter–checker separation is working.

## Severity, and how fast to respond

Not every error deserves the same response. Use three levels.

| Level | Example | Response |
|---|---|---|
| Minor | Typo, formatting, a heading out of order | Fix in the next revision; note in the log. |
| Significant | Wrong date, wrong name, missing exclusion | Correct the same day; tell the client if it was sent; add a checklist line. |
| Serious | Wrong price or figure the client may rely on; confidential data sent to the wrong person | Stop that deliverable type until the cause is fixed; tell the client immediately; take advice if data or contracts are involved. |

Record the level in the log. A rising number of significant or serious errors is a signal to reduce workload, not to work faster (Chapter 9).

## Hypothetical example

*A hypothetical translator for small businesses ("Priyanka Sen", a fictional name) kept an error log for two months. Of nine errors reaching clients, six came from a single root cause: a glossary of product names that had not been updated. She added a glossary check to her checklist and updated the glossary; no glossary-related errors reached clients in the following month.*

## Checklist

- [ ] Every deliverable type has a written checklist.
- [ ] Errors are logged with a root cause.
- [ ] The checklist changes when an error reaches a client.
- [ ] I have a stop rule for each process.

## Common mistakes

- **Checking everything equally.** Focus on the error types that have occurred.
- **Trusting automated checks alone.** They cannot judge meaning.
- **No record of errors.** You will repeat them.
