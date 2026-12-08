# About this edition

This book is a catalogue of 100 business workflows. Each workflow is a short, repeatable recipe: when to use it, the steps, the human check, one measure, and a prompt you can adapt.

It is organised by business function so you can go straight to the area that matters. Parts V and VI add what you need to run the recipes safely: choosing and sequencing workflows, testing, measuring time saved, data hygiene, failure modes, maintenance, writing your own cards, chaining workflows, and exercises with answer keys. It does not repeat the general method of EB001; it assumes you have that basis, or that you can judge the examples for yourself.

**How to use it.** Pick one workflow from the chapter that matches your work. Run it on three real examples, check every output, record the time taken, and only then add it to your routine. Do not run several workflows at the same time.

**About this edition.** The text was written with the help of AI and has not been reviewed by a lawyer, accountant or other licensed professional. The prompts have not been run against live AI tools. Examples, names and figures are invented.

## How to read the colour system

::: {.objectives}
::: {.box-title}
Learning objectives
:::

Gold: what you will be able to do by the end of the chapter.
:::

::: {.takeaway}
::: {.box-title}
Key takeaways
:::

Green: the points to keep, and practical examples.
:::

::: {.prompt}
::: {.box-title}
Prompt
:::

Purple: copy-ready AI prompts. Each is marked untested unless a test record is given.
:::

::: {.warning}
::: {.box-title}
Warning
:::

Red: risks, warnings and common mistakes.
:::

## Testing status of this edition

Prompts in this edition have **not** been run against live AI services. Each is marked untested. Record your own results in a simple table: prompt, tool, date, result, corrections made.

# Copyright and disclaimer

Copyright © 2026. All rights reserved. No part of this publication may be reproduced for resale. Personal use of the templates in this book is permitted. Author: Sharayu Gaigole.

This book provides general educational guidance. It was written with the help of AI and has not been reviewed by a lawyer, accountant or other licensed professional. It is not legal, tax, accounting, financial or employment advice. Workflows touching money, employment, customer data or legal documents require the human review and professional advice described in each workflow.


::: {.part-royal}
# Chapter 1: Admin and Office Workflows

::: {.chapter-tag}
PART I · CHAPTER 1
:::

::: {.objectives}
::: {.box-title}
Learning objectives
:::

- Run ten admin workflows with a named human check.
- Use the policy text as the only source for replies.
- Measure minutes saved against a baseline.
:::


Administrative work is repetitive, easy to delay and easy to get slightly wrong. The workflows in this chapter reduce the effort of inbox handling, filing, scheduling and document preparation. Every one ends with a human check, because administrative errors often reach a client, a supplier or a tax file before anyone notices.

## 1. Inbox triage into five folders


**When:** the inbox holds more than fifty unsorted messages at the start of the day.

**Steps:** 1) Paste the subject lines and first two lines of each message (remove personal details). 2) Assign each message to one of five folders: Action today, Reply this week, Waiting on others, Reference, Ignore. 3) Review the Action today folder yourself before opening anything else.

**Check:** no message from a customer or supplier is placed in Ignore without you reading it.

**Measure:** minutes from opening the inbox to the first completed action.


::: {.prompt}
::: {.box-title}
Copy-ready prompt — untested in this environment
:::

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Sort these email subject lines and first lines into five folders: Action today, Reply this week, Waiting on others, Reference, Ignore. Return a table with columns: Item number, Folder, Reason in under 10 words. If unsure, choose Action today and say why. Items: [paste]
Mark any statement you cannot match to the input above as NOT IN INPUT.
```
:::


## 2. Policy-based reply from a source note


**When:** a customer asks a question that a written policy answers.

**Steps:** 1) Paste the policy paragraph only. 2) Ask for a reply that uses only that paragraph. 3) Send after confirming the policy is current.

**Check:** every fact in the reply appears in the pasted policy; the policy date is checked.

**Measure:** minutes per reply, and the number of follow-up questions from the same customer.


::: {.prompt}
::: {.box-title}
Copy-ready prompt — untested in this environment
:::

```
Use only the policy text below. Write a reply to the customer question in under 100 words. If the policy does not answer the question, reply with "NOT COVERED: [question]" instead. Policy: [paste] Question: [paste]
Use synthetic or redacted data only: remove names, contact details and account numbers first.
Mark any statement you cannot match to the input above as NOT IN INPUT.
```
:::


## 3. Week calendar summary


**When:** every Monday before the first meeting.

**Steps:** 1) Export the calendar events for the week as plain text (title, start, end, location). 2) Ask for a day-by-day summary and a list of clashes. 3) Confirm each clash manually before moving anything.

**Check:** the total meeting hours match the export.

**Measure:** minutes spent on weekly planning, before and after.


::: {.prompt}
::: {.box-title}
Copy-ready prompt — untested in this environment
:::

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Here are my calendar events for the week (plain text below). List: 1) day-by-day summary, 2) overlapping events, 3) total hours in meetings per day. Show arithmetic for totals. Events: [paste]
```
:::


