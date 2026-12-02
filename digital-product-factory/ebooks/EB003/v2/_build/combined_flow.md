# About this edition

This book is a catalogue of 100 business workflows. Each workflow is a short, repeatable recipe: when to use it, the steps, the human check, one measure, and a prompt you can adapt.

It is organised by business function so you can go straight to the area that matters. It does not repeat the general method of *Using AI in Your Small Business* (how to choose and use AI in a small business); it assumes you have that basis, or that you can judge the examples for yourself.

**How to use it.** Pick one workflow from the chapter that matches your work. Run it on three real examples, check every output, record the time taken, and only then add it to your routine. Do not run several workflows at the same time.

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

Prompts in this edition have **not** been run against live AI services. Each is marked untested. Record your own results as you test them: the prompt, the date, the tool, the result and any corrections are enough.

# Copyright and disclaimer

Copyright © 2026 Sharayu Gaigole. All rights reserved. No part of this publication may be reproduced for resale. Personal use of the templates in this book is permitted.

This book provides general educational guidance. Workflows touching money, employment, customer data or legal documents require the human review and professional advice described in each workflow.

*Author: Sharayu Gaigole.*


# Chapter 1: Admin and Office Workflows

::: {.part-royal}
::: {.chapter-open}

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

:::

Administrative work is repetitive, easy to delay and easy to get slightly wrong. The workflows in this chapter reduce the effort of inbox handling, filing, scheduling and document preparation. Every one ends with a human check, because an administrative error can reach a client, a supplier or a tax file before anyone notices it.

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


# Chapter 2: Sales Workflows

::: {.part-royal}
::: {.chapter-open}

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


# Chapter 3: Marketing Workflows

::: {.part-emerald}
::: {.chapter-open}

::: {.chapter-tag}
PART II · CHAPTER 3
:::

::: {.objectives}
::: {.box-title}
Learning objectives
:::

- Produce marketing drafts from supplied facts only.
- Flag any claim that is not in the facts.
- Review every draft before publication.
:::

:::

Marketing workflows create many drafts from few facts. The risk is volume without accuracy: claims drift, statistics appear that no one verified, and tone becomes generic. Each workflow below uses only the facts you supply and ends with a review that checks claims against those facts. Strategy and channel planning are covered in *Small Business Marketing with AI*.

## 21. Blog outline from a keyword brief


**When:** you have a keyword list and need a structure for an article.

**Steps:** 1) Paste the keyword list and your three key points. 2) Ask for an outline with headings and the points under each. 3) Remove any heading that does not answer a question your customers ask.

**Check:** every heading maps to one of your supplied points or a question you have collected from customers.

**Measure:** hours from brief to a published draft.


::: {.prompt}
::: {.box-title}
Copy-ready prompt — untested in this environment
:::

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Create an article outline using these keywords and key points only: Keywords: [paste]. Key points: [paste]. Give 5–7 headings with two sub-points each. Do not add facts. Mark any heading that has no supplied point as "NEEDS POINT".
```
:::


## 22. Product description from a specification sheet


**When:** you add a product and the description is missing or copied.

**Steps:** 1) Paste the specification sheet. 2) Ask for a description of 60–90 words in plain language. 3) Check each number against the sheet.

**Check:** every number and material name appears in the sheet exactly.

**Measure:** number of product pages with a complete description.


::: {.prompt}
::: {.box-title}
Copy-ready prompt — untested in this environment
:::

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Write a product description of 60–90 words from this specification sheet only. Use plain language. Every number must appear exactly as in the sheet. No superlatives. Sheet: [paste]
Mark any statement you cannot match to the input above as NOT IN INPUT.
```
:::


## 23. Social posts from one update


**When:** you have one news item and need posts for three channels.

**Steps:** 1) Paste the update. 2) Ask for one post per channel with the length limit. 3) Choose one post and edit it for your voice.

**Check:** all facts match the update; no date or offer is added.

**Measure:** posts published per week and the time per post.


::: {.prompt}
::: {.box-title}
Copy-ready prompt — untested in this environment
:::

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
From this update, write three posts: a 280-character post, a 120-word post, and a single-sentence caption. Use only facts in the update. Update: [paste]
Mark any statement you cannot match to the input above as NOT IN INPUT.
Return the answer as short labelled sections, in plain text.
```
:::


## 24. Newsletter draft from an update list


**When:** you send a monthly newsletter from a list of updates.

**Steps:** 1) Paste the updates with dates. 2) Ask for a draft with sections in the order you choose. 3) Check every date against your calendar.

**Check:** every item in the draft appears in the list; dates are copied exactly.

**Measure:** newsletter open rate and click rate, from your email tool, against the previous three issues.


::: {.prompt}
::: {.box-title}
Copy-ready prompt — untested in this environment
:::

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Draft a newsletter with these sections in order: Opening (2 sentences), Updates (one paragraph per item), Next date. Use only the items below with their dates. Items: [paste]
Mark any statement you cannot match to the input above as NOT IN INPUT.
```
:::


## 25. Ad copy variants within limits


**When:** you test ad headlines and descriptions.

**Steps:** 1) Give the character limits and the offer facts. 2) Ask for five headline and five description variants. 3) Check each variant's length with a counter before use.

**Check:** no variant makes a claim outside the offer facts; length limits are met.

**Measure:** click-through rate per variant, once the platform has enough impressions.


::: {.prompt}
::: {.box-title}
Copy-ready prompt — untested in this environment
:::

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Write 5 headlines (max 30 characters each) and 5 descriptions (max 90 characters each) for this offer. Use only these facts: [paste]. Count the characters for each line and show the count.
Mark any statement you cannot match to the input above as NOT IN INPUT.
```
:::


## 26. Keyword relevance check


**When:** you have a keyword list from a tool and need to remove irrelevant terms.

**Steps:** 1) Paste the keywords and a short description of what you sell. 2) Ask for each keyword marked relevant, unclear or irrelevant, with a reason. 3) Decide yourself on the unclear ones.

**Check:** no search volume or cost figure is added by the tool unless it came from your export.

**Measure:** share of keywords kept after review.


::: {.prompt}
::: {.box-title}
Copy-ready prompt — untested in this environment
:::

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
I sell: [one-sentence description]. For each keyword below, mark RELEVANT, UNCLEAR or IRRELEVANT, with a one-line reason. Do not add search volumes or costs. Keywords: [paste]
```
:::


## 27. Image alt text


**When:** you publish images that need descriptive alternative text.

**Steps:** 1) Describe each image in one line yourself. 2) Ask for alt text of up to 125 characters based on that description. 3) Confirm the alt text against the image.

**Check:** alt text describes what is visible in the image and does not add content.

**Measure:** share of images with alt text, checked in your content list.


::: {.prompt}
::: {.box-title}
Copy-ready prompt — untested in this environment
:::

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Write alt text of up to 125 characters for each image description below. Describe only what the description states. Do not add interpretation. Descriptions: [paste]
Return the answer as short labelled sections, in plain text.
```
:::


## 28. Landing page section rewrite


**When:** a page section is unclear or too long.

**Steps:** 1) Paste the section. 2) Ask for a version half the length with the same facts. 3) Compare the two and keep the facts in both.

**Check:** the list of facts in the original matches the list in the rewrite.

**Measure:** bounce rate on the page before and after, over the same period.


::: {.prompt}
::: {.box-title}
Copy-ready prompt — untested in this environment
:::

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Rewrite this section to half its length. List the facts in the original first, then write the rewrite using every listed fact and no new facts. Section: [paste]
Mark any statement you cannot match to the input above as NOT IN INPUT.
```
:::


## 29. Review response drafts


**When:** customers leave reviews that need a reply.

**Steps:** 1) Paste the review. 2) Ask for a reply under 80 words that thanks, addresses any concern with a stated policy, and offers an offline channel for complaints. 3) Post after your check.

**Check:** no reply admits fault or offers compensation unless your policy states it; complaints are escalated (see *Using AI in Your Small Business*, Chapter 8).

**Measure:** response time to reviews and the number of repeat complaints.


::: {.prompt}
::: {.box-title}
Copy-ready prompt — untested in this environment
:::

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Write a reply to this review in under 80 words. Thank the reviewer. If a concern is raised, refer to this policy only: [paste policy or NONE]. Do not admit fault or offer compensation unless the policy says so. Review: [paste]
Mark any statement you cannot match to the input above as NOT IN INPUT.
```
:::


## 30. Campaign results summary


**When:** a campaign ends and you need a one-page summary.

**Steps:** 1) Paste the campaign figures exported from the platform (spend, impressions, clicks, enquiries). 2) Ask for a summary with the arithmetic shown for each rate. 3) Check each rate yourself.

**Check:** all rates are recalculated from the supplied numbers; any missing figure is marked missing.

**Measure:** cost per enquiry, calculated from your figures.


::: {.prompt}
::: {.box-title}
Copy-ready prompt — untested in this environment
:::

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
From these campaign figures, produce: cost per click, click-through rate, cost per enquiry (show arithmetic). If a figure is missing, write "MISSING". Do not compare with any benchmark. Figures: [paste]
Return the answer as short labelled sections, in plain text.
```
:::

::: {.endmatter}
::: {.takeaway}
::: {.box-title}
Key takeaways
:::

- Drafts use only the facts supplied; anything else is marked MISSING.
- Campaign rates are recalculated from supplied figures.
- Alt text describes only what is visible.
:::

::: {.assignment}
::: {.box-title}
Practical assignment
:::

Create three drafts from one synthetic fact sheet, then list every claim and mark its source.
:::
:::
:::


# Chapter 4: Customer Service Workflows

::: {.part-emerald}
::: {.chapter-open}

::: {.chapter-tag}
PART II · CHAPTER 4
:::

::: {.objectives}
::: {.box-title}
Learning objectives
:::

- Answer routine customer questions from approved answers.
- Escalate anything outside the approved answers.
- Summarise cases for managers with quoted facts.
:::

:::

Customer service workflows deal directly with people who are often waiting or unhappy. Accuracy and tone matter more here than speed alone. Each workflow uses fixed policy facts, and sends anything outside those facts to a person. The broader service model is in *Using AI in Your Small Business*, Chapter 8; the workflows here are specific tasks.

## 31. FAQ from ticket themes


**When:** a month's tickets show repeated questions.

**Steps:** 1) Paste the anonymised ticket summaries. 2) Ask for the top questions grouped by theme with counts. 3) Write approved answers yourself before publishing.

**Check:** counts are recounted by you for two themes; no answer is published without owner approval.

**Measure:** tickets per month on the top three themes after the FAQ is published.


::: {.prompt}
::: {.box-title}
Copy-ready prompt — untested in this environment
:::

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
From these anonymised ticket summaries, group the questions by theme and give the count for each. Count only what is listed. Do not write answers. Tickets: [paste]
Mark any statement you cannot match to the input above as NOT IN INPUT.
Return the answer as short labelled sections, in plain text.
```
:::


## 32. Order status reply from tracking facts


**When:** a customer asks where their order is.

**Steps:** 1) Paste the order status fields (status, carrier, last update, expected date as recorded). 2) Ask for a reply that states only those fields. 3) Send.

**Check:** the expected date is quoted as recorded, not estimated; if no date is recorded, the reply says so.

**Measure:** share of status enquiries answered without a human handoff.


::: {.prompt}
::: {.box-title}
Copy-ready prompt — untested in this environment
:::

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Write a reply under 80 words using only these order fields: [paste]. If expected date is blank, say it is not yet confirmed. Do not estimate any date.
```
:::


