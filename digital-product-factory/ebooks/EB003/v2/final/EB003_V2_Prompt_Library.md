# EB003 V2 Prompt Library (extracted from the book)

Every prompt was copied from the book. None has been run against a live AI service. Record your own test results. Before pasting any prompt, follow its input-safety line.

## Prompt 1 (source: ap-A-tutorial.md)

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

Status: UNTESTED.

## Prompt 2 (source: ch01-admin-and-office.md)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Sort these email subject lines and first lines into five folders: Action today, Reply this week, Waiting on others, Reference, Ignore. Return a table with columns: Item number, Folder, Reason in under 10 words. If unsure, choose Action today and say why. Items: [paste]
Mark any statement you cannot match to the input above as NOT IN INPUT.
```

Status: UNTESTED.

## Prompt 3 (source: ch01-admin-and-office.md)

```
Use only the policy text below. Write a reply to the customer question in under 100 words. If the policy does not answer the question, reply with "NOT COVERED: [question]" instead. Policy: [paste] Question: [paste]
Use synthetic or redacted data only: remove names, contact details and account numbers first.
Mark any statement you cannot match to the input above as NOT IN INPUT.
```

Status: UNTESTED.

## Prompt 4 (source: ch01-admin-and-office.md)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Here are my calendar events for the week (plain text below). List: 1) day-by-day summary, 2) overlapping events, 3) total hours in meetings per day. Show arithmetic for totals. Events: [paste]
```

Status: UNTESTED.

## Prompt 5 (source: ch01-admin-and-office.md)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Create a 45-minute meeting agenda from these open issues (owner and age given). Time boxes must total 45 minutes. Include every issue, either on the agenda or in a "Deferred" list with a reason. Issues: [paste]
Mark any statement you cannot match to the input above as NOT IN INPUT.
```

Status: UNTESTED.

## Prompt 6 (source: ch01-admin-and-office.md)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
From the receipt list below, create a table: Date, Supplier, Amount, Purpose, Missing info. Add a total row with the arithmetic shown. Do not judge whether any expense is allowed. Receipts: [paste]
Mark any statement you cannot match to the input above as NOT IN INPUT.
```

Status: UNTESTED.

## Prompt 7 (source: ch01-admin-and-office.md)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
In the contract text below, find clauses about: payment terms, termination, liability limits, and governing law. For each: clause number, a verbatim quote of up to 40 words, and the words "FOR PROFESSIONAL REVIEW". Do not interpret or advise. Contract: [paste]
```

Status: UNTESTED.

## Prompt 8 (source: ch01-admin-and-office.md)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Write a job description from this brief only: [paste five bullets]. Sections: Purpose, Responsibilities, Essential skills, Desirable skills, Working arrangement. Do not add requirements not in the brief. Use inclusive language and plain English.
```

Status: UNTESTED.

## Prompt 9 (source: ch01-admin-and-office.md)

```
Our convention: YYYY-MM-DD_Client_Document-type_vN. Check each file name below. Return only the names that break the convention, with a suggested corrected name, and a note on any duplicate. Do not change anything. Names: [paste]
Use synthetic or redacted data only: remove names, contact details and account numbers first.
```

Status: UNTESTED.

## Prompt 10 (source: ch01-admin-and-office.md)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Create a monthly checklist for this task: [describe]. Each line: step, owner, due day of the month. Keep to the steps I described; list anything unclear under "To confirm".
Mark any statement you cannot match to the input above as NOT IN INPUT.
```

Status: UNTESTED.

## Prompt 11 (source: ch01-admin-and-office.md)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
From the items below, produce a digest with three sections: Decisions needed, Deadlines (with dates as written), For information. Each line must reference the item number. Items: [paste]
Mark any statement you cannot match to the input above as NOT IN INPUT.
```

Status: UNTESTED.

## Prompt 12 (source: ch02-sales.md)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Score this enquiry on four criteria from the rubric below (0, 1 or 2 each). For each score, quote the words from the enquiry that justify it. If there is no evidence, score 0 and write "no evidence". Rubric: [paste]. Enquiry: [paste]
```

Status: UNTESTED.

## Prompt 13 (source: ch02-sales.md)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Write a proposal from the scope template and client inputs below. Use only these. Keep the headings: Background, Scope, Exclusions, Timeline, Price (as given), Next step. If a field is missing, write "TO CONFIRM". Template: [paste] Inputs: [paste]
```

Status: UNTESTED.