## 4. Meeting agenda from an open-issues list


**When:** a recurring meeting needs a fixed agenda.

**Steps:** 1) Paste the open issues with owner and age. 2) Ask for an agenda with time boxes that sum to the meeting length. 3) Edit the order yourself based on priority.

**Check:** time boxes sum to the meeting length; every open issue is on the agenda or marked deferred.

**Measure:** number of open issues older than 30 days.


::: {.prompt}
::: {.box-title}
Copy-ready prompt — untested in this environment
:::

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Create a 45-minute meeting agenda from these open issues (owner and age given). Time boxes must total 45 minutes. Include every issue, either on the agenda or in a "Deferred" list with a reason. Issues: [paste]
Mark any statement you cannot match to the input above as NOT IN INPUT.
```
:::


## 5. Receipt list to reimbursement table


**When:** an employee or owner has a folder of receipts to submit.

**Steps:** 1) Type each receipt's date, supplier, amount and purpose from the image. 2) Ask for a table with totals. 3) Check each total against the receipts.

**Check:** the sum equals the total you calculate yourself; any receipt without a purpose is flagged. This workflow does not decide whether an expense is deductible.

**Measure:** minutes per month spent on reimbursements.


::: {.prompt}
::: {.box-title}
Copy-ready prompt — untested in this environment
:::

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
From the receipt list below, create a table: Date, Supplier, Amount, Purpose, Missing info. Add a total row with the arithmetic shown. Do not judge whether any expense is allowed. Receipts: [paste]
Mark any statement you cannot match to the input above as NOT IN INPUT.
```
:::


## 6. Contract clause finder with a legal flag


**When:** you need to locate clauses on payment, termination or liability in a contract you have been given.

**Steps:** 1) Paste the contract text. 2) Ask for the clause numbers and short quotes for each topic. 3) Pass every located clause to a qualified professional before relying on it.

**Check:** every quote appears word-for-word in the contract. Output is a finding list, not advice.

**Measure:** minutes to locate clauses before a lawyer review.


::: {.prompt}
::: {.box-title}
Copy-ready prompt — untested in this environment
:::

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
In the contract text below, find clauses about: payment terms, termination, liability limits, and governing law. For each: clause number, a verbatim quote of up to 40 words, and the words "FOR PROFESSIONAL REVIEW". Do not interpret or advise. Contract: [paste]
```
:::


## 7. Job description from a role brief


**When:** you are recruiting for a defined role.

**Steps:** 1) Write the role brief in five bullets: purpose, main tasks, required skills, location and hours, and pay range (if set). 2) Ask for a draft description with those facts only. 3) Remove any requirement you cannot justify from the work.

**Check:** no requirement is added that is not in the brief; the pay range matches your approved figure.

**Measure:** days from brief to published advert.


::: {.prompt}
::: {.box-title}
Copy-ready prompt — untested in this environment
:::

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Write a job description from this brief only: [paste five bullets]. Sections: Purpose, Responsibilities, Essential skills, Desirable skills, Working arrangement. Do not add requirements not in the brief. Use inclusive language and plain English.
```
:::


## 8. File naming check


**When:** a shared folder has inconsistent file names.

**Steps:** 1) Paste the file names. 2) Ask for a list of files that break your convention, with a suggested name. 3) Rename files yourself after checking the suggestions.

**Check:** no file is renamed without checking its content; duplicates are listed, not deleted.

**Measure:** number of files that do not match the convention per month.


::: {.prompt}
::: {.box-title}
Copy-ready prompt — untested in this environment
:::

```
Our convention: YYYY-MM-DD_Client_Document-type_vN. Check each file name below. Return only the names that break the convention, with a suggested corrected name, and a note on any duplicate. Do not change anything. Names: [paste]
Use synthetic or redacted data only: remove names, contact details and account numbers first.
```
:::


## 9. Recurring checklist generator


**When:** a task repeats monthly and is often forgotten.

**Steps:** 1) Describe the task in your own words. 2) Ask for a checklist with an owner and a due day. 3) Keep the checklist in the place where you already work.

**Check:** every step is one you actually perform; the list matches your real process, not a generic one.

**Measure:** number of late monthly tasks per quarter.


