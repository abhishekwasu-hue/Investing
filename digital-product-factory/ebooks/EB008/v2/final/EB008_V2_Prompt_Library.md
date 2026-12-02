# EB008 V2 Prompt Library (extracted from the book)

Every prompt was copied from the book. None has been run against a live AI service in this environment. Record your own test results. Before pasting any prompt, follow its input-safety line.

## Prompt 1 (source: ch02-time-audit.md)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
From this time log (date, start, end, category), calculate the total minutes per category, the total logged minutes, and each category's share of the total (show arithmetic). List any day where logged time is under six hours, and any category with no entries. Do not judge whether the shares are acceptable. Log: [paste]
```

Status: UNTESTED in this environment.

## Prompt 2 (source: ch03-the-capture-system.md)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Here is my capture list (one item per line, unsorted). Group the items into: Calls or messages, Writing, Admin, Research, Ideas, Unclear. Keep each item's original wording. Do not delete or merge any item; if two items look duplicated, list them together under "Possible duplicate" with both wording. List: [paste]
Mark any statement you cannot match to the input above as NOT IN INPUT.
```

Status: UNTESTED in this environment.

## Prompt 3 (source: ch04-triage-and-priorities.md)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Brief: [describe the task in two sentences]. Facts you may use (only these): [paste]. Output: [format, length]. After the output, list any statement that needs checking before I use it, and the reason. Do not add facts not in the list.
```

Status: UNTESTED in this environment.

## Prompt 4 (source: ch05-focus-and-interruptions.md)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Here are my questions for this batch (numbered). For each, give a short answer, state how sure you are (High, Medium, Low) and why, and say what source would confirm it. Do not invent sources. Questions: [paste]
Return the answer as short labelled sections, in plain text.
```

Status: UNTESTED in this environment.

## Prompt 5 (source: ch06-delegating-to-ai-with-checks.md)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Draft [describe output] using only the facts below. After the draft, list every factual statement, numbered, and mark each as FROM FACTS (with the fact number) or NOT IN FACTS. Do not add any source reference. Facts: [paste]
```

Status: UNTESTED in this environment.

## Prompt 6 (source: ch07-knowledge-and-reference.md)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Answer the question below using only the notes provided. Quote the sentence from the notes that supports each point, with the note title and date. If the notes do not answer the question, write "NOT IN NOTES". Question: [paste]. Notes: [paste with titles and dates]
Return the answer as short labelled sections, in plain text.
```

Status: UNTESTED in this environment.

## Prompt 7 (source: ch08-writing-and-thinking-with-tools.md)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Here is my draft (below). Do not rewrite it. List up to ten sentences that are unclear, with the sentence number and a one-line reason for each. Separately, list every factual claim, numbered, with a note if it has no source in the text. Draft: [paste]
Mark any statement you cannot match to the input above as NOT IN INPUT.
```

Status: UNTESTED in this environment.

## Prompt 8 (source: ch09-learning-and-skills.md)

```
I am learning [topic] to achieve this goal: [goal]. Give me one practice exercise at a time. After I answer, tell me whether my answer is correct and why, referring to the method I state. Do not give the answer before I try. If you are unsure about a fact, say so and name the official source to check.
Use synthetic or redacted data only: remove names, contact details and account numbers first.
Return the answer as short labelled sections, in plain text.
```

Status: UNTESTED in this environment.

## Prompt 9 (source: ch10-the-monthly-review-and-the-90-day-system.md)

```
From the two time audits below (categories and hours for each), produce a table: category, first audit share, second audit share, change in percentage points (show arithmetic). Name the category with the largest change. Do not suggest a cause. Audits: [paste]
Use synthetic or redacted data only: remove names, contact details and account numbers first.
```

Status: UNTESTED in this environment.

## Prompt 10 (source: ch11-email-and-messages.md)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Using the template and the facts below, write a reply under 120 words to the message. Use only the facts given; leave [PLACEHOLDER] for anything missing. Do not add commitments, prices or dates not in the facts. Template: [paste] Facts: [paste] Message: [paste]
```

Status: UNTESTED in this environment.

## Prompt 11 (source: ch14-making-better-decisions.md)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
I am deciding the question below. List three options I have not mentioned, then list the five strongest reasons my preferred option could fail. Do not recommend a choice and do not state facts about laws, taxes or markets; mark any such point as TO VERIFY. Question: [paste] My preferred option: [paste] Options I already have: [paste]
```

Status: UNTESTED in this environment.

## Prompt 12 (source: ch18-admin-and-money-routines.md)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Draft a polite payment reminder under 100 words for the invoice details below. Use only the facts given. Do not threaten legal action or add fees not stated. Invoice number: [placeholder] Amount: [placeholder] Due date: [placeholder] Days overdue: [placeholder]
```

Status: UNTESTED in this environment.
