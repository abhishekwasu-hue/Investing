# Chapter 1: Admin and Office Workflows

Administrative work is repetitive, easy to delay and easy to get slightly wrong. The workflows in this chapter reduce the effort of inbox handling, filing, scheduling and document preparation. Every one ends with a human check, because an administrative error can reach a client, a supplier or a tax file before anyone notices it.

## 1. Inbox triage into five folders

**When:** the inbox holds more than fifty unsorted messages at the start of the day.
**Steps:** 1) Paste the subject lines and first two lines of each message (remove personal details). 2) Assign each message to one of five folders: Action today, Reply this week, Waiting on others, Reference, Ignore. 3) Review the Action today folder yourself before opening anything else.
**Check:** no message from a customer or supplier is placed in Ignore without you reading it.
**Measure:** minutes from opening the inbox to the first completed action.
**Prompt (untested in this environment):**
```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Sort these email subject lines and first lines into five folders: Action today, Reply this week, Waiting on others, Reference, Ignore. Return a table with columns: Item number, Folder, Reason in under 10 words. If unsure, choose Action today and say why. Items: [paste]
Mark any statement you cannot match to the input above as NOT IN INPUT.
```

## 2. Policy-based reply from a source note

**When:** a customer asks a question that a written policy answers.
**Steps:** 1) Paste the policy paragraph only. 2) Ask for a reply that uses only that paragraph. 3) Send after confirming the policy is current.
**Check:** every fact in the reply appears in the pasted policy; the policy date is checked.
**Measure:** minutes per reply, and the number of follow-up questions from the same customer.
**Prompt (untested in this environment):**
```
Use only the policy text below. Write a reply to the customer question in under 100 words. If the policy does not answer the question, reply with "NOT COVERED: [question]" instead. Policy: [paste] Question: [paste]
Use synthetic or redacted data only: remove names, contact details and account numbers first.
Mark any statement you cannot match to the input above as NOT IN INPUT.
```

## 3. Week calendar summary

**When:** every Monday before the first meeting.
**Steps:** 1) Export the calendar events for the week as plain text (title, start, end, location). 2) Ask for a day-by-day summary and a list of clashes. 3) Confirm each clash manually before moving anything.
**Check:** the total meeting hours match the export.
**Measure:** minutes spent on weekly planning, before and after.
**Prompt (untested in this environment):**
```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Here are my calendar events for the week (plain text below). List: 1) day-by-day summary, 2) overlapping events, 3) total hours in meetings per day. Show arithmetic for totals. Events: [paste]
```

## 4. Meeting agenda from an open-issues list

**When:** a recurring meeting needs a fixed agenda.
**Steps:** 1) Paste the open issues with owner and age. 2) Ask for an agenda with time boxes that sum to the meeting length. 3) Edit the order yourself based on priority.
**Check:** time boxes sum to the meeting length; every open issue is on the agenda or marked deferred.
**Measure:** number of open issues older than 30 days.
**Prompt (untested in this environment):**
```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Create a 45-minute meeting agenda from these open issues (owner and age given). Time boxes must total 45 minutes. Include every issue, either on the agenda or in a "Deferred" list with a reason. Issues: [paste]
Mark any statement you cannot match to the input above as NOT IN INPUT.
```

## 5. Receipt list to reimbursement table

**When:** an employee or owner has a folder of receipts to submit.
**Steps:** 1) Type each receipt's date, supplier, amount and purpose from the image. 2) Ask for a table with totals. 3) Check each total against the receipts.
**Check:** the sum equals the total you calculate yourself; any receipt without a purpose is flagged. This workflow does not decide whether an expense is deductible.
**Measure:** minutes per month spent on reimbursements.
**Prompt (untested in this environment):**
```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
From the receipt list below, create a table: Date, Supplier, Amount, Purpose, Missing info. Add a total row with the arithmetic shown. Do not judge whether any expense is allowed. Receipts: [paste]
Mark any statement you cannot match to the input above as NOT IN INPUT.
```

## 6. Contract clause finder with a legal flag

**When:** you need to locate clauses on payment, termination or liability in a contract you have been given.
**Steps:** 1) Paste the contract text. 2) Ask for the clause numbers and short quotes for each topic. 3) Pass every located clause to a qualified professional before relying on it.
**Check:** every quote appears word-for-word in the contract. Output is a finding list, not advice.
**Measure:** minutes to locate clauses before a lawyer review.
**Prompt (untested in this environment):**
```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
In the contract text below, find clauses about: payment terms, termination, liability limits, and governing law. For each: clause number, a verbatim quote of up to 40 words, and the words "FOR PROFESSIONAL REVIEW". Do not interpret or advise. Contract: [paste]
```

## 7. Job description from a role brief

**When:** you are recruiting for a defined role.
**Steps:** 1) Write the role brief in five bullets: purpose, main tasks, required skills, location and hours, and pay range (if set). 2) Ask for a draft description with those facts only. 3) Remove any requirement you cannot justify from the work.
**Check:** no requirement is added that is not in the brief; the pay range matches your approved figure.
**Measure:** days from brief to published advert.
**Prompt (untested in this environment):**
```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Write a job description from this brief only: [paste five bullets]. Sections: Purpose, Responsibilities, Essential skills, Desirable skills, Working arrangement. Do not add requirements not in the brief. Use inclusive language and plain English.
```

## 8. File naming check

**When:** a shared folder has inconsistent file names.
**Steps:** 1) Paste the file names. 2) Ask for a list of files that break your convention, with a suggested name. 3) Rename files yourself after checking the suggestions.
**Check:** no file is renamed without checking its content; duplicates are listed, not deleted.
**Measure:** number of files that do not match the convention per month.
**Prompt (untested in this environment):**
```
Our convention: YYYY-MM-DD_Client_Document-type_vN. Check each file name below. Return only the names that break the convention, with a suggested corrected name, and a note on any duplicate. Do not change anything. Names: [paste]
Use synthetic or redacted data only: remove names, contact details and account numbers first.
```

## 9. Recurring checklist generator

**When:** a task repeats monthly and is often forgotten.
**Steps:** 1) Describe the task in your own words. 2) Ask for a checklist with an owner and a due day. 3) Keep the checklist in the place where you already work.
**Check:** every step is one you actually perform; the list matches your real process, not a generic one.
**Measure:** number of late monthly tasks per quarter.
**Prompt (untested in this environment):**
```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Create a monthly checklist for this task: [describe]. Each line: step, owner, due day of the month. Keep to the steps I described; list anything unclear under "To confirm".
Mark any statement you cannot match to the input above as NOT IN INPUT.
```

## 10. Weekly admin digest

**When:** you receive many forwarded updates and need one summary.
**Steps:** 1) Paste the forwarded items (remove personal data). 2) Ask for a digest of decisions needed, deadlines and information only. 3) Act on each decision item yourself.
**Check:** each digest line quotes or references its source item.
**Measure:** minutes spent reading forwarded items per week.
**Prompt (untested in this environment):**
```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
From the items below, produce a digest with three sections: Decisions needed, Deadlines (with dates as written), For information. Each line must reference the item number. Items: [paste]
Mark any statement you cannot match to the input above as NOT IN INPUT.
```
