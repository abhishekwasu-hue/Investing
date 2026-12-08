# EB008 V2 Prompt Library (extracted from the book)

Every prompt was copied from the book. None has been run against a live AI service. Record your own test results. Before pasting any prompt, follow its input-safety line.

## Prompt 1 (source: ch02-time-audit.md)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
From this time log (date, start, end, category), calculate the total minutes per category, the total logged minutes, and each category's share of the total (show arithmetic). List any day where logged time is under six hours, and any category with no entries. Do not judge whether the shares are acceptable. Log: [paste]
```

Status: UNTESTED.

## Prompt 2 (source: ch03-the-capture-system.md)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Here is my capture list (one item per line, unsorted). Group the items into: Calls or messages, Writing, Admin, Research, Ideas, Unclear. Keep each item's original wording. Do not delete or merge any item; if two items look duplicated, list them together under "Possible duplicate" with both wording. List: [paste]
Mark any statement you cannot match to the input above as NOT IN INPUT.
```

Status: UNTESTED.

## Prompt 3 (source: ch04-triage-and-priorities.md)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Brief: [describe the task in two sentences]. Facts you may use (only these): [paste]. Output: [format, length]. After the output, list any statement that needs checking before I use it, and the reason. Do not add facts not in the list.
```

Status: UNTESTED.

## Prompt 4 (source: ch05-focus-and-interruptions.md)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Here are my questions for this batch (numbered). For each, give a short answer, state how sure you are (High, Medium, Low) and why, and say what source would confirm it. Do not invent sources. Questions: [paste]
Return the answer as short labelled sections, in plain text.
```

Status: UNTESTED.

## Prompt 5 (source: ch06-delegating-to-ai-with-checks.md)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Draft [describe output] using only the facts below. After the draft, list every factual statement, numbered, and mark each as FROM FACTS (with the fact number) or NOT IN FACTS. Do not add any source reference. Facts: [paste]
```

Status: UNTESTED.

## Prompt 6 (source: ch07-knowledge-and-reference.md)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Answer the question below using only the notes provided. Quote the sentence from the notes that supports each point, with the note title and date. If the notes do not answer the question, write "NOT IN NOTES". Question: [paste]. Notes: [paste with titles and dates]
Return the answer as short labelled sections, in plain text.
```

Status: UNTESTED.

## Prompt 7 (source: ch08-writing-and-thinking-with-tools.md)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Here is my draft (below). Do not rewrite it. List up to ten sentences that are unclear, with the sentence number and a one-line reason for each. Separately, list every factual claim, numbered, with a note if it has no source in the text. Draft: [paste]
Mark any statement you cannot match to the input above as NOT IN INPUT.
```

Status: UNTESTED.

## Prompt 8 (source: ch09-learning-and-skills.md)

```
I am learning [topic] to achieve this goal: [goal]. Give me one practice exercise at a time. After I answer, tell me whether my answer is correct and why, referring to the method I state. Do not give the answer before I try. If you are unsure about a fact, say so and name the official source to check.
Use synthetic or redacted data only: remove names, contact details and account numbers first.
Return the answer as short labelled sections, in plain text.
```

Status: UNTESTED.

## Prompt 9 (source: ch10-the-monthly-review-and-the-90-day-system.md)

```
From the two time audits below (categories and hours for each), produce a table: category, first audit share, second audit share, change in percentage points (show arithmetic). Name the category with the largest change. Do not suggest a cause. Audits: [paste]
Use synthetic or redacted data only: remove names, contact details and account numbers first.
```

Status: UNTESTED.

## Prompt 10 (source: ch11-weekly-planning-with-a-capacity-budget.md)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Check the arithmetic of this weekly capacity plan. Scheduled hours: [number]. Fixed items with hours: [list]. Buffer percentage: [number]. Tasks with estimates and my estimate ratio: [list]. Return a table of plannable hours, each task's corrected hours, the running total and a commit or defer label. Show every calculation, and mark any number you cannot reproduce from my input as NOT IN INPUT. Do not add tasks or change my order.
```