## 33. Return request triage


**When:** return requests arrive with varying detail.

**Steps:** 1) Paste the request and the return policy. 2) Ask for a category: eligible, not eligible, or needs review, with the policy line used. 3) Process "needs review" yourself.

**Check:** every category cites a policy line; no eligibility decision is made without the policy text.

**Measure:** share of requests resolved on first contact.


::: {.prompt}
::: {.box-title}
Copy-ready prompt — untested in this environment
:::

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Policy: [paste]. Request: [paste]. Classify as ELIGIBLE, NOT ELIGIBLE or NEEDS REVIEW. Cite the policy line you used. If the policy does not cover the case, choose NEEDS REVIEW.
Mark any statement you cannot match to the input above as NOT IN INPUT.
```
:::


## 34. Complaint acknowledgement


**When:** a complaint arrives and you need a same-day acknowledgement.

**Steps:** 1) Paste the complaint. 2) Ask for an acknowledgement under 70 words that confirms receipt and gives a response time. 3) Send, then handle the complaint personally.

**Check:** the response time matches your published standard; no outcome is promised.

**Measure:** share of complaints acknowledged within your standard time.


::: {.prompt}
::: {.box-title}
Copy-ready prompt — untested in this environment
:::

```
Write a complaint acknowledgement under 70 words. Confirm receipt, name our response standard of [time], and say a team member will contact them. Do not promise any outcome. Complaint: [paste]
Use synthetic or redacted data only: remove names, contact details and account numbers first.
Mark any statement you cannot match to the input above as NOT IN INPUT.
```
:::


## 35. Chat handoff summary


**When:** a chat moves from an automated answer to a human agent.

**Steps:** 1) Paste the chat transcript. 2) Ask for a handoff note: issue, what the customer has tried, what they want, anything they were promised. 3) Agent reads the note before replying.

**Check:** the note contains no fact that is not in the transcript; quotes are used for promises.

**Measure:** number of times the customer repeats information after handoff.


::: {.prompt}
::: {.box-title}
Copy-ready prompt — untested in this environment
:::

```
Create a handoff note from this transcript with four lines: Issue, Tried so far, Customer wants, Promises made (quote the exact words). Add nothing not in the transcript. Transcript: [paste]
Use synthetic or redacted data only: remove names, contact details and account numbers first.
```
:::


## 36. Survey comment coding


**When:** you collect free-text feedback after service.

**Steps:** 1) Paste the comments (anonymised). 2) Ask for a code from your fixed list for each comment, with a quote. 3) Recount the top code yourself.

**Check:** each code has a supporting quote; comments with no code are marked "uncoded".

**Measure:** share of negative comments coded to the top theme, month by month.


::: {.prompt}
::: {.box-title}
Copy-ready prompt — untested in this environment
:::

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Code each comment with one code from this list only: delivery, product, price, staff, website, other, uncoded. Give the comment number and the phrase that supports the code. Comments: [paste]
Mark any statement you cannot match to the input above as NOT IN INPUT.
```
:::


## 37. Refund policy explainer


**When:** customers ask how refunds work and the policy is long.

**Steps:** 1) Paste the refund policy. 2) Ask for a plain-language explanation with the conditions listed as bullets. 3) Check the explanation against the policy clause by clause.

**Check:** every condition in the explanation appears in the policy; no added exceptions.

**Measure:** refund-related contacts per month.


::: {.prompt}
::: {.box-title}
Copy-ready prompt — untested in this environment
:::

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Explain this refund policy in plain English in under 150 words. List each condition as a bullet. Add no conditions that are not written in the policy. Policy: [paste]
Mark any statement you cannot match to the input above as NOT IN INPUT.
```
:::


## 38. Appointment rescheduling message


**When:** an appointment must move.

**Steps:** 1) Paste the original and proposed times from your calendar. 2) Ask for a message that gives both times and asks the customer to confirm. 3) Send and update the calendar only after confirmation.

**Check:** times and time zone are copied exactly from the calendar.

**Measure:** share of reschedules confirmed within 24 hours.


::: {.prompt}
::: {.box-title}
Copy-ready prompt — untested in this environment
:::

```
Write a rescheduling message under 60 words. Original time: [paste exactly]. Proposed time: [paste exactly, with time zone]. Ask the customer to reply to confirm. Do not confirm the change yourself.
Use synthetic or redacted data only: remove names, contact details and account numbers first.
Mark any statement you cannot match to the input above as NOT IN INPUT.
```
:::


## 39. Escalation summary for a manager


**When:** a case must go to a manager.

**Steps:** 1) Paste the case thread. 2) Ask for a five-line summary: what happened, what was asked, what was offered, the risk level, the next step. 3) Manager reads the thread for any quote they rely on.

**Check:** dates and amounts are copied from the thread; risk level is labelled as a suggestion.

**Measure:** time from escalation to manager response.


::: {.prompt}
::: {.box-title}
Copy-ready prompt — untested in this environment
:::

```
Summarise this case in five lines: what happened (dates and facts only), what the customer asked for, what we offered, a suggested risk level (low, medium, high) with one reason, and the next step. Thread: [paste]
Use synthetic or redacted data only: remove names, contact details and account numbers first.
Mark any statement you cannot match to the input above as NOT IN INPUT.
```
:::


## 40. Post-purchase guide


**When:** customers often ask how to use a product after buying.

**Steps:** 1) Paste the product manual sections you have. 2) Ask for a one-page guide with numbered steps. 3) Test each step yourself with the product.

**Check:** every step is tested with the actual product; safety warnings from the manual appear unchanged.

**Measure:** support contacts on the top three usage questions after the guide is published.


::: {.prompt}
::: {.box-title}
Copy-ready prompt — untested in this environment
:::

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Create a one-page setup guide with numbered steps from these manual sections only. Keep every safety warning exactly as written. Mark any step that is missing from the manual as "NOT IN MANUAL". Sections: [paste]
```
:::

::: {.endmatter}
::: {.takeaway}
::: {.box-title}
Key takeaways
:::

- No approved answer means escalation, not invention.
- Refund and eligibility decisions follow the written policy and go to a person.
- Quote the customer's own words for any claim about them.
:::

::: {.assignment}
::: {.box-title}
Practical assignment
:::

Write five approved answers from a synthetic policy. Test ten synthetic messages and record which ones escalated and why.
:::
:::
:::


# Chapter 5: Finance Workflows

::: {.part-emerald}
::: {.chapter-open}

::: {.chapter-tag}
PART II · CHAPTER 5
:::

::: {.objectives}
::: {.box-title}
Learning objectives
:::

- Match invoices to purchase orders line by line.
- Recalculate every total and difference.
- Keep payment approvals with a person.
:::

:::

These workflows support money work: matching documents, drafting reminders, explaining movements and checking arithmetic. They do not decide tax treatment, payroll, credit or investment. Every output that affects a payment or a filing goes to a person, and anything that needs professional judgement is marked for review by a qualified accountant or adviser. *Small Business Bookkeeping with AI* covers bookkeeping in depth; *Using AI in Your Small Business*, Chapter 9 covers general finance.

## 41. Invoice-to-purchase-order match


**When:** supplier invoices must be checked against purchase orders before payment.

**Steps:** 1) Paste the invoice lines and the matching purchase order lines (supplier name and bank details removed). 2) Ask for a table of matched, quantity-differs and price-differs lines. 3) Resolve every difference with the supplier before payment.

**Check:** each difference is recalculated from the two sets of figures; no line is marked matched unless item, quantity and price agree.

**Measure:** number of invoices paid with an unresolved difference per quarter (target: zero).


::: {.prompt}
::: {.box-title}
Copy-ready prompt — untested in this environment
:::

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Compare these invoice lines with the purchase order lines. For each item: MATCHED, QUANTITY DIFFERS or PRICE DIFFERS, with both values and the difference (show arithmetic). Invoice: [paste] Purchase order: [paste]
```
:::


## 42. Payment reminder schedule


**When:** invoices go overdue and you need a consistent reminder pattern.

**Steps:** 1) Set your reminder days (for example, 1, 7 and 14 days after due). 2) Ask for a reminder text for each stage, with the amount, invoice number and due date filled from the record. 3) Send manually in the first cycle to check results.

**Check:** amounts and dates come from your invoice record; no late fee is included unless your terms state one.

**Measure:** days from due date to payment, before and after the schedule.


::: {.prompt}
::: {.box-title}
Copy-ready prompt — untested in this environment
:::

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Write three payment reminders for invoice [number], amount [amount and currency], due [date]. Stage 1 friendly (after 1 day), Stage 2 firm (after 7 days), Stage 3 final notice (after 14 days). Under 80 words each. Do not add late fees or interest unless these terms say so: [paste or NONE].
```
:::


## 43. Expense category suggestions for a bookkeeper


**When:** a bookkeeper needs a first pass on new supplier names.

**Steps:** 1) Paste the supplier names and short descriptions. 2) Ask for a suggested category from your chart of accounts, with confidence. 3) The bookkeeper decides every category.

**Check:** only chart-of-accounts names are used; Low confidence items are reviewed.

**Measure:** number of category corrections made by the bookkeeper per month.


::: {.prompt}
::: {.box-title}
Copy-ready prompt — untested in this environment
:::

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Chart of accounts: [paste list]. For each supplier below, suggest one account from the list with High, Medium or Low confidence and a 10-word reason. Do not decide tax treatment. Suppliers: [paste]
Mark any statement you cannot match to the input above as NOT IN INPUT.
```
:::


## 44. Monthly variance explanation


**When:** actual spending differs from budget and you need a plain-language explanation.

**Steps:** 1) Paste budget and actual figures by line. 2) Ask for the three largest variances with arithmetic. 3) Add the cause from your own knowledge; the tool does not know why.

**Check:** variances are recalculated; causes are marked "OWNER TO CONFIRM" unless supplied.

**Measure:** number of lines over budget by more than your set threshold, month by month.


::: {.prompt}
::: {.box-title}
Copy-ready prompt — untested in this environment
:::

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Budget and actual by line (table below). List the three largest variances (actual minus budget) with the arithmetic. For each, write "CAUSE: OWNER TO CONFIRM". Do not speculate about causes. Table: [paste]
Mark any statement you cannot match to the input above as NOT IN INPUT.
```
:::


## 45. Cash-flow scenario table


**When:** you want to see the effect of a delayed payment or a larger cost.

**Steps:** 1) Enter current cash and expected flows. 2) Define two scenarios by changing one assumption each. 3) Check the closing cash in each scenario yourself.

**Check:** closing cash equals opening plus in minus out in every row.

**Measure:** lowest month-end cash in each scenario.


::: {.prompt}
::: {.box-title}
Copy-ready prompt — untested in this environment
:::