## Prompt 14 (source: ch02-sales.md)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
From the call notes below, group objections by theme. For each theme: the number of calls that raised it, and one short verbatim phrase. Do not create themes from single mentions unless marked "single mention". Notes: [paste]
Mark any statement you cannot match to the input above as NOT IN INPUT.
Return the answer as short labelled sections, in plain text.
```

Status: UNTESTED.

## Prompt 15 (source: ch02-sales.md)

```
Summarise this call in five lines: context, customer need, agreed points, open questions, next steps with owners and dates. Only include what is in my notes. Notes: [paste]
Use synthetic or redacted data only: remove names, contact details and account numbers first.
Mark any statement you cannot match to the input above as NOT IN INPUT.
```

Status: UNTESTED.

## Prompt 16 (source: ch02-sales.md)

```
Compare these three quote options. Table: option name, included items, excluded items, total price (show the sum of items). Do not recommend an option. Options: [paste]
Use synthetic or redacted data only: remove names, contact details and account numbers first.
```

Status: UNTESTED.

## Prompt 17 (source: ch02-sales.md)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Code each deal's outcome reason using only this list: price, timing, fit, competitor, no response, other, unknown. For each, quote the note text that supports the code. Deals: [paste]
```

Status: UNTESTED.

## Prompt 18 (source: ch02-sales.md)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Write a re-engagement message under 70 words for this lead. Refer only to the original enquiry text below. Do not offer a discount or any term not listed. Enquiry: [paste]
Mark any statement you cannot match to the input above as NOT IN INPUT.
```

Status: UNTESTED.

## Prompt 19 (source: ch02-sales.md)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Using only the approved facts below, write three pitches: 15 seconds, 60 seconds, 3 minutes. No claims beyond these facts. Facts: [paste]
Mark any statement you cannot match to the input above as NOT IN INPUT.
Return the answer as short labelled sections, in plain text.
```

Status: UNTESTED.

## Prompt 20 (source: ch02-sales.md)

```
Review this contact list (CSV). List possible duplicates as pairs of row numbers with the reason. Propose standard formats for names, phone numbers and emails. Change nothing. List: [paste]
Use synthetic or redacted data only: remove names, contact details and account numbers first.
Mark any statement you cannot match to the input above as NOT IN INPUT.
```

Status: UNTESTED.

## Prompt 21 (source: ch02-sales.md)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Create a case-study outline from this project record: Challenge, Approach, Work done, Results, Client quote. For Results and Client quote, write "PLACEHOLDER: [what is needed]" unless the record contains the figure or quote. Record: [paste]
Return the answer as short labelled sections, in plain text.
```

Status: UNTESTED.

## Prompt 22 (source: ch03-marketing.md)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Create an article outline using these keywords and key points only: Keywords: [paste]. Key points: [paste]. Give 5–7 headings with two sub-points each. Do not add facts. Mark any heading that has no supplied point as "NEEDS POINT".
```

Status: UNTESTED.

## Prompt 23 (source: ch03-marketing.md)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Write a product description of 60–90 words from this specification sheet only. Use plain language. Every number must appear exactly as in the sheet. No superlatives. Sheet: [paste]
Mark any statement you cannot match to the input above as NOT IN INPUT.
```

Status: UNTESTED.

## Prompt 24 (source: ch03-marketing.md)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
From this update, write three posts: a 280-character post, a 120-word post, and a single-sentence caption. Use only facts in the update. Update: [paste]
Mark any statement you cannot match to the input above as NOT IN INPUT.
Return the answer as short labelled sections, in plain text.
```

Status: UNTESTED.

## Prompt 25 (source: ch03-marketing.md)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Draft a newsletter with these sections in order: Opening (2 sentences), Updates (one paragraph per item), Next date. Use only the items below with their dates. Items: [paste]
Mark any statement you cannot match to the input above as NOT IN INPUT.
```

Status: UNTESTED.

## Prompt 26 (source: ch03-marketing.md)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Write 5 headlines (max 30 characters each) and 5 descriptions (max 90 characters each) for this offer. Use only these facts: [paste]. Count the characters for each line and show the count.
Mark any statement you cannot match to the input above as NOT IN INPUT.
```

Status: UNTESTED.

## Prompt 27 (source: ch03-marketing.md)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
I sell: [one-sentence description]. For each keyword below, mark RELEVANT, UNCLEAR or IRRELEVANT, with a one-line reason. Do not add search volumes or costs. Keywords: [paste]
```

Status: UNTESTED.

## Prompt 28 (source: ch03-marketing.md)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Write alt text of up to 125 characters for each image description below. Describe only what the description states. Do not add interpretation. Descriptions: [paste]
Return the answer as short labelled sections, in plain text.
```

