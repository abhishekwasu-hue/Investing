# Bonus Prompt Pack: 100 Practical AI Workflows for Business

Prompts from this book, reproduced for copying. Each prompt is **untested** unless the QA report records a test.

## P01 1. Inbox triage into five folders
```
Sort these email subject lines and first lines into five folders: Action today, Reply this week, Waiting on others, Reference, Ignore. Return a table with columns: Item number, Folder, Reason in under 10 words. If unsure, choose Action today and say why. Items: [paste]
```

## P02 2. Policy-based reply from a source note
```
Use only the policy text below. Write a reply to the customer question in under 100 words. If the policy does not answer the question, reply with "NOT COVERED: [question]" instead. Policy: [paste] Question: [paste]
```

## P03 3. Week calendar summary
```
Here are my calendar events for the week (plain text below). List: 1) day-by-day summary, 2) overlapping events, 3) total hours in meetings per day. Show arithmetic for totals. Events: [paste]
```

## P04 4. Meeting agenda from an open-issues list
```
Create a 45-minute meeting agenda from these open issues (owner and age given). Time boxes must total 45 minutes. Include every issue, either on the agenda or in a "Deferred" list with a reason. Issues: [paste]
```

## P05 5. Receipt list to reimbursement table
```
From the receipt list below, create a table: Date, Supplier, Amount, Purpose, Missing info. Add a total row with the arithmetic shown. Do not judge whether any expense is allowed. Receipts: [paste]
```

## P06 6. Contract clause finder with a legal flag
```
In the contract text below, find clauses about: payment terms, termination, liability limits, and governing law. For each: clause number, a verbatim quote of up to 40 words, and the words "FOR PROFESSIONAL REVIEW". Do not interpret or advise. Contract: [paste]
```

## P07 7. Job description from a role brief
```
Write a job description from this brief only: [paste five bullets]. Sections: Purpose, Responsibilities, Essential skills, Desirable skills, Working arrangement. Do not add requirements not in the brief. Use inclusive language and plain English.
```

## P08 8. File naming check
```
Our convention: YYYY-MM-DD_Client_Document-type_vN. Check each file name below. Return only the names that break the convention, with a suggested corrected name, and a note on any duplicate. Do not change anything. Names: [paste]
```

## P09 9. Recurring checklist generator
```
Create a monthly checklist for this task: [describe]. Each line: step, owner, due day of the month. Keep to the steps I described; list anything unclear under "To confirm".
```

## P10 10. Weekly admin digest
```
From the items below, produce a digest with three sections: Decisions needed, Deadlines (with dates as written), For information. Each line must reference the item number. Items: [paste]
```

## P11 11. Lead scoring from a fixed rubric
```
Score this enquiry on four criteria from the rubric below (0, 1 or 2 each). For each score, quote the words from the enquiry that justify it. If there is no evidence, score 0 and write "no evidence". Rubric: [paste]. Enquiry: [paste]
```

## P12 12. Proposal first draft from a scope template
```
Write a proposal from the scope template and client inputs below. Use only these. Keep the headings: Background, Scope, Exclusions, Timeline, Price (as given), Next step. If a field is missing, write "TO CONFIRM". Template: [paste] Inputs: [paste]
```

## P13 13. Objection notes from call notes
```
From the call notes below, group objections by theme. For each theme: the number of calls that raised it, and one short verbatim phrase. Do not create themes from single mentions unless marked "single mention". Notes: [paste]
```

## P14 14. Call summary and next steps
```
Summarise this call in five lines: context, customer need, agreed points, open questions, next steps with owners and dates. Only include what is in my notes. Notes: [paste]
```

## P15 15. Quote variant comparison
```
Compare these three quote options. Table: option name, included items, excluded items, total price (show the sum of items). Do not recommend an option. Options: [paste]
```

## P16 16. Win and loss reason coding
```
Code each deal's outcome reason using only this list: price, timing, fit, competitor, no response, other, unknown. For each, quote the note text that supports the code. Deals: [paste]
```

## P17 17. Re-engagement message for dormant leads
```
Write a re-engagement message under 70 words for this lead. Refer only to the original enquiry text below. Do not offer a discount or any term not listed. Enquiry: [paste]
```

## P18 18. Pitch in three lengths
```
Using only the approved facts below, write three pitches: 15 seconds, 60 seconds, 3 minutes. No claims beyond these facts. Facts: [paste]
```