::: {.prompt}
::: {.box-title}
Copy-ready prompt — untested in this environment
:::

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Create a monthly checklist for this task: [describe]. Each line: step, owner, due day of the month. Keep to the steps I described; list anything unclear under "To confirm".
Mark any statement you cannot match to the input above as NOT IN INPUT.
```
:::


## 10. Weekly admin digest


**When:** you receive many forwarded updates and need one summary.

**Steps:** 1) Paste the forwarded items (remove personal data). 2) Ask for a digest of decisions needed, deadlines and information only. 3) Act on each decision item yourself.

**Check:** each digest line quotes or references its source item.

**Measure:** minutes spent reading forwarded items per week.


::: {.prompt}
::: {.box-title}
Copy-ready prompt — untested in this environment
:::

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
From the items below, produce a digest with three sections: Decisions needed, Deadlines (with dates as written), For information. Each line must reference the item number. Items: [paste]
Mark any statement you cannot match to the input above as NOT IN INPUT.
```
:::

::: {.endmatter}
::: {.takeaway}
::: {.box-title}
Key takeaways
:::

- Every admin workflow ends with a check by a named person.
- A reply may quote only the policy text supplied.
- Contracts and tax questions are passed to a professional, never answered by a tool.
:::

::: {.assignment}
::: {.box-title}
Practical assignment
:::

Choose three admin workflows, run each on synthetic input, and record the time and the errors found by the check step.
:::
:::
:::


::: {.part-royal}
# Chapter 2: Sales Workflows

::: {.chapter-tag}
PART I · CHAPTER 2
:::

::: {.objectives}
::: {.box-title}
Learning objectives
:::

- Apply sales workflows that keep the seller in the decision.
- Quote evidence for every qualifying score.
- Keep every promise to the approved terms.
:::


Sales work combines routine tasks (summaries, follow-ups, quotes) with judgement (which lead to pursue, what to offer). These workflows handle the routine parts and keep the judgement with the seller. None of them guarantees a result; each is measured against your own conversion and response times.

## 11. Lead scoring from a fixed rubric


**When:** enquiries arrive faster than you can qualify them.

**Steps:** 1) Write a rubric with four criteria, each scored 0–2 (for example: budget stated, deadline stated, need matches your offer, decision-maker identified). 2) Paste the enquiry text. 3) Review every lead scored 5 or more yourself before replying.

**Check:** each score cites the words in the enquiry that justify it; missing information scores 0, not an estimate.

**Measure:** share of scored leads that become quotes, compared with the previous month.


::: {.prompt}
::: {.box-title}
Copy-ready prompt — untested in this environment
:::

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Score this enquiry on four criteria from the rubric below (0, 1 or 2 each). For each score, quote the words from the enquiry that justify it. If there is no evidence, score 0 and write "no evidence". Rubric: [paste]. Enquiry: [paste]
```
:::


## 12. Proposal first draft from a scope template


**When:** a quote is requested for a service you deliver regularly.

**Steps:** 1) Fill the scope template with the client's inputs. 2) Ask for a first-draft proposal using only the template and the inputs. 3) Check price, dates and exclusions against your standard terms.

**Check:** the price and dates are copied from your approved figures, not generated.

**Measure:** minutes from enquiry to sent proposal.


::: {.prompt}
::: {.box-title}
Copy-ready prompt — untested in this environment
:::

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Write a proposal from the scope template and client inputs below. Use only these. Keep the headings: Background, Scope, Exclusions, Timeline, Price (as given), Next step. If a field is missing, write "TO CONFIRM". Template: [paste] Inputs: [paste]
```
:::


## 13. Objection notes from call notes


**When:** you have notes from several sales calls and want to see recurring objections.

**Steps:** 1) Paste the notes with the call date and outcome. 2) Ask for objections grouped by theme, each with the number of calls that raised it. 3) Count two calls yourself to confirm the method.

**Check:** every count matches the notes; themes raised once are not presented as patterns.

**Measure:** number of calls where the top objection was answered in the proposal.