Status: UNTESTED.

## Prompt 29 (source: ch03-marketing.md)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Rewrite this section to half its length. List the facts in the original first, then write the rewrite using every listed fact and no new facts. Section: [paste]
Mark any statement you cannot match to the input above as NOT IN INPUT.
```

Status: UNTESTED.

## Prompt 30 (source: ch03-marketing.md)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Write a reply to this review in under 80 words. Thank the reviewer. If a concern is raised, refer to this policy only: [paste policy or NONE]. Do not admit fault or offer compensation unless the policy says so. Review: [paste]
Mark any statement you cannot match to the input above as NOT IN INPUT.
```

Status: UNTESTED.

## Prompt 31 (source: ch03-marketing.md)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
From these campaign figures, produce: cost per click, click-through rate, cost per enquiry (show arithmetic). If a figure is missing, write "MISSING". Do not compare with any benchmark. Figures: [paste]
Return the answer as short labelled sections, in plain text.
```

Status: UNTESTED.

## Prompt 32 (source: ch04-customer-service.md)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
From these anonymised ticket summaries, group the questions by theme and give the count for each. Count only what is listed. Do not write answers. Tickets: [paste]
Mark any statement you cannot match to the input above as NOT IN INPUT.
Return the answer as short labelled sections, in plain text.
```

Status: UNTESTED.

## Prompt 33 (source: ch04-customer-service.md)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Write a reply under 80 words using only these order fields: [paste]. If expected date is blank, say it is not yet confirmed. Do not estimate any date.
```

Status: UNTESTED.

## Prompt 34 (source: ch04-customer-service.md)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Policy: [paste]. Request: [paste]. Classify as ELIGIBLE, NOT ELIGIBLE or NEEDS REVIEW. Cite the policy line you used. If the policy does not cover the case, choose NEEDS REVIEW.
Mark any statement you cannot match to the input above as NOT IN INPUT.
```

Status: UNTESTED.

## Prompt 35 (source: ch04-customer-service.md)

```
Write a complaint acknowledgement under 70 words. Confirm receipt, name our response standard of [time], and say a team member will contact them. Do not promise any outcome. Complaint: [paste]
Use synthetic or redacted data only: remove names, contact details and account numbers first.
Mark any statement you cannot match to the input above as NOT IN INPUT.
```

Status: UNTESTED.

## Prompt 36 (source: ch04-customer-service.md)

```
Create a handoff note from this transcript with four lines: Issue, Tried so far, Customer wants, Promises made (quote the exact words). Add nothing not in the transcript. Transcript: [paste]
Use synthetic or redacted data only: remove names, contact details and account numbers first.
```

Status: UNTESTED.

## Prompt 37 (source: ch04-customer-service.md)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Code each comment with one code from this list only: delivery, product, price, staff, website, other, uncoded. Give the comment number and the phrase that supports the code. Comments: [paste]
Mark any statement you cannot match to the input above as NOT IN INPUT.
```

Status: UNTESTED.

## Prompt 38 (source: ch04-customer-service.md)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Explain this refund policy in plain English in under 150 words. List each condition as a bullet. Add no conditions that are not written in the policy. Policy: [paste]
Mark any statement you cannot match to the input above as NOT IN INPUT.
```

Status: UNTESTED.

## Prompt 39 (source: ch04-customer-service.md)

```
Write a rescheduling message under 60 words. Original time: [paste exactly]. Proposed time: [paste exactly, with time zone]. Ask the customer to reply to confirm. Do not confirm the change yourself.
Use synthetic or redacted data only: remove names, contact details and account numbers first.
Mark any statement you cannot match to the input above as NOT IN INPUT.
```

Status: UNTESTED.

## Prompt 40 (source: ch04-customer-service.md)

```
Summarise this case in five lines: what happened (dates and facts only), what the customer asked for, what we offered, a suggested risk level (low, medium, high) with one reason, and the next step. Thread: [paste]
Use synthetic or redacted data only: remove names, contact details and account numbers first.
Mark any statement you cannot match to the input above as NOT IN INPUT.
```

Status: UNTESTED.