## P19 19. Lead list tidy-up
```
Review this contact list (CSV). List possible duplicates as pairs of row numbers with the reason. Propose standard formats for names, phone numbers and emails. Change nothing. List: [paste]
```

## P20 20. Case-study outline from a project record
```
Create a case-study outline from this project record: Challenge, Approach, Work done, Results, Client quote. For Results and Client quote, write "PLACEHOLDER: [what is needed]" unless the record contains the figure or quote. Record: [paste]
```

## P21 21. Blog outline from a keyword brief
```
Create an article outline using these keywords and key points only: Keywords: [paste]. Key points: [paste]. Give 5–7 headings with two sub-points each. Do not add facts. Mark any heading that has no supplied point as "NEEDS POINT".
```

## P22 22. Product description from a specification sheet
```
Write a product description of 60–90 words from this specification sheet only. Use plain language. Every number must appear exactly as in the sheet. No superlatives. Sheet: [paste]
```

## P23 23. Social posts from one update
```
From this update, write three posts: a 280-character post, a 120-word post, and a single-sentence caption. Use only facts in the update. Update: [paste]
```

## P24 24. Newsletter draft from an update list
```
Draft a newsletter with these sections in order: Opening (2 sentences), Updates (one paragraph per item), Next date. Use only the items below with their dates. Items: [paste]
```

## P25 25. Ad copy variants within limits
```
Write 5 headlines (max 30 characters each) and 5 descriptions (max 90 characters each) for this offer. Use only these facts: [paste]. Count the characters for each line and show the count.
```

## P26 26. Keyword relevance check
```
I sell: [one-sentence description]. For each keyword below, mark RELEVANT, UNCLEAR or IRRELEVANT, with a one-line reason. Do not add search volumes or costs. Keywords: [paste]
```

## P27 27. Image alt text
```
Write alt text of up to 125 characters for each image description below. Describe only what the description states. Do not add interpretation. Descriptions: [paste]
```

## P28 28. Landing page section rewrite
```
Rewrite this section to half its length. List the facts in the original first, then write the rewrite using every listed fact and no new facts. Section: [paste]
```

## P29 29. Review response drafts
```
Write a reply to this review in under 80 words. Thank the reviewer. If a concern is raised, refer to this policy only: [paste policy or NONE]. Do not admit fault or offer compensation unless the policy says so. Review: [paste]
```

## P30 30. Campaign results summary
```
From these campaign figures, produce: cost per click, click-through rate, cost per enquiry (show arithmetic). If a figure is missing, write "MISSING". Do not compare with any benchmark. Figures: [paste]
```

## P31 31. FAQ from ticket themes
```
From these anonymised ticket summaries, group the questions by theme and give the count for each. Count only what is listed. Do not write answers. Tickets: [paste]
```

## P32 32. Order status reply from tracking facts
```
Write a reply under 80 words using only these order fields: [paste]. If expected date is blank, say it is not yet confirmed. Do not estimate any date.
```

## P33 33. Return request triage
```
Policy: [paste]. Request: [paste]. Classify as ELIGIBLE, NOT ELIGIBLE or NEEDS REVIEW. Cite the policy line you used. If the policy does not cover the case, choose NEEDS REVIEW.
```

## P34 34. Complaint acknowledgement
```
Write a complaint acknowledgement under 70 words. Confirm receipt, name our response standard of [time], and say a team member will contact them. Do not promise any outcome. Complaint: [paste]
```

## P35 35. Chat handoff summary
```
Create a handoff note from this transcript with four lines: Issue, Tried so far, Customer wants, Promises made (quote the exact words). Add nothing not in the transcript. Transcript: [paste]
```

## P36 36. Survey comment coding
```
Code each comment with one code from this list only: delivery, product, price, staff, website, other, uncoded. Give the comment number and the phrase that supports the code. Comments: [paste]
```

## P37 37. Refund policy explainer
```
Explain this refund policy in plain English in under 150 words. List each condition as a bullet. Add no conditions that are not written in the policy. Policy: [paste]
```

## P38 38. Appointment rescheduling message
```
Write a rescheduling message under 60 words. Original time: [paste exactly]. Proposed time: [paste exactly, with time zone]. Ask the customer to reply to confirm. Do not confirm the change yourself.
```

## P39 39. Escalation summary for a manager
```
Summarise this case in five lines: what happened (dates and facts only), what the customer asked for, what we offered, a suggested risk level (low, medium, high) with one reason, and the next step. Thread: [paste]
```

