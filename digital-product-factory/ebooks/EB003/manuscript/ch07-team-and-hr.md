# Chapter 7: Team and HR Workflows

Team workflows support onboarding, training, handovers and communication. They concern people, so they are drafted for review, never automated into decisions about pay, performance or employment status. Local employment rules differ widely; take professional advice before any step that affects an employee's contract, leave or pay.

## 61. Onboarding checklist

**When:** a new team member starts.
**Steps:** 1) List your onboarding steps and owners. 2) Ask for a checklist with a day for each step. 3) Owner signs off each completed step.
**Check:** only steps from your list appear; legal or payroll forms are listed as "PROFESSIONAL REVIEW" if not provided.
**Measure:** days from start date to full access and completed training.
**Prompt (untested in this environment):**
```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Create an onboarding checklist for a new team member. Use only these steps: [paste]. Columns: Day, Step, Owner, Done (tick). Mark any legal or payroll step as "PROFESSIONAL REVIEW".
```

## 62. Interview question bank

**When:** you recruit for a role with a defined job description.
**Steps:** 1) Paste the job description. 2) Ask for questions linked to each responsibility. 3) Remove any question about personal characteristics, age, family, health or religion.
**Check:** every question relates to a listed responsibility; no protected characteristic is asked about.
**Measure:** interview scores consistency between interviewers (agreement on the same candidate).
**Prompt (untested in this environment):**
```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Write six interview questions for this job description. Each question must link to one listed responsibility. Do not ask about personal characteristics, family, health, age or religion. Job description: [paste]
Mark any statement you cannot match to the input above as NOT IN INPUT.
Return the answer as short labelled sections, in plain text.
```

## 63. Shift handover note

**When:** one person hands work to another at a shift change.
**Steps:** 1) Paste the shift log. 2) Ask for a handover note: open items, what was done, what needs attention first. 3) The outgoing person checks the note before leaving.
**Check:** every open item comes from the log; no item is removed without a status.
**Measure:** number of issues reported late after handover.
**Prompt (untested in this environment):**
```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
From this shift log, write a handover note with three sections: Done, Open (with owner and time), Attention first. Do not omit any open item. Log: [paste]
Mark any statement you cannot match to the input above as NOT IN INPUT.
```

## 64. Training quiz from an SOP

**When:** staff must check understanding of a procedure.
**Steps:** 1) Paste the SOP. 2) Ask for ten questions with answers, each based on a sentence in the SOP. 3) Test two questions with a staff member before use.
**Check:** each answer quotes the SOP sentence it relies on.
**Measure:** average quiz score and the most-missed question each month.
**Prompt (untested in this environment):**
```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Write ten multiple-choice questions from this SOP. For each: question, four options, correct answer, and the SOP sentence (quoted) that supports it. SOP: [paste]
Mark any statement you cannot match to the input above as NOT IN INPUT.
Return the answer as short labelled sections, in plain text.
```

## 65. Goal drafting for a development plan

**When:** a team member wants clear goals for the next quarter.
**Steps:** 1) Paste the agreed priorities for the role. 2) Ask for three goals in a measurable format, each with a measure and a date. 3) The manager and the team member agree the final wording.
**Check:** each goal links to an agreed priority; no performance rating is drafted.
**Measure:** share of goals completed by the due date.
**Prompt (untested in this environment):**
```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Draft three development goals for the next quarter from these priorities: [paste]. Each goal: statement, measure, due date. Do not write any performance rating or judgement about the person.
Mark any statement you cannot match to the input above as NOT IN INPUT.
Return the answer as short labelled sections, in plain text.
```

## 66. Leave request tracker

**When:** leave requests are scattered across messages.
**Steps:** 1) Paste the requests (names and dates only). 2) Ask for a table of dates and a clash check against team coverage rules you provide. 3) Manager approves each request.
**Check:** clashes are listed for the manager; no leave is approved by the tool.
**Measure:** number of requests resolved within your standard time.
**Prompt (untested in this environment):**
```
Create a table of these leave requests: name, start, end, working days (count only these working days: [list your working days]). List any date where more than [number] people are absent. Do not approve any request. Requests: [paste]
Use synthetic or redacted data only: remove names, contact details and account numbers first.
Mark any statement you cannot match to the input above as NOT IN INPUT.
```

## 67. Policy question answering with citation

**When:** team members ask questions the handbook answers.
**Steps:** 1) Paste the handbook section. 2) Ask for an answer that quotes the section. 3) If the section does not answer, the answer says so and the question goes to the owner.
**Check:** every answer quotes the handbook; "NOT COVERED" is allowed.
**Measure:** repeated questions on the same policy per quarter.
**Prompt (untested in this environment):**
```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Answer this question using only the handbook section below. Quote the sentence you rely on. If the section does not answer it, write "NOT COVERED". Question: [paste]. Section: [paste]
Return the answer as short labelled sections, in plain text.
```

## 68. Internal announcement

**When:** you need to tell the team about a change.
**Steps:** 1) Paste the change facts and the effective date. 2) Ask for an announcement under 150 words with what changes, why, and what staff must do. 3) Send after the manager's check.
**Check:** the date and any action are copied exactly from the facts.
**Measure:** number of follow-up questions on the change within a week.
**Prompt (untested in this environment):**
```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Write an internal announcement under 150 words. Sections: What changes, Why, Effective date, What you need to do. Use only these facts: [paste].
Mark any statement you cannot match to the input above as NOT IN INPUT.
```

## 69. Recognition message

**When:** a team member achieves a result you want to recognise.
**Steps:** 1) Paste the result as you observed it. 2) Ask for a short message that names the action and the result. 3) Add one personal sentence yourself.
**Check:** the result matches the record; no praise for something not in the record.
**Measure:** number of recognition messages sent per month (a measure of practice, not of performance).
**Prompt (untested in this environment):**
```
Write a recognition message under 60 words for this result. Name the action and the result exactly as recorded. Do not add any praise not supported by the record. Record: [paste]
Use synthetic or redacted data only: remove names, contact details and account numbers first.
```

## 70. Skills matrix

**When:** you need to see who can cover which task.
**Steps:** 1) List tasks and team members. 2) Ask for a matrix with a level (trained, can do alone, can teach) for each cell, from your input. 3) Use the matrix to plan cover.
**Check:** cells come from your input only; blanks stay blank.
**Measure:** number of tasks with only one trained person (target: none for critical tasks).
**Prompt (untested in this environment):**
```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Build a skills matrix from this input: tasks in rows, people in columns, levels given as TRAINED, ALONE, TEACH, or blank. Count how many tasks have only one person at ALONE or TEACH. Input: [paste]
Mark any statement you cannot match to the input above as NOT IN INPUT.
```