Status: UNTESTED.

## Prompt 11 (source: ch12-prioritisation-frameworks-with-worked-scoring.md)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Here are my tasks with scores for value, urgency, risk and effort, and the weights I chose: [list]. Check my scores for inconsistency only. Return a table of tasks whose scores seem to conflict with each other or with my one-line reasons, and say why in one sentence each. Do not re-score any task, do not change my weights, and mark any claim you cannot match to my input as NOT IN INPUT.
```

Status: UNTESTED.

## Prompt 12 (source: ch13-meetings-agendas-minutes-and-follow-up.md)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Turn these meeting notes into minutes with five headings: Decisions, Actions, Open questions, Next meeting, Source. Each action must have an owner and a due date from the notes; if either is missing, write MISSING and do not guess it. Do not add any fact, name or number that is not in the notes, and mark any line you cannot match to the notes as NOT IN NOTES. Notes: [paste]
```

Status: UNTESTED.

## Prompt 13 (source: ch14-inbox-email-and-document-triage.md)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Summarise the document below in at most 120 words as a list of: what it asks of me, any date, any amount, any deadline. Quote the exact words from the document for each date and amount. If something is not stated in the document, write NOT IN DOCUMENT. Do not infer, calculate or advise. Document: [paste]
```

Status: UNTESTED.

## Prompt 14 (source: ch15-the-decision-journal.md)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Here are my decision journal entries that are due for review, with the expected result, stated confidence and actual result: [paste]. Return a table with columns: entry, hit or miss, my stated confidence. Then list any entry whose expected result is not checkable as written, with one sentence on why. Do not judge my decisions, do not infer causes, and mark any figure you cannot match to my input as NOT IN INPUT.
```

Status: UNTESTED.

## Prompt 15 (source: ch16-research-and-reading-with-verification.md)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
I am researching this question: [question]. I will use the answer for: [use]. List 10 search terms and 5 questions I should answer, in a table with the columns: term or question, why it matters. Do not state any fact, figure, quotation or source. If you are unsure whether a term is the standard one, mark it as CHECK and say what kind of source would confirm it.
```

Status: UNTESTED.

## Prompt 16 (source: ch17-delegation-and-handover-templates.md)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Turn these rough notes into a numbered procedure with the six headings: Name and purpose, Trigger, Steps, Checks, If something is unusual, Last updated. Use only the steps in my notes, keep my wording where possible, and mark any step you add or reorder as ADDED or REORDERED so that I can check it. Do not invent tools, names or deadlines; if a detail is missing, write MISSING. Notes: [paste]
```

Status: UNTESTED.

## Prompt 17 (source: ch18-focus-time-budgeting.md)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Here are my logged minutes per category and my target shares: [paste]. Return a table with columns: category, logged minutes, share of total, target minutes, change in minutes. Show every calculation, round shares to one decimal place, and check that the shares add to 100 percent. Do not suggest targets and do not comment on whether they are suitable. Mark any number you cannot reproduce as NOT IN INPUT.
```

Status: UNTESTED.

## Prompt 18 (source: ch19-review-rituals-and-a-scorecard.md)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
From my weekly review notes below, return a list with three headings: Done, Carried over (with the reason I wrote), Decisions needed. Use only my wording. Do not add tasks, reasons or judgements, and mark any line you cannot match to my notes as NOT IN NOTES. Notes: [paste]
```

Status: UNTESTED.