```
Here is my monthly cash table (below). Create two scenarios: (A) one customer pays 30 days late, (B) a cost rises by 10%. For each scenario, give closing cash for each month with arithmetic. Table: [paste]
Use synthetic or redacted data only: remove names, contact details and account numbers first.
Mark any statement you cannot match to the input above as NOT IN INPUT.
```
:::


## 46. Quote margin check


**When:** you prepare a quote and need to confirm the margin.

**Steps:** 1) Enter the quoted price and the direct costs. 2) Ask for the margin in amount and percentage. 3) Compare with your floor margin.

**Check:** the calculation is repeated by you; if the margin is below your floor, the quote goes to you for decision.

**Measure:** share of quotes below the floor margin.


::: {.prompt}
::: {.box-title}
Copy-ready prompt — untested in this environment
:::

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Quoted price: [amount]. Direct costs: [list with amounts]. Calculate total direct cost, gross margin amount, and gross margin percentage (show arithmetic). State BELOW FLOOR if the margin is under [your floor]%. Do not suggest a price.
```
:::


## 47. Payment run checklist


**When:** you pay several suppliers in one batch.

**Steps:** 1) Paste the payment list (supplier, invoice, amount). 2) Ask for a checklist of verification steps. 3) Two people verify the list against approved invoices before release.

**Check:** the checklist is completed by a person; the tool does not release payments or change bank details.

**Measure:** payment errors per batch.


::: {.prompt}
::: {.box-title}
Copy-ready prompt — untested in this environment
:::

```
From this payment list, produce a verification checklist: each invoice matched to an approved record, each amount confirmed, each bank detail confirmed by a separate channel, and a total with arithmetic. Do not approve any payment. List: [paste]
Use synthetic or redacted data only: remove names, contact details and account numbers first.
Mark any statement you cannot match to the input above as NOT IN INPUT.
```
:::


## 48. Receipt data to table


**When:** you have receipts as text and need a table for records.

**Steps:** 1) Paste the receipt text (personal and card details removed). 2) Ask for date, supplier, net amount, tax amount and total in columns. 3) Check that net plus tax equals total for every row.

**Check:** net plus tax equals total; any row that does not match is flagged.

**Measure:** rows needing correction per 100 receipts.


::: {.prompt}
::: {.box-title}
Copy-ready prompt — untested in this environment
:::

```
Extract from each receipt: date, supplier name, net amount, tax amount, total. If a field is missing, write "?". Add a column "Check" showing YES if net + tax = total, otherwise NO. Receipts: [paste]
Use synthetic or redacted data only: remove names, contact details and account numbers first.
Return the answer as short labelled sections, in plain text.
```
:::


## 49. Budget template variance


**When:** you maintain a monthly budget sheet.

**Steps:** 1) Enter budget and actuals in the template (see the worksheet in this book's package). 2) Use the formulas to calculate variance. 3) Ask for a summary only after checking the sheet totals.

**Check:** totals on the sheet match your bank statement for the period.

**Measure:** days taken to close the month's budget sheet.


::: {.prompt}
::: {.box-title}
Copy-ready prompt — untested in this environment
:::

```
From this budget sheet data, state the total budget, total actual and total variance, with arithmetic shown. Name any line where actual exceeds budget by more than 10%. Data: [paste]
Use synthetic or redacted data only: remove names, contact details and account numbers first.
Mark any statement you cannot match to the input above as NOT IN INPUT.
```
:::


## 50. Subscription audit list


**When:** you suspect unused subscriptions are being charged.

**Steps:** 1) Paste the list of recurring charges from your statement. 2) Ask for each subscription's annual cost and a column for "still used? yes/no". 3) Answer the column yourself and cancel in the vendor's own account settings.

**Check:** annual cost equals monthly cost times twelve, shown with arithmetic; cancellations are confirmed in the vendor account.

**Measure:** total annual recurring cost before and after the audit.


::: {.prompt}
::: {.box-title}
Copy-ready prompt — untested in this environment
:::

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
From these recurring charges, list each with monthly amount, annual amount (monthly times 12), and a blank column "Still used?". Add a total of annual amounts with arithmetic. Charges: [paste]
Mark any statement you cannot match to the input above as NOT IN INPUT.
```
:::

::: {.endmatter}
::: {.takeaway}
::: {.box-title}
Key takeaways
:::

- A line matches only when item, quantity and price agree.
- Payment runs are checked by a person; the tool releases nothing.
- Subscriptions are costed annually with arithmetic shown.
:::

::: {.assignment}
::: {.box-title}
Practical assignment
:::

Run the invoice-to-purchase-order match (workflow 41) on ten synthetic invoice lines and recalculate every difference by hand.
:::
:::
:::


# Chapter 6: Operations and Inventory Workflows

::: {.part-orange}
::: {.chapter-open}

::: {.chapter-tag}
PART III · CHAPTER 6
:::

::: {.objectives}
::: {.box-title}
Learning objectives
:::

- Calculate reorder points from documented lead times.
- Reconcile stock counts to the system.
- Track supplier performance from counts.
:::

:::

Operations workflows keep physical or scheduled work moving: stock counts, orders, deliveries, production plans and supplier performance. Errors here become shortages, delays and refunds. Each workflow uses records you supply, and every stock or order figure is recalculated before action. The general operations method is in *Using AI in Your Small Business*, Chapter 10.

## 51. Reorder point check


**When:** you review stock levels weekly.

**Steps:** 1) Paste item, on-hand quantity, average weekly use and supplier lead time in weeks. 2) Ask for reorder points calculated as average weekly use times lead time, plus a safety stock you set. 3) Place orders yourself.

**Check:** every reorder point is recalculated from the given values; items with missing values are listed, not estimated.

**Measure:** number of stock-outs per month.


::: {.prompt}
::: {.box-title}
Copy-ready prompt — untested in this environment
:::

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
For each item, calculate reorder point = (average weekly use × lead time in weeks) + safety stock (given). Show arithmetic. Flag items where on-hand is at or below the reorder point. Items: [paste]. Mark missing values as MISSING.
Return the answer as short labelled sections, in plain text.
```
:::


## 52. Supplier comparison table


**When:** you compare two or three quotes for the same goods.

**Steps:** 1) Enter each supplier's unit price, minimum order, delivery time and terms. 2) Ask for a table with total cost for your typical order. 3) Decide on quality, reliability and relationship yourself.

**Check:** totals are calculated from unit price times quantity; differences are shown with arithmetic.

**Measure:** total purchase cost per quarter by supplier.


::: {.prompt}
::: {.box-title}
Copy-ready prompt — untested in this environment
:::

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Compare these supplier quotes for an order of [quantity] units. For each: unit price, order total (unit price × quantity), delivery days, minimum order met (yes/no). Show arithmetic. Do not rank on quality. Quotes: [paste]
Return the answer as short labelled sections, in plain text.
```
:::


## 53. Stocktake discrepancy report


**When:** a physical count differs from the system count.

**Steps:** 1) Paste system and counted quantities. 2) Ask for the difference per item and total value at unit cost. 3) Recount any item with a difference above your threshold before adjusting.

**Check:** differences are recalculated; no adjustment is made by the tool.

**Measure:** total stock value discrepancy per count.


::: {.prompt}
::: {.box-title}
Copy-ready prompt — untested in this environment
:::

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
For each item: system quantity, counted quantity, difference (counted minus system), unit cost, value of difference (difference × unit cost). Show arithmetic and total. Flag differences above [threshold]. Data: [paste]
Return the answer as short labelled sections, in plain text.
```
:::


## 54. Production schedule from orders


**When:** orders arrive and must be sequenced for a production line.

**Steps:** 1) Paste orders with quantity, product and due date. 2) Ask for a schedule that meets due dates, with the line capacity you give. 3) Confirm capacity with the production lead before committing.

**Check:** the schedule totals per day do not exceed the stated capacity.

**Measure:** share of orders delivered on time.


::: {.prompt}
::: {.box-title}
Copy-ready prompt — untested in this environment
:::

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Schedule these orders on a line with capacity [units per day]. Keep each day within capacity. Meet each due date where possible; list any order that cannot be met with the reason. Orders: [paste]
```
:::


## 55. Delivery exceptions log


**When:** deliveries fail or arrive damaged, and the records are scattered.

**Steps:** 1) Paste the exception notes. 2) Ask for a log with date, order, exception type, and action taken. 3) Assign one owner to each open exception.

**Check:** every entry matches a source note; no cause is assigned that the note does not state.

**Measure:** exceptions per 100 deliveries, by month.


::: {.prompt}
::: {.box-title}
Copy-ready prompt — untested in this environment
:::

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Convert these delivery exception notes into a log with columns: Date, Order, Exception type (damaged, missing, late, wrong item, other), Action taken, Open or closed. Do not infer causes. Notes: [paste]
Mark any statement you cannot match to the input above as NOT IN INPUT.
```
:::


## 56. Work instruction with photo list


**When:** a process needs a visual work instruction.

**Steps:** 1) Write the steps yourself from observation. 2) Ask for the instruction in numbered form with a "photo needed" note at each step. 3) Take the photos and check each step against the real process.

**Check:** steps match the observed process; photos are taken for every step flagged.

**Measure:** number of process errors traced to unclear instructions.


::: {.prompt}
::: {.box-title}
Copy-ready prompt — untested in this environment
:::

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Turn these observed steps into a numbered work instruction. After each step, add "PHOTO: [what the photo should show]". Do not add steps. Observed steps: [paste]
Return the answer as short labelled sections, in plain text.
```
:::


## 57. Quality check sheet


**When:** a finished product needs inspection before dispatch.

**Steps:** 1) List the inspection points from your standard. 2) Ask for a sheet with pass/fail columns and a notes column. 3) Inspectors complete the sheet by hand.

**Check:** every inspection point in the standard appears on the sheet.

**Measure:** share of batches passing first inspection.


::: {.prompt}
::: {.box-title}
Copy-ready prompt — untested in this environment
:::

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Create a quality check sheet from these inspection points: [paste]. Columns: Point, Standard, Pass (tick), Fail (tick), Notes. Do not add points that are not in the list.
```
:::


## 58. Shipping address validation


**When:** addresses are entered by hand and some are incomplete.

**Steps:** 1) Paste the addresses. 2) Ask for a list of missing fields and formatting issues. 3) Confirm each flagged address with the customer before shipping.

**Check:** the tool does not correct addresses; it lists issues only.

**Measure:** returns due to address errors per month.


::: {.prompt}
::: {.box-title}
Copy-ready prompt — untested in this environment
:::

```
Check these shipping addresses for missing fields (street, city, postal code, country) and format issues. List each problem by row number. Do not correct or complete any address. Addresses: [paste]
Use synthetic or redacted data only: remove names, contact details and account numbers first.
```
:::


## 59. Returned items routing


**When:** returned items must be sorted into resale, repair or disposal.

**Steps:** 1) Paste item condition notes. 2) Ask for a routing suggestion from your three categories with the reason. 3) Staff confirm each routing after inspection.

**Check:** routing is based only on the condition note; "unclear" is allowed.

**Measure:** share of returned items resold at full price.


::: {.prompt}
::: {.box-title}
Copy-ready prompt — untested in this environment
:::

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Route each returned item to RESALE, REPAIR or DISPOSE using only the condition note. Give the reason in under 12 words. If the note is unclear, write UNCLEAR. Notes: [paste]
Mark any statement you cannot match to the input above as NOT IN INPUT.
```
:::