## P40 40. Post-purchase guide
```
Create a one-page setup guide with numbered steps from these manual sections only. Keep every safety warning exactly as written. Mark any step that is missing from the manual as "NOT IN MANUAL". Sections: [paste]
```

## P41 41. Invoice-to-purchase-order match
```
Compare these invoice lines with the purchase order lines. For each item: MATCHED, QUANTITY DIFFERS or PRICE DIFFERS, with both values and the difference (show arithmetic). Invoice: [paste] Purchase order: [paste]
```

## P42 42. Payment reminder schedule
```
Write three payment reminders for invoice [number], amount [amount and currency], due [date]. Stage 1 friendly (after 1 day), Stage 2 firm (after 7 days), Stage 3 final notice (after 14 days). Under 80 words each. Do not add late fees or interest unless these terms say so: [paste or NONE].
```

## P43 43. Expense category suggestions for a bookkeeper
```
Chart of accounts: [paste list]. For each supplier below, suggest one account from the list with High, Medium or Low confidence and a 10-word reason. Do not decide tax treatment. Suppliers: [paste]
```

## P44 44. Monthly variance explanation
```
Budget and actual by line (table below). List the three largest variances (actual minus budget) with the arithmetic. For each, write "CAUSE: OWNER TO CONFIRM". Do not speculate about causes. Table: [paste]
```

## P45 45. Cash-flow scenario table
```
Here is my monthly cash table (below). Create two scenarios: (A) one customer pays 30 days late, (B) a cost rises by 10%. For each scenario, give closing cash for each month with arithmetic. Table: [paste]
```

## P46 46. Quote margin check
```
Quoted price: [amount]. Direct costs: [list with amounts]. Calculate total direct cost, gross margin amount, and gross margin percentage (show arithmetic). State BELOW FLOOR if the margin is under [your floor]%. Do not suggest a price.
```

## P47 47. Payment run checklist
```
From this payment list, produce a verification checklist: each invoice matched to an approved record, each amount confirmed, each bank detail confirmed by a separate channel, and a total with arithmetic. Do not approve any payment. List: [paste]
```

## P48 48. Receipt data to table
```
Extract from each receipt: date, supplier name, net amount, tax amount, total. If a field is missing, write "?". Add a column "Check" showing YES if net + tax = total, otherwise NO. Receipts: [paste]
```

## P49 49. Budget template variance
```
From this budget sheet data, state the total budget, total actual and total variance, with arithmetic shown. Name any line where actual exceeds budget by more than 10%. Data: [paste]
```

## P50 50. Subscription audit list
```
From these recurring charges, list each with monthly amount, annual amount (monthly times 12), and a blank column "Still used?". Add a total of annual amounts with arithmetic. Charges: [paste]
```

## P51 51. Reorder point check
```
For each item, calculate reorder point = (average weekly use × lead time in weeks) + safety stock (given). Show arithmetic. Flag items where on-hand is at or below the reorder point. Items: [paste]. Mark missing values as MISSING.
```

## P52 52. Supplier comparison table
```
Compare these supplier quotes for an order of [quantity] units. For each: unit price, order total (unit price × quantity), delivery days, minimum order met (yes/no). Show arithmetic. Do not rank on quality. Quotes: [paste]
```

## P53 53. Stocktake discrepancy report
```
For each item: system quantity, counted quantity, difference (counted minus system), unit cost, value of difference (difference × unit cost). Show arithmetic and total. Flag differences above [threshold]. Data: [paste]
```

## P54 54. Production schedule from orders
```
Schedule these orders on a line with capacity [units per day]. Keep each day within capacity. Meet each due date where possible; list any order that cannot be met with the reason. Orders: [paste]
```

## P55 55. Delivery exceptions log
```
Convert these delivery exception notes into a log with columns: Date, Order, Exception type (damaged, missing, late, wrong item, other), Action taken, Open or closed. Do not infer causes. Notes: [paste]
```

## P56 56. Work instruction with photo list
```
Turn these observed steps into a numbered work instruction. After each step, add "PHOTO: [what the photo should show]". Do not add steps. Observed steps: [paste]
```

## P57 57. Quality check sheet
```
Create a quality check sheet from these inspection points: [paste]. Columns: Point, Standard, Pass (tick), Fail (tick), Notes. Do not add points that are not in the list.
```

## P58 58. Shipping address validation
```
Check these shipping addresses for missing fields (street, city, postal code, country) and format issues. List each problem by row number. Do not correct or complete any address. Addresses: [paste]
```