## Prompt 19 (source: ch20-prompt-recipes-and-safe-data-rules.md)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Write an email of at most 120 words to [recipient role] about [purpose]. Use only these facts: [list of facts]. Return the subject line and the body as two labelled parts. Do not add any fact, date or promise that is not in the list, and mark any sentence that goes beyond the list as NOT IN FACTS.
```

Status: UNTESTED.

## Prompt 20 (source: ch20-prompt-recipes-and-safe-data-rules.md)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Draft a meeting agenda for a meeting of [number] minutes with this purpose: [purpose]. Items to cover: [list]. Return a table with the columns: item, minutes, who leads. The minutes must add up to at most [number]; show the sum. Do not add items, and mark any item you cannot match to my list as NOT IN LIST.
```

Status: UNTESTED.

## Prompt 21 (source: ch20-prompt-recipes-and-safe-data-rules.md)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
From the message thread below, return a table with the columns: commitment, who made it, date mentioned, exact quote. Include only commitments and dates that appear in the text. If a person or a date is not stated, write NOT STATED. Do not guess and do not infer. Thread: [paste]
```

Status: UNTESTED.

## Prompt 22 (source: ch20-prompt-recipes-and-safe-data-rules.md)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Compare text A and text B below. Return a table with the columns: location, text A wording, text B wording, kind of change (wording, number, date, added, removed). Quote both versions exactly. Do not comment on which text is preferable. If the texts are identical in a section, omit it. Text A: [paste] Text B: [paste]
```

Status: UNTESTED.

## Prompt 23 (source: ch20-prompt-recipes-and-safe-data-rules.md)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Turn this transcript of my own voice note into capture lines for my inbox: one verb-first line per task, one line per question, one line per idea. Keep my wording where possible. Return a list under the headings Tasks, Questions, Ideas. Do not add tasks I did not mention, and mark anything unclear as UNCLEAR with the sentence it came from. Transcript: [paste]
```

Status: UNTESTED.

## Prompt 24 (source: ch20-prompt-recipes-and-safe-data-rules.md)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
I will talk to a possible client about [topic]. Draft 12 open questions in a numbered list, grouped under: situation, problem, constraints, decision. Do not state any fact about the client or the market, and mark any question that assumes such a fact as ASSUMES FACT. After the list, name two questions that might feel intrusive and say why.
```

Status: UNTESTED.

## Prompt 25 (source: ch20-prompt-recipes-and-safe-data-rules.md)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Convert the procedure below into a checklist of at most 12 items, each starting with a verb. Keep the order. Return the checklist as a list, then list any step you merged or split. Do not add a step that is not in the procedure; mark any step you believe is missing as POSSIBLY MISSING, without adding it. Procedure: [paste]
```

Status: UNTESTED.

## Prompt 26 (source: ch20-prompt-recipes-and-safe-data-rules.md)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Rewrite the text below in plain language at a reading level suitable for a general adult audience. Keep every number, date and name exactly as written. After the rewrite, return a list of every number and date in the original and in the rewrite, side by side, in a table. Do not add or remove any claim. Text: [paste]
```

Status: UNTESTED.

## Prompt 27 (source: ch20-prompt-recipes-and-safe-data-rules.md)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Explain the spreadsheet formula below step by step, in a numbered list. Then give a small table of three example inputs and the result you expect for each. Say which spreadsheet program your explanation assumes. Do not claim that the formula works until I have tested it, and mark any step you are unsure about as UNSURE. Formula: [paste]
```

Status: UNTESTED.

## Prompt 28 (source: ch20-prompt-recipes-and-safe-data-rules.md)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Read my plan below. List up to 8 weaknesses or missing information, in a table with the columns: weakness, which part of the plan, what I would need to check. Label every line as OPINION. Do not state any fact about my market or customers, and do not rewrite the plan. Plan: [paste]
```

Status: UNTESTED.

## Prompt 29 (source: ch21-four-fictional-founders-worked-through.md)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Here are my two audits, with categories and minutes for each: [paste]. Return a table with the columns: category, first audit minutes, second audit minutes, change in minutes, change in hours. Show the arithmetic and check that each audit's column adds to its stated total. Do not give a reason for any change, and mark any figure you cannot reproduce as NOT IN INPUT.
```

Status: UNTESTED.