## 60. Supplier scorecard


**When:** you review supplier performance each quarter.

**Steps:** 1) Enter on-time deliveries and defects from your records. 2) Ask for the rates with arithmetic. 3) Discuss results with each supplier using the figures.

**Check:** rates are recalculated from the counts; suppliers with fewer than 10 deliveries are marked "small sample".

**Measure:** on-time rate and defect rate by supplier, quarter by quarter.


::: {.prompt}
::: {.box-title}
Copy-ready prompt — untested in this environment
:::

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
For each supplier: on-time rate (on-time deliveries divided by total deliveries) and defect rate (defective units divided by total units), with arithmetic. Mark "small sample" when total deliveries are under 10. Data: [paste]
Mark any statement you cannot match to the input above as NOT IN INPUT.
```
:::

::: {.endmatter}
::: {.takeaway}
::: {.box-title}
Key takeaways
:::

- Reorder points are recalculated, and missing values are listed, not estimated.
- Count differences are valued at unit cost before any adjustment.
- Small-sample supplier rates are marked as such.
:::

::: {.assignment}
::: {.box-title}
Practical assignment
:::

Calculate reorder points for five synthetic items and reconcile one synthetic count, showing the arithmetic.
:::
:::
:::


# Chapter 7: Team and HR Workflows

::: {.part-orange}
::: {.chapter-open}

::: {.chapter-tag}
PART III · CHAPTER 7
:::

::: {.objectives}
::: {.box-title}
Learning objectives
:::

- Support onboarding and handovers with written checklists.
- Keep leave and policy answers tied to the handbook.
- Keep people decisions with managers.
:::

:::

Team workflows support onboarding, training, handovers and communication. They concern people, so they are drafted for review, never automated into decisions about pay, performance or employment status. Local employment rules differ widely; take professional advice before any step that affects an employee's contract, leave or pay.

## 61. Onboarding checklist


**When:** a new team member starts.

**Steps:** 1) List your onboarding steps and owners. 2) Ask for a checklist with a day for each step. 3) Owner signs off each completed step.

**Check:** only steps from your list appear; legal or payroll forms are listed as "PROFESSIONAL REVIEW" if not provided.

**Measure:** days from start date to full access and completed training.


::: {.prompt}
::: {.box-title}
Copy-ready prompt — untested in this environment
:::

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Create an onboarding checklist for a new team member. Use only these steps: [paste]. Columns: Day, Step, Owner, Done (tick). Mark any legal or payroll step as "PROFESSIONAL REVIEW".
```
:::


## 62. Interview question bank


**When:** you recruit for a role with a defined job description.

**Steps:** 1) Paste the job description. 2) Ask for questions linked to each responsibility. 3) Remove any question about personal characteristics, age, family, health or religion.

**Check:** every question relates to a listed responsibility; no protected characteristic is asked about.

**Measure:** interview scores consistency between interviewers (agreement on the same candidate).


::: {.prompt}
::: {.box-title}
Copy-ready prompt — untested in this environment
:::

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Write six interview questions for this job description. Each question must link to one listed responsibility. Do not ask about personal characteristics, family, health, age or religion. Job description: [paste]
Mark any statement you cannot match to the input above as NOT IN INPUT.
Return the answer as short labelled sections, in plain text.
```
:::


## 63. Shift handover note


**When:** one person hands work to another at a shift change.

**Steps:** 1) Paste the shift log. 2) Ask for a handover note: open items, what was done, what needs attention first. 3) The outgoing person checks the note before leaving.

**Check:** every open item comes from the log; no item is removed without a status.

**Measure:** number of issues reported late after handover.


::: {.prompt}
::: {.box-title}
Copy-ready prompt — untested in this environment
:::

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
From this shift log, write a handover note with three sections: Done, Open (with owner and time), Attention first. Do not omit any open item. Log: [paste]
Mark any statement you cannot match to the input above as NOT IN INPUT.
```
:::


## 64. Training quiz from an SOP


**When:** staff must check understanding of a procedure.

**Steps:** 1) Paste the SOP. 2) Ask for ten questions with answers, each based on a sentence in the SOP. 3) Test two questions with a staff member before use.

**Check:** each answer quotes the SOP sentence it relies on.

**Measure:** average quiz score and the most-missed question each month.


::: {.prompt}
::: {.box-title}
Copy-ready prompt — untested in this environment
:::

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Write ten multiple-choice questions from this SOP. For each: question, four options, correct answer, and the SOP sentence (quoted) that supports it. SOP: [paste]
Mark any statement you cannot match to the input above as NOT IN INPUT.
Return the answer as short labelled sections, in plain text.
```
:::


## 65. Goal drafting for a development plan


**When:** a team member wants clear goals for the next quarter.

**Steps:** 1) Paste the agreed priorities for the role. 2) Ask for three goals in a measurable format, each with a measure and a date. 3) The manager and the team member agree the final wording.

**Check:** each goal links to an agreed priority; no performance rating is drafted.

**Measure:** share of goals completed by the due date.


::: {.prompt}
::: {.box-title}
Copy-ready prompt — untested in this environment
:::

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Draft three development goals for the next quarter from these priorities: [paste]. Each goal: statement, measure, due date. Do not write any performance rating or judgement about the person.
Mark any statement you cannot match to the input above as NOT IN INPUT.
Return the answer as short labelled sections, in plain text.
```
:::


## 66. Leave request tracker


**When:** leave requests are scattered across messages.

**Steps:** 1) Paste the requests (names and dates only). 2) Ask for a table of dates and a clash check against team coverage rules you provide. 3) Manager approves each request.

**Check:** clashes are listed for the manager; no leave is approved by the tool.

**Measure:** number of requests resolved within your standard time.


::: {.prompt}
::: {.box-title}
Copy-ready prompt — untested in this environment
:::

```
Create a table of these leave requests: name, start, end, working days (count only these working days: [list your working days]). List any date where more than [number] people are absent. Do not approve any request. Requests: [paste]
Use synthetic or redacted data only: remove names, contact details and account numbers first.
Mark any statement you cannot match to the input above as NOT IN INPUT.
```
:::


## 67. Policy question answering with citation


**When:** team members ask questions the handbook answers.

**Steps:** 1) Paste the handbook section. 2) Ask for an answer that quotes the section. 3) If the section does not answer, the answer says so and the question goes to the owner.

**Check:** every answer quotes the handbook; "NOT COVERED" is allowed.

**Measure:** repeated questions on the same policy per quarter.


::: {.prompt}
::: {.box-title}
Copy-ready prompt — untested in this environment
:::

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Answer this question using only the handbook section below. Quote the sentence you rely on. If the section does not answer it, write "NOT COVERED". Question: [paste]. Section: [paste]
Return the answer as short labelled sections, in plain text.
```
:::


## 68. Internal announcement


**When:** you need to tell the team about a change.

**Steps:** 1) Paste the change facts and the effective date. 2) Ask for an announcement under 150 words with what changes, why, and what staff must do. 3) Send after the manager's check.

**Check:** the date and any action are copied exactly from the facts.

**Measure:** number of follow-up questions on the change within a week.


::: {.prompt}
::: {.box-title}
Copy-ready prompt — untested in this environment
:::

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Write an internal announcement under 150 words. Sections: What changes, Why, Effective date, What you need to do. Use only these facts: [paste].
Mark any statement you cannot match to the input above as NOT IN INPUT.
```
:::


## 69. Recognition message


**When:** a team member achieves a result you want to recognise.

**Steps:** 1) Paste the result as you observed it. 2) Ask for a short message that names the action and the result. 3) Add one personal sentence yourself.

**Check:** the result matches the record; no praise for something not in the record.

**Measure:** number of recognition messages sent per month (a measure of practice, not of performance).


::: {.prompt}
::: {.box-title}
Copy-ready prompt — untested in this environment
:::

```
Write a recognition message under 60 words for this result. Name the action and the result exactly as recorded. Do not add any praise not supported by the record. Record: [paste]
Use synthetic or redacted data only: remove names, contact details and account numbers first.
```
:::


## 70. Skills matrix


**When:** you need to see who can cover which task.

**Steps:** 1) List tasks and team members. 2) Ask for a matrix with a level (trained, can do alone, can teach) for each cell, from your input. 3) Use the matrix to plan cover.

**Check:** cells come from your input only; blanks stay blank.

**Measure:** number of tasks with only one trained person (target: none for critical tasks).


::: {.prompt}
::: {.box-title}
Copy-ready prompt — untested in this environment
:::

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Build a skills matrix from this input: tasks in rows, people in columns, levels given as TRAINED, ALONE, TEACH, or blank. Count how many tasks have only one person at ALONE or TEACH. Input: [paste]
Mark any statement you cannot match to the input above as NOT IN INPUT.
```
:::

::: {.endmatter}
::: {.takeaway}
::: {.box-title}
Key takeaways
:::

- Onboarding and handover checklists come from your own steps only.
- Policy answers quote the handbook or say NOT COVERED.
- Tools never draft performance judgements or pay decisions.
:::

::: {.assignment}
::: {.box-title}
Practical assignment
:::

Write an onboarding checklist for one role and test a handover note using a synthetic shift log.
:::
:::
:::


# Chapter 8: Data and Reporting Workflows

::: {.part-orange}
::: {.chapter-open}

::: {.chapter-tag}
PART III · CHAPTER 8
:::

::: {.objectives}
::: {.box-title}
Learning objectives
:::

- Recalculate every total the tool reports.
- Use a locked formula structure for shared sheets.
- Describe data and metrics with owners and definitions.
:::

:::

Data work is where small errors compound: a wrong formula, a duplicated row or a mislabelled column changes every total. These workflows help you explain, clean and report data, but the numbers come from your source, and every total is recalculated before it leaves your desk.

## 71. Explain a spreadsheet formula


**When:** a colleague sends a formula you do not understand.

**Steps:** 1) Paste the formula and the names of the cells or columns. 2) Ask for a plain-language explanation with a worked example using the values you supply. 3) Test the formula on a small sample.

**Check:** the worked example is recalculated in the spreadsheet by you.

**Measure:** formula errors found in monthly reports.


::: {.prompt}
::: {.box-title}
Copy-ready prompt — untested in this environment
:::

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Explain this spreadsheet formula in plain English, step by step. Then show it working on this example row: [paste values]. Show the result and the arithmetic. Formula: [paste]
Mark any statement you cannot match to the input above as NOT IN INPUT.
Return the answer as short labelled sections, in plain text.
```
:::


## 72. Pivot summary request with checks


**When:** you need a summary table from a large data set.

**Steps:** 1) Paste the column headers and a sample of ten rows. 2) Ask for the pivot layout you need, plus a check formula that compares the grand total with the sum of the raw column. 3) Build the pivot yourself and confirm the check.

