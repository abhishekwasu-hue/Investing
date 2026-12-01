# EB002 V2 Prompt Library (extracted from the book)

Every prompt was copied from the book. None has been run against a live AI service in this environment. Record your own test results. Before pasting any prompt, follow its input-safety line.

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

Status: UNTESTED in this environment.

## Prompt 2 (source: ch05-offer-and-delivery-systems.md)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Template structure (use these headings in this order): [paste headings].
Client intake answers (use only these): [paste].
Write the draft for each heading in under the word limit shown. Where an intake answer is missing for a heading, write "INPUT NEEDED: [what is missing]" instead of inventing content.
Do not add services, prices or dates that are not in the intake.
```

Status: UNTESTED in this environment.

## Prompt 3 (source: ch06-quality-control-for-solo-work.md)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Checklist (answer each item YES, NO or UNKNOWN, with the line or section that supports your answer):
[paste checklist]
Source documents: [paste]
Draft: [paste]
Rules: Do not correct the draft. Do not mark YES unless you can quote supporting text from the source documents. Use UNKNOWN when the source does not answer the question.
```

Status: UNTESTED in this environment.

## Prompt 4 (source: ch07-money-for-a-solo-operator.md)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Here is my cash-flow table for two months (below). For each month, explain in plain language the three largest movements, using only the figures given. Do not recalculate tax. Do not recommend any financial product.
[paste table]
Mark any statement you cannot match to the input above as NOT IN INPUT.
```

Status: UNTESTED in this environment.

## Prompt 5 (source: ch08-client-communication-at-scale.md)

```
Client name: [name]. Their message: [paste].
Status note facts (use only these): [paste done / in progress / waiting / next date].
Write a reply under 120 words. Include the status note as a short list. If the client asks for anything not in the status facts, write "OWNER TO ANSWER: [question]" instead.
Use synthetic or redacted data only: remove names, contact details and account numbers first.
Mark any statement you cannot match to the input above as NOT IN INPUT.
```

Status: UNTESTED in this environment.

## Prompt 6 (source: ch10-admin-records-and-continuity.md)

```
Rough notes on how I do [task]: [paste].
Write a manual section with headings: Purpose, Steps (numbered), Checks, Common problems, Who to contact.
Do not add steps not in my notes. Put anything unclear in a list titled "To confirm".
Do not include any password, account number or personal identifier; replace each with [REMOVED].
Use synthetic or redacted data only: remove names, contact details and account numbers first.
```

Status: UNTESTED in this environment.

## Prompt 7 (source: ch11-when-to-add-people-or-tools.md)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
My bottleneck: [describe]. Work volume per month: [number]. Average hours per unit: [number]. My hourly floor: [amount].
Options: [list options with cost per month and expected hours saved per month].
For each option, calculate: net hours saved, cost per hour saved, and whether it meets my floor after checking time. Show the arithmetic. Do not assume any saving that I have not given.
```

Status: UNTESTED in this environment.

## Prompt 8 (source: ch12-the-twelve-month-review.md)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Here are my quarterly measures for the year (table below). For each measure, state the trend in one sentence, using only the numbers given. Then list which measures fell below the thresholds I have set: [paste thresholds]. Do not recommend a decision; list the facts for my review.
[paste table]
Mark any statement you cannot match to the input above as NOT IN INPUT.
```

Status: UNTESTED in this environment.
