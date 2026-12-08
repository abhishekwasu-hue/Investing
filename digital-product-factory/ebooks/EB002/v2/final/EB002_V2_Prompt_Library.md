# EB002 V2 Prompt Library (extracted from the book)

Every prompt was copied from the book. None has been run against a live AI service. Record your own test results. Before pasting any prompt, follow its input-safety line.

## Prompt 1 (source: ch04-weekly-operating-routine.md)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
My sellable hours this week: [number]. Reserve to keep: 30%.
Open items (paste list with deadline, estimated hours, and value):
[paste]
1. Rank items by deadline and value. Show the ranking.
2. Select items that fit within the sellable hours after the reserve.
3. List items that do not fit and suggest a new date for each, based only on the deadlines given.
Do not estimate hours that are not in the list; write "NO ESTIMATE" instead.
```

Status: UNTESTED.

## Prompt 2 (source: ch05-offer-and-delivery-systems.md)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Template structure (use these headings in this order): [paste headings].
Client intake answers (use only these): [paste].
Write the draft for each heading in under the word limit shown. Where an intake answer is missing for a heading, write "INPUT NEEDED: [what is missing]" instead of inventing content.
Do not add services, prices or dates that are not in the intake.
```

Status: UNTESTED.

## Prompt 3 (source: ch06-quality-control-for-solo-work.md)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Checklist (answer each item YES, NO or UNKNOWN, with the line or section that supports your answer):
[paste checklist]
Source documents: [paste]
Draft: [paste]
Rules: Do not correct the draft. Do not mark YES unless you can quote supporting text from the source documents. Use UNKNOWN when the source does not answer the question.
```

Status: UNTESTED.

## Prompt 4 (source: ch07-money-for-a-solo-operator.md)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Here is my cash-flow table for two months (below). For each month, explain in plain language the three largest movements, using only the figures given. Do not recalculate tax. Do not recommend any financial product.
[paste table]
Mark any statement you cannot match to the input above as NOT IN INPUT.
```

Status: UNTESTED.

## Prompt 5 (source: ch08-client-communication-at-scale.md)

```
Client name: [name]. Their message: [paste].
Status note facts (use only these): [paste done / in progress / waiting / next date].
Write a reply under 120 words. Include the status note as a short list. If the client asks for anything not in the status facts, write "OWNER TO ANSWER: [question]" instead.
Use synthetic or redacted data only: remove names, contact details and account numbers first.
Mark any statement you cannot match to the input above as NOT IN INPUT.
```

Status: UNTESTED.

## Prompt 6 (source: ch10-admin-records-and-continuity.md)

```
Rough notes on how I do [task]: [paste].
Write a manual section with headings: Purpose, Steps (numbered), Checks, Common problems, Who to contact.
Do not add steps not in my notes. Put anything unclear in a list titled "To confirm".
Do not include any password, account number or personal identifier; replace each with [REMOVED].
Use synthetic or redacted data only: remove names, contact details and account numbers first.
```

Status: UNTESTED.

## Prompt 7 (source: ch11-when-to-add-people-or-tools.md)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
My bottleneck: [describe]. Work volume per month: [number]. Average hours per unit: [number]. My hourly floor: [amount].
Options: [list options with cost per month and expected hours saved per month].
For each option, calculate: net hours saved, cost per hour saved, and whether it meets my floor after checking time. Show the arithmetic. Do not assume any saving that I have not given.
```

Status: UNTESTED.

## Prompt 8 (source: ch12-the-twelve-month-review.md)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Here are my quarterly measures for the year (table below). For each measure, state the trend in one sentence, using only the numbers given. Then list which measures fell below the thresholds I have set: [paste thresholds]. Do not recommend a decision; list the facts for my review.
[paste table]
Mark any statement you cannot match to the input above as NOT IN INPUT.
```

Status: UNTESTED.

## Prompt 9 (source: ch13-why-reserve-hours-matter.md)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
My sellable hours this week: [number]. Planned share: [percentage]. Open projects: [number]. Project cap: [number].
Work list (one line each: item, hours estimated, deadline): [paste].
Return a table with columns: planned hours, reserve hours, open projects against the cap, and a YES or NO for each of these two tests: planned hours at or below the planned share, open projects at or below the cap.
Show the arithmetic. If an estimate is missing, write NO ESTIMATE instead of guessing.
```

Status: UNTESTED.

## Prompt 10 (source: ch14-pricing-from-floor-to-quote.md)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
My floor rate per hour: [amount]. Parts of the package and recorded hours: [paste list]. Direct costs: [amount]. Margin I chose: [percentage].
Return a table with columns: part, hours, cost at the floor rate, then lines for subtotal, direct costs, floor price and quoted price.
Show the arithmetic for each line. Do not change my hours or add parts. If any input is missing, write NO INPUT and stop.
```

Status: UNTESTED.

## Prompt 11 (source: ch15-measuring-your-own-time.md)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Ledger rows (date, category, hours): [paste rows].
Return a table with one row per category and columns: total hours, share of all hours as a percentage with one decimal.
Show the arithmetic for the total row. Do not interpret causes. If a row has no hours or category, list it under NOT USED instead of guessing.
```

Status: UNTESTED.

## Prompt 12 (source: ch16-intake-briefs-and-scope-change.md)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Confirmed scope (deliverables, exclusions, revision rounds): [paste].
Client request: [paste].
Return one label: INSIDE, GOODWILL CANDIDATE or CHANGE, then one sentence quoting the scope line that supports the label.
If the scope does not answer the question, return UNCLEAR and list the missing information. Do not draft a reply to the client.
```