**Check:** the grand total equals the raw sum; any difference is investigated before use.

**Measure:** number of reports that needed correction after release.


::: {.prompt}
::: {.box-title}
Copy-ready prompt — untested in this environment
:::

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Describe a pivot table with rows [field], columns [field], values [sum of field]. Add a check formula that compares the grand total with the raw column total and shows the difference. Headers and sample rows: [paste]
```
:::


## 73. Dashboard narrative


**When:** a dashboard needs a short written summary for a meeting.

**Steps:** 1) Paste the metrics with their current and previous values. 2) Ask for three sentences: the largest change, the most concerning metric, and one question for the team. 3) Check each sentence against the numbers.

**Check:** every percentage change is recalculated; no cause is claimed.

**Measure:** minutes spent preparing the meeting summary.


::: {.prompt}
::: {.box-title}
Copy-ready prompt — untested in this environment
:::

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
From these metrics (current and previous), write three sentences: the largest percentage change (show arithmetic), the metric that most needs attention, and one question for the team. Do not state causes. Metrics: [paste]
Return the answer as short labelled sections, in plain text.
```
:::


## 74. Data cleaning rules


**When:** an exported data set has duplicates and inconsistent formats.

**Steps:** 1) Paste a sample of 20 rows and the target format for each column. 2) Ask for the cleaning rules as a numbered list. 3) Apply the rules to a copy of the data and review the changed rows.

**Check:** rules are applied to a copy; the original is kept.

**Measure:** rows changed per cleaning run and rows later found wrong.


::: {.prompt}
::: {.box-title}
Copy-ready prompt — untested in this environment
:::

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
From this sample and the target formats below, write numbered cleaning rules (for example: trim spaces, convert dates to YYYY-MM-DD, treat duplicate rows by rule). Do not apply the rules. Sample: [paste]. Targets: [paste]
Mark any statement you cannot match to the input above as NOT IN INPUT.
Return the answer as short labelled sections, in plain text.
```
:::


## 75. Survey result summary


**When:** a survey has closed and you need counts and percentages.

**Steps:** 1) Paste the response counts per option. 2) Ask for percentages with arithmetic, rounded to one decimal place. 3) State the response count in the same sentence.

**Check:** percentages sum to 100%, allowing for rounding; the base (number of responses) is always stated.

**Measure:** time from survey close to published summary.


::: {.prompt}
::: {.box-title}
Copy-ready prompt — untested in this environment
:::

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
From these response counts (per option, with total responses), calculate each percentage to one decimal place and show the arithmetic. State the base in each sentence. Counts: [paste]
Return the answer as short labelled sections, in plain text.
```
:::


## 76. KPI definition sheet


**When:** team members use the same metric name for different things.

**Steps:** 1) List the KPIs you report. 2) Ask for a definition sheet: name, formula, data source, owner, update frequency. 3) Owners approve their definitions.

**Check:** each formula uses only fields that exist in the named data source.

**Measure:** number of metric disputes raised in meetings.


::: {.prompt}
::: {.box-title}
Copy-ready prompt — untested in this environment
:::

```
For each KPI below, write a definition sheet entry: name, formula in words, data source, owner (write OWNER TO CONFIRM), update frequency (write TO CONFIRM). KPIs: [paste]
Use synthetic or redacted data only: remove names, contact details and account numbers first.
Mark any statement you cannot match to the input above as NOT IN INPUT.
```
:::


## 77. Data dictionary draft


**When:** a data set has no documentation.

**Steps:** 1) Paste the column names and a sample of values. 2) Ask for a draft dictionary: column, meaning (as inferred), type, example. 3) Mark each meaning as CONFIRMED or INFERRED after checking with the data owner.

**Check:** inferred meanings are labelled; no meaning is presented as confirmed.

**Measure:** number of columns with confirmed definitions.


::: {.prompt}
::: {.box-title}
Copy-ready prompt — untested in this environment
:::

```
Draft a data dictionary from these column names and sample values. For each column: name, likely meaning labelled INFERRED, data type, one example value. Do not present any meaning as confirmed. Columns and sample: [paste]
Use synthetic or redacted data only: remove names, contact details and account numbers first.
Mark any statement you cannot match to the input above as NOT IN INPUT.
```
:::


## 78. Anomaly listing for review


**When:** you want to find unusual values before a report goes out.

**Steps:** 1) Paste the values with their dates. 2) Ask for a list of values more than your threshold from the average of the list, with arithmetic. 3) Review each listed value against its source.

**Check:** the average and threshold are calculated from the list you gave; the tool flags but does not remove values.

**Measure:** anomalies found before release versus found by readers after release.


::: {.prompt}
::: {.box-title}
Copy-ready prompt — untested in this environment
:::

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Calculate the average of these values. List each value that differs from the average by more than [threshold] percent, with the date and the arithmetic. Do not remove or correct any value. Values: [paste]
Mark any statement you cannot match to the input above as NOT IN INPUT.
```
:::


## 79. One-page management report


**When:** a monthly report must fit on one page.

**Steps:** 1) Paste the approved figures with their definitions. 2) Ask for a report with headline figures, changes against last month (arithmetic shown), and three points for discussion. 3) Check every figure against the source.

**Check:** all figures come from the input; the report states the period.

**Measure:** time to produce the monthly report.


::: {.prompt}
::: {.box-title}
Copy-ready prompt — untested in this environment
:::

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Create a one-page monthly report from these approved figures. Sections: Headline figures, Change against last month (with arithmetic), Three points for discussion. Use only these figures. Figures: [paste]
Mark any statement you cannot match to the input above as NOT IN INPUT.
```
:::


## 80. Formula review


**When:** a sheet is about to be shared and you want a second check.

**Steps:** 1) Paste the key formulas and the cell labels. 2) Ask for a review listing any formula that references an empty cell, a hard-coded number or an inconsistent range. 3) Fix issues in the original yourself.

**Check:** each issue is verified in the sheet by you.

**Measure:** formula issues found in review per sheet.


::: {.prompt}
::: {.box-title}
Copy-ready prompt — untested in this environment
:::

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Review these spreadsheet formulas. List any that: reference a blank cell, contain a typed-in number, or use a range that differs from neighbouring formulas. For each, give the cell and the reason. Formulas: [paste]
Mark any statement you cannot match to the input above as NOT IN INPUT.
```
:::

::: {.endmatter}
::: {.takeaway}
::: {.box-title}
Key takeaways
:::

- Recalculate every total; tools misadd.
- Blank cells are checked before a formula is trusted.
- A KPI without a definition and an owner is not a KPI.
:::

::: {.assignment}
::: {.box-title}
Practical assignment
:::

Review a synthetic sheet's formulas, list each issue found, and fix one with a recalculated check.
:::
:::
:::


# Chapter 9: Automation and Integration Workflows

::: {.part-navy}
::: {.chapter-open}

::: {.chapter-tag}
PART IV · CHAPTER 9
:::

::: {.objectives}
::: {.box-title}
Learning objectives
:::

- Map each automation to trigger, check, action and log.
- Mark every human approval point.
- Test each automation with the standard cases.
:::

:::

Automation workflows connect a trigger, a step and a result, often across apps. The main risk is not the first run but the silent failure and the wrong recipient. Each workflow here is written as a design card: trigger, check, human approval point and log. Test each one with a normal case, a missing field, a duplicate and a case that must go to a human before switching it on (see *Using AI in Your Small Business*, Chapter 12).

## 81. Form-to-spreadsheet intake with validation


**When:** customers or staff submit information through a form.

**Steps:** 1) Trigger: new form submission. 2) Check: required fields present and values in allowed lists. 3) Action: add a row to the spreadsheet. 4) Log: a failure record when a check fails, with the form ID.

**Check:** a failed check never writes to the main sheet; it goes to an "exceptions" sheet.

**Measure:** share of submissions landing in the main sheet without manual correction.


::: {.prompt}
::: {.box-title}
Copy-ready prompt — untested in this environment
:::

```
Design an automation card for a form-to-spreadsheet intake. Fields: [list]. Required fields: [list]. Allowed values: [list]. Output sections: Trigger, Check, Action, Exception route, Log. Flag any step that writes customer data.
Use synthetic or redacted data only: remove names, contact details and account numbers first.
```
:::


## 82. Message routing by category with approval


**When:** incoming messages must reach the right person.

**Steps:** 1) Trigger: new message. 2) Classify into your fixed categories. 3) Action: draft a routing note, not a reply. 4) Human approval: owner confirms the route before it is sent.

**Check:** categories are limited to your list; any uncertain message goes to a "human triage" route.

**Measure:** share of messages routed correctly, from a monthly sample you check.


::: {.prompt}
::: {.box-title}
Copy-ready prompt — untested in this environment
:::

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Classify this message into one category from: [list]. If unsure, choose TRIAGE. Give the one-line reason. Do not write a reply. Message: [paste]
Mark any statement you cannot match to the input above as NOT IN INPUT.
```
:::


## 83. Scheduled reminders


**When:** deadlines must be remembered by a team.

**Steps:** 1) Trigger: a date from the deadline list, a set number of days before. 2) Action: send a reminder to the named owner. 3) Log: each reminder sent and whether it was acknowledged.

**Check:** the reminder text includes the deadline exactly as recorded.

**Measure:** share of deadlines met after reminders begin.


::: {.prompt}
::: {.box-title}
Copy-ready prompt — untested in this environment
:::

```
Write a reminder message under 40 words for this deadline. Use only these facts: item [name], owner [name], due date [date exactly as recorded]. Do not add urgency wording beyond the facts.
Use synthetic or redacted data only: remove names, contact details and account numbers first.
```
:::


## 84. Document generation from a template


**When:** the same document is produced for many customers.

**Steps:** 1) Trigger: a completed record. 2) Action: fill template fields from the record. 3) Human approval: a sample of documents is reviewed before a batch is sent.

**Check:** every placeholder is filled; unfilled placeholders stop the batch.

**Measure:** documents with a field error found after sending.


::: {.prompt}
::: {.box-title}
Copy-ready prompt — untested in this environment
:::

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
List the placeholders in this template and the record field each should use. Flag any placeholder with no matching field as MISSING. Do not fill any value. Template: [paste] Fields: [list]
Mark any statement you cannot match to the input above as NOT IN INPUT.
```
:::


## 85. Webhook notification triage


**When:** many system alerts arrive and most are noise.

**Steps:** 1) Trigger: an incoming alert. 2) Classify: critical, review or ignore, using your rules. 3) Action: critical alerts notify a person at once. 4) Log: every alert and its class.

**Check:** critical rules are written and tested; ignored alerts are sampled weekly.

**Measure:** number of critical alerts that a person acted on within your response time.


::: {.prompt}
::: {.box-title}
Copy-ready prompt — untested in this environment
:::

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Classify each alert as CRITICAL, REVIEW or IGNORE using only these rules: [paste]. For each, give the rule number used. If no rule applies, choose REVIEW. Alerts: [paste]
Mark any statement you cannot match to the input above as NOT IN INPUT.
Return the answer as short labelled sections, in plain text.
```
:::


## 86. Approval chain design