## Prompt 41 (source: ch04-customer-service.md)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Create a one-page setup guide with numbered steps from these manual sections only. Keep every safety warning exactly as written. Mark any step that is missing from the manual as "NOT IN MANUAL". Sections: [paste]
```

Status: UNTESTED.

## Prompt 42 (source: ch05-finance.md)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Compare these invoice lines with the purchase order lines. For each item: MATCHED, QUANTITY DIFFERS or PRICE DIFFERS, with both values and the difference (show arithmetic). Invoice: [paste] Purchase order: [paste]
```

Status: UNTESTED.

## Prompt 43 (source: ch05-finance.md)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Write three payment reminders for invoice [number], amount [amount and currency], due [date]. Stage 1 friendly (after 1 day), Stage 2 firm (after 7 days), Stage 3 final notice (after 14 days). Under 80 words each. Do not add late fees or interest unless these terms say so: [paste or NONE].
```

Status: UNTESTED.

## Prompt 44 (source: ch05-finance.md)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Chart of accounts: [paste list]. For each supplier below, suggest one account from the list with High, Medium or Low confidence and a 10-word reason. Do not decide tax treatment. Suppliers: [paste]
Mark any statement you cannot match to the input above as NOT IN INPUT.
```

Status: UNTESTED.

## Prompt 45 (source: ch05-finance.md)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Budget and actual by line (table below). List the three largest variances (actual minus budget) with the arithmetic. For each, write "CAUSE: OWNER TO CONFIRM". Do not speculate about causes. Table: [paste]
Mark any statement you cannot match to the input above as NOT IN INPUT.
```

Status: UNTESTED.

## Prompt 46 (source: ch05-finance.md)

```
Here is my monthly cash table (below). Create two scenarios: (A) one customer pays 30 days late, (B) a cost rises by 10%. For each scenario, give closing cash for each month with arithmetic. Table: [paste]
Use synthetic or redacted data only: remove names, contact details and account numbers first.
Mark any statement you cannot match to the input above as NOT IN INPUT.
```

Status: UNTESTED.

## Prompt 47 (source: ch05-finance.md)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Quoted price: [amount]. Direct costs: [list with amounts]. Calculate total direct cost, gross margin amount, and gross margin percentage (show arithmetic). State BELOW FLOOR if the margin is under [your floor]%. Do not suggest a price.
```

Status: UNTESTED.

## Prompt 48 (source: ch05-finance.md)

```
From this payment list, produce a verification checklist: each invoice matched to an approved record, each amount confirmed, each bank detail confirmed by a separate channel, and a total with arithmetic. Do not approve any payment. List: [paste]
Use synthetic or redacted data only: remove names, contact details and account numbers first.
Mark any statement you cannot match to the input above as NOT IN INPUT.
```

Status: UNTESTED.

## Prompt 49 (source: ch05-finance.md)

```
Extract from each receipt: date, supplier name, net amount, tax amount, total. If a field is missing, write "?". Add a column "Check" showing YES if net + tax = total, otherwise NO. Receipts: [paste]
Use synthetic or redacted data only: remove names, contact details and account numbers first.
Return the answer as short labelled sections, in plain text.
```

Status: UNTESTED.

## Prompt 50 (source: ch05-finance.md)

```
From this budget sheet data, state the total budget, total actual and total variance, with arithmetic shown. Name any line where actual exceeds budget by more than 10%. Data: [paste]
Use synthetic or redacted data only: remove names, contact details and account numbers first.
Mark any statement you cannot match to the input above as NOT IN INPUT.
```

Status: UNTESTED.

## Prompt 51 (source: ch05-finance.md)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
From these recurring charges, list each with monthly amount, annual amount (monthly times 12), and a blank column "Still used?". Add a total of annual amounts with arithmetic. Charges: [paste]
Mark any statement you cannot match to the input above as NOT IN INPUT.
```

Status: UNTESTED.

## Prompt 52 (source: ch06-operations-and-inventory.md)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
For each item, calculate reorder point = (average weekly use × lead time in weeks) + safety stock (given). Show arithmetic. Flag items where on-hand is at or below the reorder point. Items: [paste]. Mark missing values as MISSING.
Return the answer as short labelled sections, in plain text.
```

Status: UNTESTED.

## Prompt 53 (source: ch06-operations-and-inventory.md)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Compare these supplier quotes for an order of [quantity] units. For each: unit price, order total (unit price × quantity), delivery days, minimum order met (yes/no). Show arithmetic. Do not rank on quality. Quotes: [paste]
Return the answer as short labelled sections, in plain text.
```

Status: UNTESTED.

## Prompt 54 (source: ch06-operations-and-inventory.md)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
For each item: system quantity, counted quantity, difference (counted minus system), unit cost, value of difference (difference × unit cost). Show arithmetic and total. Flag differences above [threshold]. Data: [paste]
Return the answer as short labelled sections, in plain text.
```