Status: UNTESTED.

## Prompt 13 (source: ch17-roles-prompts-and-testing.md)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Source text: [paste]. Task: summarise in under 150 words as bullets.
Quote the source line that supports each bullet. If a point is not in the source, leave it out.
```

Status: UNTESTED.

## Prompt 14 (source: ch17-roles-prompts-and-testing.md)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Client brief: [paste]. Return a table with columns: question, why it matters, answered in brief (YES or NO).
List only questions the brief does not answer. Do not invent answers or assume scope.
```

Status: UNTESTED.

## Prompt 15 (source: ch17-roles-prompts-and-testing.md)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
My notes from a client call: [paste]. Return three lists with these labels: Decisions, Actions with owner and date, Open questions.
Use only the notes. If a date or owner is missing, write MISSING. Keep each item under 20 words.
```

Status: UNTESTED.

## Prompt 16 (source: ch17-roles-prompts-and-testing.md)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Proposal text: [paste]. Checklist: deliverables with counts, exclusions, revision rounds, price, start condition, deadline.
Return a table with each checklist item, YES or NO, and the supporting line. Quote the line exactly. Do not rewrite the proposal. If an item is missing from the proposal, write NO.
```

Status: UNTESTED.

## Prompt 17 (source: ch17-roles-prompts-and-testing.md)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Draft: [paste]. Source facts: [paste]. List every statement in the draft that has no support in the source facts.
Return a numbered list and quote each statement. Do not fix or reword. If every statement is supported, write NONE FOUND.
```

Status: UNTESTED.

## Prompt 18 (source: ch17-roles-prompts-and-testing.md)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Error log rows (date, deliverable, what went wrong, root cause): [paste].
Return a table that counts rows per root cause, sorted from highest to lowest count. Show the counts only; do not suggest fixes. Do not guess a root cause: if a row has none, write MISSING.
```

Status: UNTESTED.

## Prompt 19 (source: ch17-roles-prompts-and-testing.md)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
A rough note on how I do [task]: [paste]. Return a numbered list of steps using only the note, then a list titled To confirm for anything unclear.
Keep it under 200 words. Do not add steps.
```

Status: UNTESTED.

## Prompt 20 (source: ch17-roles-prompts-and-testing.md)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Weekly review answers: [paste]. Return exactly four lines: what finished, what did not and the cause, hours of unplanned work, one change for next week.
Use only my answers; if one is missing, write NOT ANSWERED.
```

Status: UNTESTED.

## Prompt 21 (source: ch17-roles-prompts-and-testing.md)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Two versions of a document: [paste version 1] and [paste version 2]. Return a table with columns: section, what changed, effect on price, dates or deliverables.
Quote the changed text. If nothing changed in a section, leave the section out.
```

Status: UNTESTED.

## Prompt 22 (source: ch17-roles-prompts-and-testing.md)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
A client message: [paste]. List the questions asked as a numbered list, then mark each as INSIDE SCOPE, CHANGE or OWNER TO ANSWER using this scope: [paste].
Do not draft a reply. If the scope does not decide a question, mark it OWNER TO ANSWER.
```

Status: UNTESTED.

## Prompt 23 (source: ch18-how-much-to-check.md)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Error log rows (deliverable, what went wrong, where caught): [paste].
Return a checklist of yes-or-no questions, one per distinct error type, in a numbered list under 15 words each.
Base every question on a row; quote the row number. Do not add questions that no row supports.
```

Status: UNTESTED.

## Prompt 24 (source: ch19-cash-buffers-and-uneven-income.md)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Cash table, 12 months with opening cash, cash received, costs and closing cash: [paste].
Return a list of months where cash received was below costs, the lowest closing balance with its month, and months of cover at that point.
Show the arithmetic. Do not forecast and do not recommend products. Mark any figure you cannot match to the table as NOT IN INPUT.
```

Status: UNTESTED.

## Prompt 25 (source: ch20-client-lifecycle-playbooks.md)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Client first name: [placeholder only]. Onboarding checklist and dates: [paste]. My standard terms (summary): [paste].
Write a plain email under 150 words that lists the next three steps as bullets with dates. Use only the checklist and terms provided.
If a date or term is missing, write INPUT NEEDED and do not guess. Do not add promises.
```

Status: UNTESTED.

## Prompt 26 (source: ch21-four-solo-businesses.md)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
My inputs: working weeks [number], sellable hours per week [number], yearly target [amount], planned share [percentage].
Return a table with rows: billable hours per year, required rate per billable hour, plannable hours per week. Show the arithmetic for each row.
If an input is missing, write INPUT NEEDED and do not estimate. Do not comment on whether the target is realistic.
```

Status: UNTESTED.

## Prompt 27 (source: ch22-contractors-tools-and-exit-plans.md)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Criteria and weights (sum 100): [paste]. Scores from 1 to 5 for each tool: [paste].
Return a table with weighted totals per tool and the rank. Show the arithmetic for each total.
Then repeat the table with this alternative set of weights: [paste]. Report whether the rank changed. Do not add criteria or change scores.
```

Status: UNTESTED.