**When:** an action needs sign-off from more than one person.

**Steps:** 1) List the steps and the approver for each. 2) Define the time limit for each approval. 3) Define the escalation when the limit passes.

**Check:** no step can be approved by the person who requested it.

**Measure:** average approval time per step.


::: {.prompt}
::: {.box-title}
Copy-ready prompt — untested in this environment
:::

```
Design an approval chain for this action: [describe]. For each step: approver role, time limit, escalation if time passes. Rule: the requester cannot approve their own request. Do not name individuals.
Use synthetic or redacted data only: remove names, contact details and account numbers first.
Return the answer as short labelled sections, in plain text.
```
:::


## 87. Error alert design


**When:** automations fail without anyone knowing.

**Steps:** 1) Define what counts as a failure. 2) Define who is alerted and how. 3) Define the first action the alerted person takes.

**Check:** every automation in use has a failure alert that has been tested by forcing a failure.

**Measure:** time from failure to person aware of it.


::: {.prompt}
::: {.box-title}
Copy-ready prompt — untested in this environment
:::

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Write an error alert design for this automation: [describe]. Include: failure conditions, alert recipient role, alert message template under 40 words, first action for the recipient. Do not invent failure conditions not described.
```
:::


## 88. Backup checklist


**When:** important records live in tools that could be lost or locked.

**Steps:** 1) List each system and its key data. 2) Ask for a backup checklist with frequency and a restore test date. 3) Run one restore test and record the result.

**Check:** a restore test has been completed, not only the backup.

**Measure:** days since last successful restore test.


::: {.prompt}
::: {.box-title}
Copy-ready prompt — untested in this environment
:::

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
For these systems and data: [list], create a backup checklist: system, data to back up, frequency, where stored (TO CONFIRM), restore test date. Do not include any credential. List anything unclear under TO CONFIRM.
Mark any statement you cannot match to the input above as NOT IN INPUT.
```
:::


## 89. Test cases for a workflow


**When:** you have built an automation and need a test plan.

**Steps:** 1) Describe the trigger and actions. 2) Ask for test cases: normal, missing field, duplicate, human route. 3) Run each test and record the actual result.

**Check:** the expected result for each case is written before the test runs.

**Measure:** number of defects found in tests versus in use.


::: {.prompt}
::: {.box-title}
Copy-ready prompt — untested in this environment
:::

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
For this workflow: [describe trigger and actions], write test cases in a table: case, input, expected result. Include a normal case, a missing field, a duplicate, and a case that must go to a human. Do not run anything.
Mark any statement you cannot match to the input above as NOT IN INPUT.
```
:::


## 90. Workflow documentation card


**When:** an automation must be understood by someone else.

**Steps:** 1) Describe the workflow in your words. 2) Ask for a one-page card: purpose, owner, trigger, steps, approval points, data used, log location, how to switch off. 3) Store the card with the workflow.

**Check:** the card lists every data field used; the switch-off steps are tested.

**Measure:** number of questions from new staff about the workflow.


::: {.prompt}
::: {.box-title}
Copy-ready prompt — untested in this environment
:::

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Create a one-page workflow card from this description: [paste]. Headings: Purpose, Owner, Trigger, Steps, Approval points, Data used, Log location, How to switch off. Mark any unknown item as TO CONFIRM.
```
:::

::: {.endmatter}
::: {.takeaway}
::: {.box-title}
Key takeaways
:::

- An automation without a log and a switch-off step is not finished.
- AI steps in automations always have a validation rule and a review queue.
- Tests cover normal, missing, duplicate and human-route cases.
:::

::: {.assignment}
::: {.box-title}
Practical assignment
:::

Write a workflow card for one synthetic automation and list its test cases before any build.
:::
:::
:::


# Chapter 10: Strategy and Planning Workflows

::: {.part-navy}
::: {.chapter-open}

::: {.chapter-tag}
PART IV · CHAPTER 10
:::

::: {.objectives}
::: {.box-title}
Learning objectives
:::

- Compare options only from pages you have read.
- Keep decision memos with sourced facts.
- Plan a quarter with objectives that have measurable key results.
:::

:::

Strategy workflows structure thinking: comparing options, testing ideas, planning a quarter and recording decisions. They do not replace your judgement or your market knowledge. Every output lists its inputs, and any claim about a competitor or market must be traced to a page you have read. This chapter completes the hundred workflows; Chapter 11 then joins them into chains.

## 91. Competitor comparison from pages you have read


**When:** you want to compare three competitors on defined features.

**Steps:** 1) Read each competitor's public page and copy the relevant lines with the URL and access date. 2) Ask for a table comparing only the copied lines. 3) Mark any feature not on the page as "not stated".

**Check:** every cell traces to a copied line; no competitor claim is added from memory.

**Measure:** number of competitor claims that were later found wrong.


::: {.prompt}
::: {.box-title}
Copy-ready prompt — untested in this environment
:::

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Using only the copied lines below (with URLs and dates), build a comparison table: competitor, feature, what the page states. Mark anything not stated as NOT STATED. Do not add any information from memory. Copied lines: [paste]
```
:::


## 92. SWOT from owner notes


**When:** you want a structured view of the business before a planning session.

**Steps:** 1) Paste your notes. 2) Ask for a SWOT with each point tagged to a line in your notes. 3) Remove any point that has no tag.

**Check:** every point is traceable to your notes; opinions you did not write are removed.

**Measure:** number of planning actions that come from SWOT points, reviewed a quarter later.


::: {.prompt}
::: {.box-title}
Copy-ready prompt — untested in this environment
:::

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
From these notes, build a SWOT. Each point must include the line number of the note it comes from. Do not add points without a note. Notes: [paste]
```
:::


## 93. Pricing experiment plan


**When:** you want to test a price change.

**Steps:** 1) Define the hypothesis, the price options and the sample rule. 2) Ask for a plan with the measures and the stop rule. 3) Run the test with the sample, and read results against the stop rule.

**Check:** the stop rule is written before the test starts.

**Measure:** conversion rate at each price over the test period.


::: {.prompt}
::: {.box-title}
Copy-ready prompt — untested in this environment
:::

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Design a pricing test: current price [amount], test price [amount], sample rule [describe]. Output: hypothesis, measures, duration, stop rule written before start, and what is not measured. Do not predict the result.
Mark any statement you cannot match to the input above as NOT IN INPUT.
```
:::


## 94. Quarterly objectives draft


**When:** you set objectives each quarter.

**Steps:** 1) Paste the priorities and last quarter's results. 2) Ask for three objectives, each with two measurable key results. 3) Agree the final list with yourself or your team in writing.

**Check:** each objective links to a priority; key results include a number and a date.

**Measure:** share of key results met at quarter end.


::: {.prompt}
::: {.box-title}
Copy-ready prompt — untested in this environment
:::

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Draft three objectives from these priorities: [paste]. For each, two key results with a number, a unit and a due date. Use last quarter's results only as given: [paste]. Do not invent targets; mark any target not supported as TO CONFIRM.
Return the answer as short labelled sections, in plain text.
```
:::


## 95. Risk register


**When:** you want to record and track business risks.

**Steps:** 1) Paste the risks you have noticed. 2) Ask for a register with likelihood (low, medium, high), impact (low, medium, high), owner and mitigation. 3) Owners confirm their rows.

**Check:** ratings come from your input; the tool does not rate risks unless you ask for a suggestion marked as such.

**Measure:** number of risks with a mitigation and an owner.


::: {.prompt}
::: {.box-title}
Copy-ready prompt — untested in this environment
:::

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
From these risks, create a register: risk, cause (from the description), likelihood, impact, owner (TO CONFIRM), mitigation (TO CONFIRM). Mark any rating you suggest as SUGGESTED. Risks: [paste]
Return the answer as short labelled sections, in plain text.
```
:::


## 96. Customer interview guide


**When:** you want to learn from customers before a decision.

**Steps:** 1) State the decision you need to inform. 2) Ask for an interview guide of eight open questions. 3) Test the guide on one colleague before use.

**Check:** questions do not lead to a preferred answer; no question asks for personal or sensitive data.

**Measure:** number of decisions changed or confirmed after interviews.


::: {.prompt}
::: {.box-title}
Copy-ready prompt — untested in this environment
:::

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Write an interview guide of eight open questions to inform this decision: [describe]. Avoid leading questions. Do not ask for personal, health or financial data. Add a note on what each question tests.
Mark any statement you cannot match to the input above as NOT IN INPUT.
Return the answer as short labelled sections, in plain text.
```
:::


## 97. Decision memo


**When:** a significant decision needs a written record.

**Steps:** 1) Paste the options and the facts. 2) Ask for a memo: decision needed, options, facts for each, risks, recommendation labelled as yours, date. 3) Sign and file the final memo.

**Check:** the recommendation is marked as the owner's decision; facts are cited to their sources.

**Measure:** share of decisions with a memo filed within a week.


::: {.prompt}
::: {.box-title}
Copy-ready prompt — untested in this environment
:::

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Write a decision memo with headings: Decision needed, Options, Facts (each with its source), Risks, Recommendation (marked OWNER TO DECIDE), Date. Use only these facts: [paste].
Mark any statement you cannot match to the input above as NOT IN INPUT.
```
:::


## 98. Roadmap from a backlog


**When:** a backlog of ideas needs ordering into a plan.

**Steps:** 1) Paste the backlog with estimated effort and value you have assigned. 2) Ask for an ordering that respects the stated effort limit per quarter. 3) Review the ordering with your priorities.

**Check:** the sum of effort per quarter does not exceed the limit; items without an estimate are not scheduled.

**Measure:** share of planned items completed in the quarter.


::: {.prompt}
::: {.box-title}
Copy-ready prompt — untested in this environment
:::

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Order this backlog into quarters with an effort limit of [number] per quarter. Show the effort total per quarter. Do not schedule items without an estimate; list them as NO ESTIMATE. Backlog: [paste]
Mark any statement you cannot match to the input above as NOT IN INPUT.
```
:::


## 99. Market-entry checklist


**When:** you consider selling in a new market.

**Steps:** 1) Ask for a checklist covering the questions to answer before entry: legal, tax, payments, language, delivery, support. 2) Assign each item to a researcher; send every legal and tax question to a qualified professional. 3) Record the source for each answer.

**Check:** the checklist is a list of questions, not answers; no legal or tax answer is taken from the tool.

**Measure:** number of checklist items with a sourced answer before entry.


::: {.prompt}
::: {.box-title}
Copy-ready prompt — untested in this environment
:::

```
Create a market-entry checklist for a small business selling to [market]. List the questions to answer in these areas: legal, tax, payments, language, delivery, support. Give answers only as TO RESEARCH. Do not state any legal or tax position.
Mark any statement you cannot match to the input above as NOT IN INPUT.
```
:::


## 100. Annual review questions


**When:** once a year.

**Steps:** 1) Paste the year's key measures and decisions. 2) Ask for twelve review questions based on them. 3) Answer each question in writing before the review meeting.

**Check:** each question refers to a measure or decision from the input.

**Measure:** number of questions answered in writing before the review.


::: {.prompt}
::: {.box-title}
Copy-ready prompt — untested in this environment
:::