## P59 59. Returned items routing
```
Route each returned item to RESALE, REPAIR or DISPOSE using only the condition note. Give the reason in under 12 words. If the note is unclear, write UNCLEAR. Notes: [paste]
```

## P60 60. Supplier scorecard
```
For each supplier: on-time rate (on-time deliveries divided by total deliveries) and defect rate (defective units divided by total units), with arithmetic. Mark "small sample" when total deliveries are under 10. Data: [paste]
```

## P61 61. Onboarding checklist
```
Create an onboarding checklist for a new team member. Use only these steps: [paste]. Columns: Day, Step, Owner, Done (tick). Mark any legal or payroll step as "PROFESSIONAL REVIEW".
```

## P62 62. Interview question bank
```
Write six interview questions for this job description. Each question must link to one listed responsibility. Do not ask about personal characteristics, family, health, age or religion. Job description: [paste]
```

## P63 63. Shift handover note
```
From this shift log, write a handover note with three sections: Done, Open (with owner and time), Attention first. Do not omit any open item. Log: [paste]
```

## P64 64. Training quiz from an SOP
```
Write ten multiple-choice questions from this SOP. For each: question, four options, correct answer, and the SOP sentence (quoted) that supports it. SOP: [paste]
```

## P65 65. Goal drafting for a development plan
```
Draft three development goals for the next quarter from these priorities: [paste]. Each goal: statement, measure, due date. Do not write any performance rating or judgement about the person.
```

## P66 66. Leave request tracker
```
Create a table of these leave requests: name, start, end, working days (count Monday to Friday only). List any date where more than [number] people are absent. Do not approve any request. Requests: [paste]
```

## P67 67. Policy question answering with citation
```
Answer this question using only the handbook section below. Quote the sentence you rely on. If the section does not answer it, write "NOT COVERED". Question: [paste]. Section: [paste]
```

## P68 68. Internal announcement
```
Write an internal announcement under 150 words. Sections: What changes, Why, Effective date, What you need to do. Use only these facts: [paste].
```

## P69 69. Recognition message
```
Write a recognition message under 60 words for this result. Name the action and the result exactly as recorded. Do not add any praise not supported by the record. Record: [paste]
```

## P70 70. Skills matrix
```
Build a skills matrix from this input: tasks in rows, people in columns, levels given as TRAINED, ALONE, TEACH, or blank. Count how many tasks have only one person at ALONE or TEACH. Input: [paste]
```

## P71 71. Explain a spreadsheet formula
```
Explain this spreadsheet formula in plain English, step by step. Then show it working on this example row: [paste values]. Show the result and the arithmetic. Formula: [paste]
```

## P72 72. Pivot summary request with checks
```
Describe a pivot table with rows [field], columns [field], values [sum of field]. Add a check formula that compares the grand total with the raw column total and shows the difference. Headers and sample rows: [paste]
```

## P73 73. Dashboard narrative
```
From these metrics (current and previous), write three sentences: the largest percentage change (show arithmetic), the metric that most needs attention, and one question for the team. Do not state causes. Metrics: [paste]
```

## P74 74. Data cleaning rules
```
From this sample and the target formats below, write numbered cleaning rules (for example: trim spaces, convert dates to YYYY-MM-DD, treat duplicate rows by rule). Do not apply the rules. Sample: [paste]. Targets: [paste]
```

## P75 75. Survey result summary
```
From these response counts (per option, with total responses), calculate each percentage to one decimal place and show the arithmetic. State the base in each sentence. Counts: [paste]
```

## P76 76. KPI definition sheet
```
For each KPI below, write a definition sheet entry: name, formula in words, data source, owner (write OWNER TO CONFIRM), update frequency (write TO CONFIRM). KPIs: [paste]
```

## P77 77. Data dictionary draft
```
Draft a data dictionary from these column names and sample values. For each column: name, likely meaning labelled INFERRED, data type, one example value. Do not present any meaning as confirmed. Columns and sample: [paste]
```

## P78 78. Anomaly listing for review
```
Calculate the average of these values. List each value that differs from the average by more than [threshold] percent, with the date and the arithmetic. Do not remove or correct any value. Values: [paste]
```

## P79 79. One-page management report
```
Create a one-page monthly report from these approved figures. Sections: Headline figures, Change against last month (with arithmetic), Three points for discussion. Use only these figures. Figures: [paste]
```

## P80 80. Formula review
```
Review these spreadsheet formulas. List any that: reference a blank cell, contain a typed-in number, or use a range that differs from neighbouring formulas. For each, give the cell and the reason. Formulas: [paste]
```