Status: UNTESTED.

## Prompt 55 (source: ch06-operations-and-inventory.md)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Schedule these orders on a line with capacity [units per day]. Keep each day within capacity. Meet each due date where possible; list any order that cannot be met with the reason. Orders: [paste]
```

Status: UNTESTED.

## Prompt 56 (source: ch06-operations-and-inventory.md)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Convert these delivery exception notes into a log with columns: Date, Order, Exception type (damaged, missing, late, wrong item, other), Action taken, Open or closed. Do not infer causes. Notes: [paste]
Mark any statement you cannot match to the input above as NOT IN INPUT.
```

Status: UNTESTED.

## Prompt 57 (source: ch06-operations-and-inventory.md)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Turn these observed steps into a numbered work instruction. After each step, add "PHOTO: [what the photo should show]". Do not add steps. Observed steps: [paste]
Return the answer as short labelled sections, in plain text.
```

Status: UNTESTED.

## Prompt 58 (source: ch06-operations-and-inventory.md)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Create a quality check sheet from these inspection points: [paste]. Columns: Point, Standard, Pass (tick), Fail (tick), Notes. Do not add points that are not in the list.
```

Status: UNTESTED.

## Prompt 59 (source: ch06-operations-and-inventory.md)

```
Check these shipping addresses for missing fields (street, city, postal code, country) and format issues. List each problem by row number. Do not correct or complete any address. Addresses: [paste]
Use synthetic or redacted data only: remove names, contact details and account numbers first.
```

Status: UNTESTED.

## Prompt 60 (source: ch06-operations-and-inventory.md)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Route each returned item to RESALE, REPAIR or DISPOSE using only the condition note. Give the reason in under 12 words. If the note is unclear, write UNCLEAR. Notes: [paste]
Mark any statement you cannot match to the input above as NOT IN INPUT.
```

Status: UNTESTED.

## Prompt 61 (source: ch06-operations-and-inventory.md)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
For each supplier: on-time rate (on-time deliveries divided by total deliveries) and defect rate (defective units divided by total units), with arithmetic. Mark "small sample" when total deliveries are under 10. Data: [paste]
Mark any statement you cannot match to the input above as NOT IN INPUT.
```

Status: UNTESTED.

## Prompt 62 (source: ch07-team-and-hr.md)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Create an onboarding checklist for a new team member. Use only these steps: [paste]. Columns: Day, Step, Owner, Done (tick). Mark any legal or payroll step as "PROFESSIONAL REVIEW".
```

Status: UNTESTED.

## Prompt 63 (source: ch07-team-and-hr.md)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Write six interview questions for this job description. Each question must link to one listed responsibility. Do not ask about personal characteristics, family, health, age or religion. Job description: [paste]
Mark any statement you cannot match to the input above as NOT IN INPUT.
Return the answer as short labelled sections, in plain text.
```

Status: UNTESTED.

## Prompt 64 (source: ch07-team-and-hr.md)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
From this shift log, write a handover note with three sections: Done, Open (with owner and time), Attention first. Do not omit any open item. Log: [paste]
Mark any statement you cannot match to the input above as NOT IN INPUT.
```

Status: UNTESTED.

## Prompt 65 (source: ch07-team-and-hr.md)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Write ten multiple-choice questions from this SOP. For each: question, four options, correct answer, and the SOP sentence (quoted) that supports it. SOP: [paste]
Mark any statement you cannot match to the input above as NOT IN INPUT.
Return the answer as short labelled sections, in plain text.
```

Status: UNTESTED.

## Prompt 66 (source: ch07-team-and-hr.md)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Draft three development goals for the next quarter from these priorities: [paste]. Each goal: statement, measure, due date. Do not write any performance rating or judgement about the person.
Mark any statement you cannot match to the input above as NOT IN INPUT.
Return the answer as short labelled sections, in plain text.
```

Status: UNTESTED.

## Prompt 67 (source: ch07-team-and-hr.md)

```
Create a table of these leave requests: name, start, end, working days (count Monday to Friday only). List any date where more than [number] people are absent. Do not approve any request. Requests: [paste]
Use synthetic or redacted data only: remove names, contact details and account numbers first.
Mark any statement you cannot match to the input above as NOT IN INPUT.
```

Status: UNTESTED.

## Prompt 68 (source: ch07-team-and-hr.md)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Answer this question using only the handbook section below. Quote the sentence you rely on. If the section does not answer it, write "NOT COVERED". Question: [paste]. Section: [paste]
Return the answer as short labelled sections, in plain text.
```

