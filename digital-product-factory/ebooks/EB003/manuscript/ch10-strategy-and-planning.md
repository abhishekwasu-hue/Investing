# Chapter 10: Strategy and Planning Workflows

Strategy workflows structure thinking: comparing options, testing ideas, planning a quarter and recording decisions. They do not replace your judgement or your market knowledge. Every output lists its inputs, and any claim about a competitor or market must be traced to a page you have read. This chapter completes the hundred workflows; Chapter 11 then joins them into chains.

## 91. Competitor comparison from pages you have read

**When:** you want to compare three competitors on defined features.
**Steps:** 1) Read each competitor's public page and copy the relevant lines with the URL and access date. 2) Ask for a table comparing only the copied lines. 3) Mark any feature not on the page as "not stated".
**Check:** every cell traces to a copied line; no competitor claim is added from memory.
**Measure:** number of competitor claims that were later found wrong.
**Prompt (untested in this environment):**
```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Using only the copied lines below (with URLs and dates), build a comparison table: competitor, feature, what the page states. Mark anything not stated as NOT STATED. Do not add any information from memory. Copied lines: [paste]
```

## 92. SWOT from owner notes

**When:** you want a structured view of the business before a planning session.
**Steps:** 1) Paste your notes. 2) Ask for a SWOT with each point tagged to a line in your notes. 3) Remove any point that has no tag.
**Check:** every point is traceable to your notes; opinions you did not write are removed.
**Measure:** number of planning actions that come from SWOT points, reviewed a quarter later.
**Prompt (untested in this environment):**
```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
From these notes, build a SWOT. Each point must include the line number of the note it comes from. Do not add points without a note. Notes: [paste]
```

## 93. Pricing experiment plan

**When:** you want to test a price change.
**Steps:** 1) Define the hypothesis, the price options and the sample rule. 2) Ask for a plan with the measures and the stop rule. 3) Run the test with the sample, and read results against the stop rule.
**Check:** the stop rule is written before the test starts.
**Measure:** conversion rate at each price over the test period.
**Prompt (untested in this environment):**
```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Design a pricing test: current price [amount], test price [amount], sample rule [describe]. Output: hypothesis, measures, duration, stop rule written before start, and what is not measured. Do not predict the result.
Mark any statement you cannot match to the input above as NOT IN INPUT.
```

## 94. Quarterly objectives draft

**When:** you set objectives each quarter.
**Steps:** 1) Paste the priorities and last quarter's results. 2) Ask for three objectives, each with two measurable key results. 3) Agree the final list with yourself or your team in writing.
**Check:** each objective links to a priority; key results include a number and a date.
**Measure:** share of key results met at quarter end.
**Prompt (untested in this environment):**
```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Draft three objectives from these priorities: [paste]. For each, two key results with a number, a unit and a due date. Use last quarter's results only as given: [paste]. Do not invent targets; mark any target not supported as TO CONFIRM.
Return the answer as short labelled sections, in plain text.
```

## 95. Risk register

**When:** you want to record and track business risks.
**Steps:** 1) Paste the risks you have noticed. 2) Ask for a register with likelihood (low, medium, high), impact (low, medium, high), owner and mitigation. 3) Owners confirm their rows.
**Check:** ratings come from your input; the tool does not rate risks unless you ask for a suggestion marked as such.
**Measure:** number of risks with a mitigation and an owner.
**Prompt (untested in this environment):**
```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
From these risks, create a register: risk, cause (from the description), likelihood, impact, owner (TO CONFIRM), mitigation (TO CONFIRM). Mark any rating you suggest as SUGGESTED. Risks: [paste]
Return the answer as short labelled sections, in plain text.
```

## 96. Customer interview guide

**When:** you want to learn from customers before a decision.
**Steps:** 1) State the decision you need to inform. 2) Ask for an interview guide of eight open questions. 3) Test the guide on one colleague before use.
**Check:** questions do not lead to a preferred answer; no question asks for personal or sensitive data.
**Measure:** number of decisions changed or confirmed after interviews.
**Prompt (untested in this environment):**
```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Write an interview guide of eight open questions to inform this decision: [describe]. Avoid leading questions. Do not ask for personal, health or financial data. Add a note on what each question tests.
Mark any statement you cannot match to the input above as NOT IN INPUT.
Return the answer as short labelled sections, in plain text.
```

## 97. Decision memo

**When:** a significant decision needs a written record.
**Steps:** 1) Paste the options and the facts. 2) Ask for a memo: decision needed, options, facts for each, risks, recommendation labelled as yours, date. 3) Sign and file the final memo.
**Check:** the recommendation is marked as the owner's decision; facts are cited to their sources.
**Measure:** share of decisions with a memo filed within a week.
**Prompt (untested in this environment):**
```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Write a decision memo with headings: Decision needed, Options, Facts (each with its source), Risks, Recommendation (marked OWNER TO DECIDE), Date. Use only these facts: [paste].
Mark any statement you cannot match to the input above as NOT IN INPUT.
```

## 98. Roadmap from a backlog

**When:** a backlog of ideas needs ordering into a plan.
**Steps:** 1) Paste the backlog with estimated effort and value you have assigned. 2) Ask for an ordering that respects the stated effort limit per quarter. 3) Review the ordering with your priorities.
**Check:** the sum of effort per quarter does not exceed the limit; items without an estimate are not scheduled.
**Measure:** share of planned items completed in the quarter.
**Prompt (untested in this environment):**
```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Order this backlog into quarters with an effort limit of [number] per quarter. Show the effort total per quarter. Do not schedule items without an estimate; list them as NO ESTIMATE. Backlog: [paste]
Mark any statement you cannot match to the input above as NOT IN INPUT.
```

## 99. Market-entry checklist

**When:** you consider selling in a new market.
**Steps:** 1) Ask for a checklist covering the questions to answer before entry: legal, tax, payments, language, delivery, support. 2) Assign each item to a researcher; send every legal and tax question to a qualified professional. 3) Record the source for each answer.
**Check:** the checklist is a list of questions, not answers; no legal or tax answer is taken from the tool.
**Measure:** number of checklist items with a sourced answer before entry.
**Prompt (untested in this environment):**
```
Create a market-entry checklist for a small business selling to [market]. List the questions to answer in these areas: legal, tax, payments, language, delivery, support. Give answers only as TO RESEARCH. Do not state any legal or tax position.
Mark any statement you cannot match to the input above as NOT IN INPUT.
```

## 100. Annual review questions

**When:** once a year.
**Steps:** 1) Paste the year's key measures and decisions. 2) Ask for twelve review questions based on them. 3) Answer each question in writing before the review meeting.
**Check:** each question refers to a measure or decision from the input.
**Measure:** number of questions answered in writing before the review.
**Prompt (untested in this environment):**
```
From these key measures and decisions for the year, write twelve review questions. Each question must refer to one input item by name. Do not write answers. Inputs: [paste]
Use synthetic or redacted data only: remove names, contact details and account numbers first.
Mark any statement you cannot match to the input above as NOT IN INPUT.
Return the answer as short labelled sections, in plain text.
```