## P81 81. Form-to-spreadsheet intake with validation
```
Design an automation card for a form-to-spreadsheet intake. Fields: [list]. Required fields: [list]. Allowed values: [list]. Output sections: Trigger, Check, Action, Exception route, Log. Flag any step that writes customer data.
```

## P82 82. Message routing by category with approval
```
Classify this message into one category from: [list]. If unsure, choose TRIAGE. Give the one-line reason. Do not write a reply. Message: [paste]
```

## P83 83. Scheduled reminders
```
Write a reminder message under 40 words for this deadline. Use only these facts: item [name], owner [name], due date [date exactly as recorded]. Do not add urgency wording beyond the facts.
```

## P84 84. Document generation from a template
```
List the placeholders in this template and the record field each should use. Flag any placeholder with no matching field as MISSING. Do not fill any value. Template: [paste] Fields: [list]
```

## P85 85. Webhook notification triage
```
Classify each alert as CRITICAL, REVIEW or IGNORE using only these rules: [paste]. For each, give the rule number used. If no rule applies, choose REVIEW. Alerts: [paste]
```

## P86 86. Approval chain design
```
Design an approval chain for this action: [describe]. For each step: approver role, time limit, escalation if time passes. Rule: the requester cannot approve their own request. Do not name individuals.
```

## P87 87. Error alert design
```
Write an error alert design for this automation: [describe]. Include: failure conditions, alert recipient role, alert message template under 40 words, first action for the recipient. Do not invent failure conditions not described.
```

## P88 88. Backup checklist
```
For these systems and data: [list], create a backup checklist: system, data to back up, frequency, where stored (TO CONFIRM), restore test date. Do not include any credential. List anything unclear under TO CONFIRM.
```

## P89 89. Test cases for a workflow
```
For this workflow: [describe trigger and actions], write test cases in a table: case, input, expected result. Include a normal case, a missing field, a duplicate, and a case that must go to a human. Do not run anything.
```

## P90 90. Workflow documentation card
```
Create a one-page workflow card from this description: [paste]. Headings: Purpose, Owner, Trigger, Steps, Approval points, Data used, Log location, How to switch off. Mark any unknown item as TO CONFIRM.
```

## P91 91. Competitor comparison from pages you have read
```
Using only the copied lines below (with URLs and dates), build a comparison table: competitor, feature, what the page states. Mark anything not stated as NOT STATED. Do not add any information from memory. Copied lines: [paste]
```

## P92 92. SWOT from owner notes
```
From these notes, build a SWOT. Each point must include the line number of the note it comes from. Do not add points without a note. Notes: [paste]
```

## P93 93. Pricing experiment plan
```
Design a pricing test: current price [amount], test price [amount], sample rule [describe]. Output: hypothesis, measures, duration, stop rule written before start, and what is not measured. Do not predict the result.
```

## P94 94. Quarterly objectives draft
```
Draft three objectives from these priorities: [paste]. For each, two key results with a number, a unit and a due date. Use last quarter's results only as given: [paste]. Do not invent targets; mark any target not supported as TO CONFIRM.
```

## P95 95. Risk register
```
From these risks, create a register: risk, cause (from the description), likelihood, impact, owner (TO CONFIRM), mitigation (TO CONFIRM). Mark any rating you suggest as SUGGESTED. Risks: [paste]
```

## P96 96. Customer interview guide
```
Write an interview guide of eight open questions to inform this decision: [describe]. Avoid leading questions. Do not ask for personal, health or financial data. Add a note on what each question tests.
```

## P97 97. Decision memo
```
Write a decision memo with headings: Decision needed, Options, Facts (each with its source), Risks, Recommendation (marked OWNER TO DECIDE), Date. Use only these facts: [paste].
```

## P98 98. Roadmap from a backlog
```
Order this backlog into quarters with an effort limit of [number] per quarter. Show the effort total per quarter. Do not schedule items without an estimate; list them as NO ESTIMATE. Backlog: [paste]
```

## P99 99. Market-entry checklist
```
Create a market-entry checklist for a small business selling to [market]. List the questions to answer in these areas: legal, tax, payments, language, delivery, support. Give answers only as TO RESEARCH. Do not state any legal or tax position.
```

## P100 100. Annual review questions
```
From these key measures and decisions for the year, write twelve review questions. Each question must refer to one input item by name. Do not write answers. Inputs: [paste]
```