Status: UNTESTED.

## Prompt 69 (source: ch07-team-and-hr.md)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Write an internal announcement under 150 words. Sections: What changes, Why, Effective date, What you need to do. Use only these facts: [paste].
Mark any statement you cannot match to the input above as NOT IN INPUT.
```

Status: UNTESTED.

## Prompt 70 (source: ch07-team-and-hr.md)

```
Write a recognition message under 60 words for this result. Name the action and the result exactly as recorded. Do not add any praise not supported by the record. Record: [paste]
Use synthetic or redacted data only: remove names, contact details and account numbers first.
```

Status: UNTESTED.

## Prompt 71 (source: ch07-team-and-hr.md)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Build a skills matrix from this input: tasks in rows, people in columns, levels given as TRAINED, ALONE, TEACH, or blank. Count how many tasks have only one person at ALONE or TEACH. Input: [paste]
Mark any statement you cannot match to the input above as NOT IN INPUT.
```

Status: UNTESTED.

## Prompt 72 (source: ch08-data-and-reporting.md)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Explain this spreadsheet formula in plain English, step by step. Then show it working on this example row: [paste values]. Show the result and the arithmetic. Formula: [paste]
Mark any statement you cannot match to the input above as NOT IN INPUT.
Return the answer as short labelled sections, in plain text.
```

Status: UNTESTED.

## Prompt 73 (source: ch08-data-and-reporting.md)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Describe a pivot table with rows [field], columns [field], values [sum of field]. Add a check formula that compares the grand total with the raw column total and shows the difference. Headers and sample rows: [paste]
```

Status: UNTESTED.

## Prompt 74 (source: ch08-data-and-reporting.md)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
From these metrics (current and previous), write three sentences: the largest percentage change (show arithmetic), the metric that most needs attention, and one question for the team. Do not state causes. Metrics: [paste]
Return the answer as short labelled sections, in plain text.
```

Status: UNTESTED.

## Prompt 75 (source: ch08-data-and-reporting.md)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
From this sample and the target formats below, write numbered cleaning rules (for example: trim spaces, convert dates to YYYY-MM-DD, treat duplicate rows by rule). Do not apply the rules. Sample: [paste]. Targets: [paste]
Mark any statement you cannot match to the input above as NOT IN INPUT.
Return the answer as short labelled sections, in plain text.
```

Status: UNTESTED.

## Prompt 76 (source: ch08-data-and-reporting.md)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
From these response counts (per option, with total responses), calculate each percentage to one decimal place and show the arithmetic. State the base in each sentence. Counts: [paste]
Return the answer as short labelled sections, in plain text.
```

Status: UNTESTED.

## Prompt 77 (source: ch08-data-and-reporting.md)

```
For each KPI below, write a definition sheet entry: name, formula in words, data source, owner (write OWNER TO CONFIRM), update frequency (write TO CONFIRM). KPIs: [paste]
Use synthetic or redacted data only: remove names, contact details and account numbers first.
Mark any statement you cannot match to the input above as NOT IN INPUT.
```

Status: UNTESTED.

## Prompt 78 (source: ch08-data-and-reporting.md)

```
Draft a data dictionary from these column names and sample values. For each column: name, likely meaning labelled INFERRED, data type, one example value. Do not present any meaning as confirmed. Columns and sample: [paste]
Use synthetic or redacted data only: remove names, contact details and account numbers first.
Mark any statement you cannot match to the input above as NOT IN INPUT.
```

Status: UNTESTED.

## Prompt 79 (source: ch08-data-and-reporting.md)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Calculate the average of these values. List each value that differs from the average by more than [threshold] percent, with the date and the arithmetic. Do not remove or correct any value. Values: [paste]
Mark any statement you cannot match to the input above as NOT IN INPUT.
```

Status: UNTESTED.

## Prompt 80 (source: ch08-data-and-reporting.md)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Create a one-page monthly report from these approved figures. Sections: Headline figures, Change against last month (with arithmetic), Three points for discussion. Use only these figures. Figures: [paste]
Mark any statement you cannot match to the input above as NOT IN INPUT.
```

Status: UNTESTED.

## Prompt 81 (source: ch08-data-and-reporting.md)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Review these spreadsheet formulas. List any that: reference a blank cell, contain a typed-in number, or use a range that differs from neighbouring formulas. For each, give the cell and the reason. Formulas: [paste]
Mark any statement you cannot match to the input above as NOT IN INPUT.
```