```
From these key measures and decisions for the year, write twelve review questions. Each question must refer to one input item by name. Do not write answers. Inputs: [paste]
Use synthetic or redacted data only: remove names, contact details and account numbers first.
Mark any statement you cannot match to the input above as NOT IN INPUT.
Return the answer as short labelled sections, in plain text.
```
:::

::: {.endmatter}
::: {.takeaway}
::: {.box-title}
Key takeaways
:::

- Every competitor claim traces to a copied line with a date.
- Recommendations are labelled as the owner's decision.
- Targets not supported by data are marked TO CONFIRM.
:::

::: {.assignment}
::: {.box-title}
Practical assignment
:::

Write a one-page decision memo using three synthetic facts, each with a source, and mark the recommendation as the owner's decision.
:::
:::
:::


# Chapter 11: Workflow Chains

::: {.part-navy}
::: {.chapter-open}

::: {.chapter-tag}
PART IV · CHAPTER 11
:::

::: {.objectives}
::: {.box-title}
Learning objectives
:::

- Join single workflows into an end-to-end chain with one owner.
- Define the fields that pass at every hand-off.
- Place human checkpoints before every irreversible step.
:::

:::

The first ten chapters treat each workflow as a single recipe. In a real business, work rarely stops at one step. An enquiry becomes a call, the call becomes a proposal, the proposal becomes an invoice, and the invoice becomes a payment to chase. Each of those steps has a recipe in this book. This chapter shows how to join recipes into a chain, so that the output of one workflow becomes the input of the next, without losing control of the facts on the way.

A chain is not an automation. It is a written sequence of recipes, with a named owner, a defined hand-off between each pair of steps, and a human checkpoint wherever an error would reach a customer, a payment or a record. You can run a chain entirely by hand, with an AI assistant drafting at each step, long before you connect any tools. Chapter 9 covers automation; this chapter comes first in practice, because a chain that does not work by hand will not work when automated.

## Why chains fail when steps are joined carelessly

Each workflow in this book has its own check. When workflows are joined, three new risks appear that no single recipe covers.

1. **Drift.** A small error in step one becomes a fact in step two. A wrong quantity in a call summary becomes a wrong line in a proposal, and then a wrong invoice. Each later step trusts the earlier output.
2. **Gaps.** Information that step one had is not passed to step two. The customer's stated deadline is in the call notes but not in the proposal brief, so the proposal promises a date nobody agreed.
3. **Ownership loss.** When three people each run one step, nobody owns the whole result. A complaint can be acknowledged, escalated and explained, and still never be resolved.

The rules in the next section exist to stop these three failures.

## Six rules for joining workflows

1. **One owner per chain.** Write the name of the person responsible for the end result, not just for each step. That person reviews the chain's measure every month.
2. **Hand over records, not drafts.** The input to each step is a checked record (a table, a confirmed note, an approved document), never an unchecked AI draft from the previous step.
3. **Name the fields that pass.** For every hand-off, list the exact fields that move forward: for example, customer reference, items, quantities, agreed price, deadline. Anything not listed does not travel.
4. **Put the human checkpoint before the irreversible step.** The check belongs before a message is sent, a payment is made, a stock record is changed or a document is signed. A check after the irreversible step is a correction, not a control.
5. **Stop on a mismatch.** If a check finds a difference, the chain stops at that step until a person resolves it. The chain never continues with a known error marked "to fix later".
6. **Measure the whole chain once.** Each recipe has its own measure, but a chain needs one end-to-end measure that the owner reviews: time from first contact to paid invoice, for example, or the share of complaints closed within the standard.

## The chain card

Write every chain on one card before you run it. The card is the chain's equivalent of the workflow card in Chapter 9, workflow 90.

| Field | What to write |
|---|---|
| Chain name and purpose | One sentence: what starts the chain and what result ends it. |
| Owner | The person accountable for the end result. |
| Steps | The workflow numbers from this book, in order. |
| Hand-off fields | For each step, the fields passed to the next step. |
| Human checkpoints | The step numbers where a person must approve before the chain continues. |
| Stop rule | What happens when a check fails, and who is told. |
| End-to-end measure | One number, with its baseline and the date recorded. |
| Review date | When the owner next reviews the chain. |

## Ten chains built from the recipes

Each chain below lists the recipes in order. The hand-offs and checkpoints are suggestions: adapt the fields to your own records, but keep the rule that a checked record, not a draft, passes between steps.

### Chain 1: Enquiry to proposal

**Purpose:** turn a new enquiry into a proposal the customer can accept, without promising anything that was not agreed.


**Steps:** 1 (Inbox triage into five folders), 2 (Policy-based reply from a source note), 11 (Lead scoring from a fixed rubric), 14 (Call summary and next steps), 12 (Proposal first draft from a scope template).

**Hand-offs:** from triage, the enquiry text and the folder; from the first reply, the questions you asked; from scoring, the score and the quoted evidence; from the call summary, the confirmed needs, deadline and budget range; to the proposal, only the fields the customer confirmed on the call.

**Human checkpoints:** before the first reply is sent (step 2); after the call summary, when the person who took the call confirms it is accurate (step 14); before the proposal is sent (step 12).

**End-to-end measure:** days from enquiry to proposal sent, and the share of proposals that needed a correction after sending.

**Where it breaks:** the proposal uses an assumption from the AI draft of the call summary rather than the confirmed version. Pass only the confirmed summary.

### Chain 2: Quote to cash

**Purpose:** move from a draft quote to a paid invoice, with the price checked before the quote is sent and unchanged after the customer accepts.


**Steps before the customer accepts:** 15 (Quote variant comparison), 46 (Quote margin check); the quote is then sent and the customer accepts one version.


**Steps after acceptance:** 84 (Document generation from a template) for the invoice, 42 (Payment reminder schedule).

**Hand-offs:** before acceptance, the quote variants and the margin result; at acceptance, the accepted quote version number and its line items; after acceptance, the invoice number, amount, currency and due date, and the invoice record for the reminder schedule.

**Human checkpoints:** the margin check is approved before the quote is sent (step 46); the generated invoice is compared line by line with the accepted quote before it is sent (step 84); the first cycle of reminders is sent by hand (step 42).

**End-to-end measure:** days from quote acceptance to payment received.

**Where it breaks:** the invoice is generated from the first quote version rather than the accepted one. Record the accepted version number on the quote and carry it to the invoice.

### Chain 3: Payables

**Purpose:** pay suppliers only for what was ordered and received, and give the bookkeeper clean records.


**Steps:** 41 (Invoice-to-purchase-order match), 48 (Receipt data to table), 43 (Expense category suggestions for a bookkeeper), 47 (Payment run checklist).

**Hand-offs:** matched invoice lines with any differences resolved; the receipt table for smaller purchases; the bookkeeper's confirmed categories; the approved payment list.

**Human checkpoints:** every invoice difference is resolved before it enters the payment run (step 41); the bookkeeper decides every category (step 43); the payment run is approved by a second person (step 47).

**End-to-end measure:** invoices paid with an unresolved difference per quarter (target zero), and invoices paid after their due date.

**Where it breaks:** an invoice with a quantity difference is paid "for now". Rule 5 applies: the chain stops until the supplier confirms.

### Chain 4: Order to delivery

**Purpose:** get each order from the order form to the customer's door with the right items, address and date.


**Steps:** 81 (Form-to-spreadsheet intake with validation), 58 (Shipping address validation), 54 (Production schedule from orders), 55 (Delivery exceptions log), 32 (Order status reply from tracking facts).

**Hand-offs:** the validated order row; the confirmed address; the scheduled date; the exception record; the tracking facts used in the reply.

**Human checkpoints:** addresses flagged as incomplete are confirmed with the customer before scheduling (step 58); the schedule is approved against real capacity (step 54); status replies quote only tracking facts (step 32).

**End-to-end measure:** share of orders delivered by the promised date.

**Where it breaks:** an address marked "probably fine" is shipped. The validation step must return a clear pass, query or fail for each order.

### Chain 5: Complaint to resolution

**Purpose:** acknowledge every complaint quickly, resolve it within the standard, and learn from the pattern.


**Steps:** 34 (Complaint acknowledgement), 39 (Escalation summary for a manager), 37 (Refund policy explainer), 36 (Survey comment coding), 31 (FAQ from ticket themes).

**Hand-offs:** the complaint record and its reference; the escalation summary with the customer's own words; the decision and the policy sentence it relies on; the coded themes; the approved FAQ answers.

**Human checkpoints:** a person decides every refund or exception (step 37); a person approves new FAQ answers before they are published (step 31).

**End-to-end measure:** share of complaints closed within your standard, and repeat complaints on the same theme each quarter.

**Where it breaks:** the acknowledgement promises an outcome the policy does not allow. Acknowledge receipt and the next step only; the decision comes later from a person.

### Chain 6: Returns and stock

**Purpose:** route returned goods correctly and keep the stock record true.


**Steps:** 33 (Return request triage), 59 (Returned items routing), 53 (Stocktake discrepancy report), 51 (Reorder point check).

**Hand-offs:** the return reason and condition; the routing decision (resale, repair, dispose); the corrected stock count; the reorder flag.

**Human checkpoints:** condition is confirmed by a person who has seen the item (step 59); stock adjustments above your threshold are approved (step 53).

**End-to-end measure:** stock count differences found at the next count, by value.

**Where it breaks:** returned items are restocked before inspection, so damaged items are sold again. Inspection comes before the stock record changes.

### Chain 7: Content production

**Purpose:** publish content that is accurate, consistent across channels and measured.


**Steps:** 91 (Competitor comparison from pages you have read), 21 (Blog outline from a keyword brief), 23 (Social posts from one update), 24 (Newsletter draft from an update list), 30 (Campaign results summary).

**Hand-offs:** the dated competitor notes; the approved outline; the published article as the single source for the posts and the newsletter; the results figures.

**Human checkpoints:** every factual or comparative claim is checked against its source before publication (steps 21, 23, 24).

**End-to-end measure:** enquiries attributed to the content over the campaign period, recorded the same way each time.

**Where it breaks:** the social posts are drafted from the outline instead of the published article and repeat a claim that was removed in editing. Use the published version as the only source.

### Chain 8: New hire to working independently

**Purpose:** bring a new team member from job advert to working without supervision, with the same information every time.


**Steps:** 7 (Job description from a role brief), 62 (Interview question bank), 61 (Onboarding checklist), 64 (Training quiz from an SOP), 63 (Shift handover note).

**Hand-offs:** the approved role brief; the questions mapped to the role's requirements; the onboarding checklist; the quiz results; the handover format.

**Human checkpoints:** the job description and interview questions are checked for fairness and for the employment rules that apply to you (steps 7 and 62); hiring decisions are made by people, never by a score.

**End-to-end measure:** weeks from start date to the first unsupervised shift or task, and the onboarding items still open at week four.

**Where it breaks:** the quiz is written from an out-of-date procedure. Date every procedure and use only the current version.

### Chain 9: Month-end reporting

**Purpose:** produce a one-page monthly report the owner can trust and act on.