::: {.prompt}
::: {.box-title}
Copy-ready prompt — untested in this environment
:::

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
From the call notes below, group objections by theme. For each theme: the number of calls that raised it, and one short verbatim phrase. Do not create themes from single mentions unless marked "single mention". Notes: [paste]
Mark any statement you cannot match to the input above as NOT IN INPUT.
Return the answer as short labelled sections, in plain text.
```
:::


## 14. Call summary and next steps


**When:** immediately after a sales call.

**Steps:** 1) Paste your rough notes. 2) Ask for a summary with agreed next steps and dates. 3) Correct any detail before saving to the customer record.

**Check:** every next step is one that was actually agreed; dates are as spoken.

**Measure:** share of calls with a recorded next step within 24 hours.


::: {.prompt}
::: {.box-title}
Copy-ready prompt — untested in this environment
:::

```
Summarise this call in five lines: context, customer need, agreed points, open questions, next steps with owners and dates. Only include what is in my notes. Notes: [paste]
Use synthetic or redacted data only: remove names, contact details and account numbers first.
Mark any statement you cannot match to the input above as NOT IN INPUT.
```
:::


## 15. Quote variant comparison


**When:** you want to show two or three options at different scope levels.

**Steps:** 1) Enter each option's scope items and price in a table. 2) Ask for a comparison table in plain language. 3) Check that the differences in the table match your price list.

**Check:** prices and differences are computed from your table; the total of each option is shown with arithmetic.

**Measure:** share of quotes accepted by option.


::: {.prompt}
::: {.box-title}
Copy-ready prompt — untested in this environment
:::

```
Compare these three quote options. Table: option name, included items, excluded items, total price (show the sum of items). Do not recommend an option. Options: [paste]
Use synthetic or redacted data only: remove names, contact details and account numbers first.
```
:::


## 16. Win and loss reason coding


**When:** you have closed deals and want to know why you win or lose.

**Steps:** 1) Paste closing notes for each deal. 2) Ask for a single primary reason from a fixed list you define. 3) Review the coding of every lost deal yourself.

**Check:** each code is supported by a quote from the notes; "unknown" is allowed.

**Measure:** share of losses coded to your most common reason, month by month.


::: {.prompt}
::: {.box-title}
Copy-ready prompt — untested in this environment
:::

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Code each deal's outcome reason using only this list: price, timing, fit, competitor, no response, other, unknown. For each, quote the note text that supports the code. Deals: [paste]
```
:::


## 17. Re-engagement message for dormant leads


**When:** leads have not replied for ninety days.

**Steps:** 1) Select leads by a fixed rule. 2) Ask for a short message that refers to their original enquiry. 3) Send only after checking that the lead has not opted out.

**Check:** no message references a detail that is not in the original enquiry; opt-outs are excluded.

**Measure:** reply rate from the re-engagement list.


::: {.prompt}
::: {.box-title}
Copy-ready prompt — untested in this environment
:::

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Write a re-engagement message under 70 words for this lead. Refer only to the original enquiry text below. Do not offer a discount or any term not listed. Enquiry: [paste]
Mark any statement you cannot match to the input above as NOT IN INPUT.
```
:::


## 18. Pitch in three lengths


**When:** you need a short, medium and long version of the same offer.

**Steps:** 1) Paste your approved offer facts. 2) Ask for a 15-second, 60-second and 3-minute version. 3) Say each version aloud once and remove anything you would not say.

**Check:** every claim matches the approved facts; no unverified result appears.

**Measure:** number of follow-up questions that ask for information already in the pitch.


::: {.prompt}
::: {.box-title}
Copy-ready prompt — untested in this environment
:::

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Using only the approved facts below, write three pitches: 15 seconds, 60 seconds, 3 minutes. No claims beyond these facts. Facts: [paste]
Mark any statement you cannot match to the input above as NOT IN INPUT.
Return the answer as short labelled sections, in plain text.
```
:::


## 19. Lead list tidy-up


**When:** your contact list has duplicates and mixed formats.

**Steps:** 1) Export the list. 2) Ask for duplicate pairs and a standard format for names, phones and emails. 3) Merge records yourself.

**Check:** no record is deleted by the tool; all changes are listed for review.

**Measure:** number of duplicate records per 100 contacts.


::: {.prompt}
::: {.box-title}
Copy-ready prompt — untested in this environment
:::

```
Review this contact list (CSV). List possible duplicates as pairs of row numbers with the reason. Propose standard formats for names, phone numbers and emails. Change nothing. List: [paste]
Use synthetic or redacted data only: remove names, contact details and account numbers first.
Mark any statement you cannot match to the input above as NOT IN INPUT.
```
:::


## 20. Case-study outline from a project record


**When:** you want to write a case study from a completed project.

**Steps:** 1) Paste the project record with the client's approval noted. 2) Ask for an outline with placeholders where results are missing. 3) Fill results only from measured data and written client approval.

**Check:** no result or quote appears without a source in the record; missing results stay as placeholders.

**Measure:** number of case studies published with client approval on file.


::: {.prompt}
::: {.box-title}
Copy-ready prompt — untested in this environment
:::

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Create a case-study outline from this project record: Challenge, Approach, Work done, Results, Client quote. For Results and Client quote, write "PLACEHOLDER: [what is needed]" unless the record contains the figure or quote. Record: [paste]
Return the answer as short labelled sections, in plain text.
```
:::

::: {.endmatter}
::: {.takeaway}
::: {.box-title}
Key takeaways
:::

- Qualification scores need quoted evidence; missing evidence scores zero.
- Proposals take prices and dates only from the approved sheet.
- Win and loss coding needs a quote from the notes.
:::

::: {.assignment}
::: {.box-title}
Practical assignment
:::

Run the lead-scoring workflow on ten synthetic enquiries and check every score against its quoted evidence.
:::
:::
:::


*This is a sample. The full edition contains all chapters, references and the glossary.*