Status: UNTESTED.

## Prompt 82 (source: ch09-automation-and-integration.md)

```
Design an automation card for a form-to-spreadsheet intake. Fields: [list]. Required fields: [list]. Allowed values: [list]. Output sections: Trigger, Check, Action, Exception route, Log. Flag any step that writes customer data.
Use synthetic or redacted data only: remove names, contact details and account numbers first.
```

Status: UNTESTED.

## Prompt 83 (source: ch09-automation-and-integration.md)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Classify this message into one category from: [list]. If unsure, choose TRIAGE. Give the one-line reason. Do not write a reply. Message: [paste]
Mark any statement you cannot match to the input above as NOT IN INPUT.
```

Status: UNTESTED.

## Prompt 84 (source: ch09-automation-and-integration.md)

```
Write a reminder message under 40 words for this deadline. Use only these facts: item [name], owner [name], due date [date exactly as recorded]. Do not add urgency wording beyond the facts.
Use synthetic or redacted data only: remove names, contact details and account numbers first.
```

Status: UNTESTED.

## Prompt 85 (source: ch09-automation-and-integration.md)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
List the placeholders in this template and the record field each should use. Flag any placeholder with no matching field as MISSING. Do not fill any value. Template: [paste] Fields: [list]
Mark any statement you cannot match to the input above as NOT IN INPUT.
```

Status: UNTESTED.

## Prompt 86 (source: ch09-automation-and-integration.md)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Classify each alert as CRITICAL, REVIEW or IGNORE using only these rules: [paste]. For each, give the rule number used. If no rule applies, choose REVIEW. Alerts: [paste]
Mark any statement you cannot match to the input above as NOT IN INPUT.
Return the answer as short labelled sections, in plain text.
```

Status: UNTESTED.

## Prompt 87 (source: ch09-automation-and-integration.md)

```
Design an approval chain for this action: [describe]. For each step: approver role, time limit, escalation if time passes. Rule: the requester cannot approve their own request. Do not name individuals.
Use synthetic or redacted data only: remove names, contact details and account numbers first.
Return the answer as short labelled sections, in plain text.
```

Status: UNTESTED.

## Prompt 88 (source: ch09-automation-and-integration.md)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Write an error alert design for this automation: [describe]. Include: failure conditions, alert recipient role, alert message template under 40 words, first action for the recipient. Do not invent failure conditions not described.
```

Status: UNTESTED.

## Prompt 89 (source: ch09-automation-and-integration.md)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
For these systems and data: [list], create a backup checklist: system, data to back up, frequency, where stored (TO CONFIRM), restore test date. Do not include any credential. List anything unclear under TO CONFIRM.
Mark any statement you cannot match to the input above as NOT IN INPUT.
```

Status: UNTESTED.

## Prompt 90 (source: ch09-automation-and-integration.md)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
For this workflow: [describe trigger and actions], write test cases in a table: case, input, expected result. Include a normal case, a missing field, a duplicate, and a case that must go to a human. Do not run anything.
Mark any statement you cannot match to the input above as NOT IN INPUT.
```

Status: UNTESTED.

## Prompt 91 (source: ch09-automation-and-integration.md)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Create a one-page workflow card from this description: [paste]. Headings: Purpose, Owner, Trigger, Steps, Approval points, Data used, Log location, How to switch off. Mark any unknown item as TO CONFIRM.
```

Status: UNTESTED.

## Prompt 92 (source: ch10-strategy-and-planning.md)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Using only the copied lines below (with URLs and dates), build a comparison table: competitor, feature, what the page states. Mark anything not stated as NOT STATED. Do not add any information from memory. Copied lines: [paste]
```

Status: UNTESTED.

## Prompt 93 (source: ch10-strategy-and-planning.md)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
From these notes, build a SWOT. Each point must include the line number of the note it comes from. Do not add points without a note. Notes: [paste]
```

Status: UNTESTED.

## Prompt 94 (source: ch10-strategy-and-planning.md)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Design a pricing test: current price [amount], test price [amount], sample rule [describe]. Output: hypothesis, measures, duration, stop rule written before start, and what is not measured. Do not predict the result.
Mark any statement you cannot match to the input above as NOT IN INPUT.
```

Status: UNTESTED.