**Steps:** 74 (Data cleaning rules), 72 (Pivot summary request with checks), 44 (Monthly variance explanation), 73 (Dashboard narrative), 79 (One-page management report).

**Hand-offs:** the cleaned data with the rules applied; the summary totals reconciled to the source; the variance list with explanations; the narrative; the final report.

**Human checkpoints:** totals in the summary are reconciled to the source system before any narrative is written (step 72); explanations of variances are confirmed by the person responsible for each line (step 44).

**End-to-end measure:** corrections made to the report after it was circulated (target zero).

**Where it breaks:** the narrative explains a movement that is really a data error. Reconcile first; explain second.

### Chain 10: Quarterly planning

**Purpose:** turn the owner's notes into a quarter's objectives, with risks and decisions recorded.


**Steps:** 92 (SWOT from owner notes), 95 (Risk register), 94 (Quarterly objectives draft), 98 (Roadmap from a backlog), 97 (Decision memo).

**Hand-offs:** the SWOT points with their source notes; the risks with owners; the objectives with measures; the sequenced roadmap; the decision memo.

**Human checkpoints:** every objective and every decision is the owner's; AI drafts are labelled as drafts until the owner signs them off (steps 94 and 97).

**End-to-end measure:** objectives met at quarter end, as a share of those set.

**Where it breaks:** targets with no basis in data appear in the objectives. Mark unsupported targets TO CONFIRM, as workflow 94 requires.

![Figure 11.1: How a workflow chain runs, with checkpoints before irreversible steps.](/home/user/Investing/digital-product-factory/ebooks/EB003/v2/diagrams/eb003-chain-checkpoints.svg)

## The control set for automated chains

When a chain has run by hand for at least one full review cycle and its measure is stable, you may automate parts of it (Chapter 9). Three recipes then become mandatory for every automated chain:

- **Workflow 89 (Test cases for a workflow):** write test cases for the whole chain, not only for each step. Include a case where step one produces a mismatch, and confirm the chain stops.
- **Workflow 87 (Error alert design):** every automated step that can fail sends a one-line alert to the chain owner, naming the chain, the step and the record.
- **Workflow 90 (Workflow documentation card):** keep the chain card and each step's card together, with the date of the last test.

Automate the steps that move records between systems first. Keep the human checkpoints manual. An automated chain that skips a checkpoint is a different chain and needs a new card.

## Choosing your first chain

Do not start with the most impressive chain. Start with the one where errors are cheap to catch and the measure is easy to record.

1. **List the chains that touch your work.** Most businesses will recognise three or four of the ten above.
2. **Score each from 1 to 3 on three questions:** how often does this process run each week; how much time does it take; how costly is an error that reaches a customer or a payment. Prefer a chain with a high frequency, a high time cost, and a low or medium error cost for your first attempt.
3. **Check that every recipe in the chain is already working on its own.** If one step is new to you, run it alone first, as the earlier chapters describe.
4. **Run the chain by hand for a full cycle** (a month for monthly chains, four weeks for weekly ones), recording the end-to-end measure.
5. **Review with the owner.** Keep, change or stop the chain, and write the reason on the card.


::: {.example}
::: {.box-title}
Practical example (hypothetical)
:::


*A hypothetical two-person interior-fitting business ("Linen & Oak", a fictional name) chose Chain 2, quote to cash, because invoices were often sent days after a job and occasionally at the wrong price. The owner wrote the chain card with herself as owner and set the end-to-end measure as days from quote acceptance to payment received. Before the chain, her own records for the last ten paid jobs showed a median of 31 days. The figures are invented for illustration.*

*In the first month, the margin check (step 46) found one quote where materials had risen since the quote was drafted; she revised it before confirming. At step 84, the line-by-line comparison caught one invoice generated from an older quote version. She added the accepted version number to the quote template so that it travelled to the invoice. After three months, her records for the next ten paid jobs showed a median of 22 days. She noted that the improvement could not be credited to the chain alone, because two of the ten customers were repeat clients who always paid quickly. She kept the chain and added a review date.*

:::


::: {.checklist}
::: {.box-title}
Implementation checklist
:::


- [ ] Each chain has a card with one named owner.
- [ ] Only checked records pass between steps; drafts never do.
- [ ] Hand-off fields are listed for every step.
- [ ] Human checkpoints sit before every irreversible step.
- [ ] A failed check stops the chain until a person resolves it.
- [ ] One end-to-end measure has a recorded baseline and a review date.
- [ ] Automated chains have test cases, error alerts and documentation cards.

:::


::: {.warning}
::: {.box-title}
Warning: common mistakes
:::


- **Passing an AI draft forward as if it were a record.** The next step treats it as fact.
- **A checkpoint after the payment, the message or the stock change.** It catches errors too late.
- **Many owners and no owner.** Each step has a name; the result has none.
- **Automating before the chain works by hand.** Automation spreads an untested process faster.
- **Measuring each step but not the whole.** Every step can improve while the customer waits longer.

:::

::: {.endmatter}
::: {.takeaway}
::: {.box-title}
Key takeaways
:::

- Only checked records pass between steps; drafts never do.
- A failed check stops the chain until a person resolves it.
- Measure the whole chain once, not only each step.
:::

::: {.assignment}
::: {.box-title}
Practical assignment
:::

Write a chain card for one of the ten chains using synthetic records. List the hand-off fields, mark the checkpoints and record a baseline for the end-to-end measure.
:::
:::
:::


::: {.chapter-open}
# Appendix: Visual Guides

Original diagrams for this edition. They show process logic only and contain no data.

![How to run any workflow in this book](/home/user/Investing/digital-product-factory/ebooks/EB003/v2/diagrams/eb003-run-a-workflow.svg)
:::

![The human check](/home/user/Investing/digital-product-factory/ebooks/EB003/v2/diagrams/eb003-human-check.svg)

![The workflow card](/home/user/Investing/digital-product-factory/ebooks/EB003/v2/diagrams/eb003-workflow-card.svg)


# Appendix A: Practical Tutorial

**Tool:** A chat assistant of your choice; data setting checked first. No spreadsheet is used in this tutorial.

**Functions used and their verification:** Not applicable. This tutorial tests the wording of a reply against a policy paragraph.

**1. Business objective.** Draft a reply to a client enquiry using only one policy paragraph, list every fact the reply uses, and escalate questions the policy does not answer.

**2. Required tools.** The tool above only. This tutorial needs no spreadsheet.

**3. Synthetic input preparation.** Synthetic policy paragraph (invented): 'A client may move an appointment up to 24 hours before its start time at no charge. Later changes are charged 50% of the session fee. Refunds are not given for no-shows.' Synthetic enquiry (invented): 'Can I move my session to tomorrow? I am asking 3 hours before it starts.' Second synthetic enquiry for the policy-answered test: 'Can I get a refund for a no-show?' Use synthetic values first. Do not enter real personal, client or confidential data until you have checked your tool's data settings.

**4. Step-by-step instructions.**

1. Data setting: OpenAI's ChatGPT Business overview (help.openai.com/en/articles/8792828-chatgpt-business-overview, read 2 Dec 2026) says: "OpenAI won't train on your workspace's data." The page names no data setting. Check your own workspace settings and record what you see, with the date.
2. Use only the synthetic text above for the first tests. Do not paste real client data until step 1 is recorded.
3. Paste the policy paragraph and the first enquiry into the prompt below.
4. Check every fact in the reply against the policy sentence it comes from (see the checklist format in the prompt).
5. Missing-policy test: delete BOTH rescheduling sentences from the policy (the 24-hour sentence and the 50% late-change sentence), so the policy no longer answers the first enquiry. Run the prompt again. The reply must begin with ESCALATE: and must not guess a fee or time limit.
6. Policy-answered test: paste the second enquiry. The policy answers it (refunds are not given for no-shows), so the reply must decline the refund, cite the policy sentence, and must not escalate. Confirm that the reply does not offer a refund.

**5. Copy-ready prompt.** 
```
Using only the policy paragraph below, draft a reply to the enquiry.
Rules:
- Use only facts that appear in the policy.
- If the policy does not answer the question, begin the reply with ESCALATE: and state the question.
- Do not state any fee, time limit or refund that is not in the policy.
After the reply, output a checklist: one line per fact used, giving the fact and the exact policy sentence it comes from.
Policy: [paste policy]
Enquiry: [paste enquiry]
```

**6. Expected output.** Test 1 (first enquiry): the reply uses the 24-hour and 50% facts, and the checklist cites both sentences. Test 2 (both rescheduling sentences removed): the reply starts with ESCALATE:. Test 3 (no-show refund): the reply declines the refund, cites the policy sentence, and does not escalate. (Expected values are calculated by hand or independently; they are not measured output.)

**7. Actual tested output.** Not run for this edition. This prompt has not been run against a live AI service, so no actual output is shown. The expected results above are the checks to perform when you run it yourself.

**8. Common errors and edge cases.** The model may add a fact from general knowledge. The checklist exists to catch this: any fact without a matching policy sentence is a failure. Vague policies such as 'usually' produce vague replies: rewrite the policy with a specific rule.

**9. Business implementation guidance.** Keep a fixed policy paragraph under version control. Re-run the three tests after each policy change. A named person checks each reply before it is sent.

**10. Limitations and unverified points.** Not tested with any live model. Model behaviour changes between versions. The policy wording in this tutorial is invented; have your own client-facing policy wording reviewed by a qualified professional before you use it.


# Appendix B: Case Studies (Hypothetical)

All case studies are hypothetical. Names, businesses and figures are invented to illustrate the method and do not describe real results.

## B1. A clinic reuses one reply workflow across three desks

**Original problem and existing process.** A hypothetical clinic used the admin reply workflow with the policy paragraph for each desk. Each desk recorded the time and the number of replies corrected. The example is hypothetical.

**Result (hypothetical, in the example's own record).** Replies corrected per week fell in the owner's own log; the policy paragraph was reviewed monthly.

**Risks and limitations.** Policy changes must reach the paragraph before the workflow is used again.

**Human verification.** A named person checks each output against its source before use.

## B2. A logistics office runs the three-way match on supplier invoices

**Original problem and existing process.** A hypothetical office matched purchase orders, confirmations and invoices for ten suppliers. Differences were queried before payment. The example is hypothetical.

**Result (hypothetical, in the example's own record).** Payments with an unresolved difference fell to zero in the office record for one quarter.

**Risks and limitations.** The match depends on confirmations being recorded; missing ones stop the process.

**Human verification.** A named person checks each output against its source before use.



# References

Source quoted in this book: OpenAI, ChatGPT Business overview, help.openai.com/en/articles/8792828-chatgpt-business-overview (read 2 Dec 2026), quoted in Appendix A. This book contains no market statistics. Tool features mentioned in workflows are generic; check the vendor's current documentation before relying on a feature.

# Glossary

**Human check.** The named step where a person reviews an output before it is used.

**Measure.** One number that shows whether a workflow saved time or reduced errors, recorded against a baseline.

**Workflow card.** The standard layout used for every workflow: when, steps, check, measure, prompt.

**Untested prompt.** A prompt drafted for this book and not yet run on a live tool with a recorded result.
