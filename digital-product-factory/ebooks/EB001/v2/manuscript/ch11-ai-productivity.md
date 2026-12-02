# Chapter 11: AI Productivity

Productivity with AI is not about working faster on everything. It is about removing the small, repeated frictions that eat your day: writing the same email three times, rereading long documents, turning meeting notes into tasks, and preparing for the same weekly meeting from scratch. Personal productivity for entrepreneurs is covered in the companion title *The Entrepreneur's Working Day with AI*; this chapter focuses on the business tasks that many owners share.

## Choose three friction points

Pick the three tasks that cost you the most time each week and that have a clear end result. Examples: writing weekly team updates, preparing supplier comparisons, and summarising long industry news. Ignore everything else for now.

## Prompt: Meeting notes to actions

**Prompt (untested in this environment):**

```
Meeting notes (raw): [paste].
Produce:
1. Decisions made (one line each, quoting the note).
2. Action items in a table: Task, Owner (as written in the notes; write "NOT STATED" if missing), Due date (write "NOT STATED" if missing).
3. Open questions.
Do not add any decision or owner that is not in the notes.
```

**Check:** owners and dates must come from the notes. If the notes are unclear, the output should say so; that is a useful signal to improve how meetings are recorded.

## Prompt: Summarise a long document with page references

**Prompt (untested in this environment):**

```
Summarise the document below for a decision. Give five bullet points. After each bullet, add the section heading or page number where the point appears. If a point is not supported by the text, do not include it.
Document: [paste].
Mark any statement you cannot match to the input above as NOT IN INPUT.
```

## Prompt: Weekly update for the team

**Prompt (untested in this environment):**

```
This week's facts (use only these): [paste bullet list of completed work, sales, issues].
Write a team update under 200 words with three headings: Done, Next week, Need help with.
Use a neutral, concise tone. Do not add thanks or praise unless it appears in the facts.
```

## Build a personal AI routine

- **Daily (10 minutes):** review AI-drafted messages you flagged yesterday.
- **Weekly (30 minutes):** update your business facts sheet with any changes.
- **Monthly (60 minutes):** review your prompt library; remove prompts that did not work.

Limit the number of tools you use. Two good tools used consistently beat six used sporadically.

## Tool features to check, not assume

Many productivity tools now include summarising or task extraction inside email, documents and meeting software. Before you rely on one, check on the vendor's own help page: what data it processes, whether it stores transcripts, and whether the feature is included in your plan. This book does not list current feature availability for specific products, because it was not verified for this edition.

## Measuring productivity

Record for each friction point: time per task before the change (from a one-week timer) and after (from the same timer for one week), plus the number of corrections you had to make. Time saved minus correction time is the real gain.

## Hypothetical example

*A hypothetical marketing consultant used the weekly-update prompt. Writing time fell from about 40 minutes to 20 minutes, but he noticed that the tool added phrases of praise that were not in his facts. He added the rule "do not add praise unless in the facts", and the corrections fell to nearly zero in the following week. The figures are hypothetical.*

## Decision framework: what to delegate to a tool

Not every task suits a tool. Score each candidate task on four questions. A task that answers "yes" to the first two and "no" to the last two is a good candidate.

| Question | Good answer for delegation |
|---|---|
| Does the task repeat at least weekly? | Yes |
| Can I write the inputs and the output format in a few lines? | Yes |
| Would a mistake be cheap to catch before it reaches anyone? | Yes |
| Does the task need judgement about a person or a relationship? | No |

Keep a task on your own list when a mistake would reach a customer uncorrected, when the inputs are confidential, or when the task is short enough that writing the prompt would take longer than doing it.

## Measuring net time saved

Time saved is not the time the tool spends. Use this calculation for each delegated task, with timings from your own log over two weeks:

**Net saving per week = (time before − time after) × tasks per week − time spent checking × tasks per week**

Example (hypothetical): a weekly update took 40 minutes before and 20 minutes after, and checking takes 5 minutes. Net saving = (40 − 20 − 5) = 15 minutes per update. For one update a week, that is 15 minutes a week. For five updates, it is 75 minutes a week. If the checking time is larger than the drafting saving, the delegation loses time, however fast the tool is.

## Checklist

- [ ] Three friction points are named, with a baseline time.
- [ ] Each prompt has a rule against adding information not in the source.
- [ ] Routine reviews are in my calendar.
- [ ] Time saved is measured net of correction time.

## Common mistakes

- **Using many tools at once**, so no habit forms.
- **Forgetting to check summaries** against the original.
- **Counting drafting time as saved** when review time has grown.