## Prompt 95 (source: ch10-strategy-and-planning.md)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Draft three objectives from these priorities: [paste]. For each, two key results with a number, a unit and a due date. Use last quarter's results only as given: [paste]. Do not invent targets; mark any target not supported as TO CONFIRM.
Return the answer as short labelled sections, in plain text.
```

Status: UNTESTED.

## Prompt 96 (source: ch10-strategy-and-planning.md)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
From these risks, create a register: risk, cause (from the description), likelihood, impact, owner (TO CONFIRM), mitigation (TO CONFIRM). Mark any rating you suggest as SUGGESTED. Risks: [paste]
Return the answer as short labelled sections, in plain text.
```

Status: UNTESTED.

## Prompt 97 (source: ch10-strategy-and-planning.md)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Write an interview guide of eight open questions to inform this decision: [describe]. Avoid leading questions. Do not ask for personal, health or financial data. Add a note on what each question tests.
Mark any statement you cannot match to the input above as NOT IN INPUT.
Return the answer as short labelled sections, in plain text.
```

Status: UNTESTED.

## Prompt 98 (source: ch10-strategy-and-planning.md)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Write a decision memo with headings: Decision needed, Options, Facts (each with its source), Risks, Recommendation (marked OWNER TO DECIDE), Date. Use only these facts: [paste].
Mark any statement you cannot match to the input above as NOT IN INPUT.
```

Status: UNTESTED.

## Prompt 99 (source: ch10-strategy-and-planning.md)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Order this backlog into quarters with an effort limit of [number] per quarter. Show the effort total per quarter. Do not schedule items without an estimate; list them as NO ESTIMATE. Backlog: [paste]
Mark any statement you cannot match to the input above as NOT IN INPUT.
```

Status: UNTESTED.

## Prompt 100 (source: ch10-strategy-and-planning.md)

```
Create a market-entry checklist for a small business selling to [market]. List the questions to answer in these areas: legal, tax, payments, language, delivery, support. Give answers only as TO RESEARCH. Do not state any legal or tax position.
Mark any statement you cannot match to the input above as NOT IN INPUT.
```

Status: UNTESTED.

## Prompt 101 (source: ch10-strategy-and-planning.md)

```
From these key measures and decisions for the year, write twelve review questions. Each question must refer to one input item by name. Do not write answers. Inputs: [paste]
Use synthetic or redacted data only: remove names, contact details and account numbers first.
Mark any statement you cannot match to the input above as NOT IN INPUT.
Return the answer as short labelled sections, in plain text.
```

Status: UNTESTED.

## Prompt 102 (source: ch12-testing-a-workflow.md)

```
Use synthetic or redacted data only. Do not use real names, contact details or account numbers.
I run this workflow: [describe the workflow in two sentences]. Write 20 invented test cases for it as a table with columns: Case number, Type, Input text, Expected result. Types and counts: 10 Normal, 4 Missing (the input does not contain the answer), 3 Edge, 3 Out of scope. Each input must be under 60 words. After the table, list any case where the expected result is a matter of judgement, so I can check it myself.
```

Status: UNTESTED.

## Prompt 103 (source: ch14-data-hygiene.md)

```
Use synthetic or redacted data only. This text was meant to be redacted before pasting: [paste the redacted text]. List every item that could still identify a person, a business or an account: names, contact details, numbers, addresses, job titles, rare details. Return a table with columns: Item, Reason. If you find none, write NONE FOUND. Do not rewrite the text. If you cannot tell whether an item identifies someone, list it and write UNSURE.
```

Status: UNTESTED.

## Prompt 104 (source: ch16-running-and-maintaining.md)

```
Use synthetic or redacted data only. From the workflow register below, list each workflow with its next test date, next spot-check date and owner. Return a table with columns: Workflow, Owner, Next test, Next spot check, Overdue (yes or no). Use only the dates in the register and today's date, [today's date]. If a date is missing, write MISSING and do not guess. Register: [paste]
```

Status: UNTESTED.

## Prompt 105 (source: ch17-adapting-and-writing-cards.md)

```
Use synthetic or redacted data only. Review the workflow card below against this list: trigger stated, steps numbered, check stated in terms of a source, one measure, prompt contains an input-safety line, a task limit, a source boundary, an output format and a verification rule. Return a table with columns: Item, Present (yes or no), Quote from the card, Gap. Do not rewrite the card. If an item is missing, write MISSING in the Quote column. Card: [paste]
```

Status: UNTESTED.
