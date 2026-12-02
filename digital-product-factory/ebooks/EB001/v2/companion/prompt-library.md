# AI Prompt Library — Using AI in Your Small Business (V2.0)

**Testing status: every prompt in this library is UNTESTED.** The prompts were drafted for this edition. No model endpoint was reachable from the production environment, so no output was produced or evaluated. The Prompt Testing Tracker in the toolkit records your own tests. Test each prompt on synthetic data first; never paste real customer, employee or financial data into a tool whose data terms you have not checked.

Each entry gives: purpose, required inputs, copy-ready prompt, expected output structure, and a verification checklist.

## 1. Market Research

### MR-01 Group customer questions into themes
- **Purpose:** find recurring questions in your own material.
- **Inputs:** 20 anonymised questions, numbered.
- **Prompt:**
```
Below are 20 anonymised customer questions. Group them into themes. For each theme: a short name, the count of questions in that theme with the item numbers, and one verbatim phrase. Do not create a theme from a single question unless marked "single". Questions: [paste]
Mark any statement you cannot match to the input above as NOT IN INPUT.
Return the answer as short labelled sections, in plain text.
```
- **Expected output:** table of theme, count, item numbers, phrase.
- **Verification:** recount the two largest themes by hand; check each phrase appears in the source.

### MR-02 Source register from a list of pages
- **Purpose:** keep every market claim traceable.
- **Inputs:** URLs you have opened, with dates, and the claim each supports.
- **Prompt:**
```
Create a source register table: source name, URL, date read, claim supported, verification status (VERIFIED, SNIPPET ONLY, NOT READ). Use only the rows I give. Do not add sources. Rows: [paste]
Use synthetic or redacted data only: remove names, contact details and account numbers first.
```
- **Expected output:** register table with status column.
- **Verification:** every VERIFIED row has a page you opened.

## 2. Marketing

### MK-01 Channel-specific posts from one fact sheet
- **Purpose:** several posts from one approved set of facts.
- **Inputs:** fact sheet; brand voice words; forbidden claims.
- **Prompt:**
```
Brand facts (use only these facts): [paste]. Voice: [three words]. Avoid: [three words]. Forbidden claims: [list].
Create: one Instagram caption under 80 words ending with a question; one Facebook post under 120 words; one email subject line and preview text under 90 characters in total. Do not add any statistic, award or testimonial not in the facts. If a detail is missing, write "MISSING: [detail]".
```
- **Expected output:** three drafts, or MISSING lines.
- **Verification:** check every fact and every adjective against the forbidden list.

### MK-02 Claims audit against a register
- **Purpose:** find unsupported claims before publication.
- **Inputs:** the claims register; the draft.
- **Prompt:**
```
Here is my claims register (below) and a draft. List every factual sentence in the draft, mark YES if it appears in the register, and NO otherwise. For each NO, write UNREGISTERED CLAIM and quote it. Do not rewrite the draft. Register: [paste]. Draft: [paste]
```
- **Expected output:** numbered list with YES/NO and quotes.
- **Verification:** confirm each YES against the register line.

## 3. Sales

### SL-01 Lead qualification with quoted evidence
- **Purpose:** score leads consistently.
- **Inputs:** rubric with four criteria (0–2 each); enquiry text.
- **Prompt:**
```
Score this enquiry on four criteria from the rubric (0, 1 or 2 each). For each score, quote the words from the enquiry that justify it. If there is no evidence, score 0 and write "no evidence". Rubric: [paste]. Enquiry: [paste]
```
- **Expected output:** four scores with quotes and a total.
- **Verification:** check each quote exists in the enquiry; recompute the total.

### SL-02 Follow-up message from a dated record
- **Purpose:** a short follow-up that refers to what the lead actually said.
- **Inputs:** lead's first name; quote date; item; value.
- **Prompt:**
```
Write a follow-up under 80 words. Refer only to the facts below. Offer one next step. Do not add discounts or terms. Facts: [paste]
```
- **Expected output:** one message under 80 words.
- **Verification:** every fact matches the record; no term added.

## 4. Customer Service

### CS-01 Routine reply from an approved answer
- **Purpose:** reply to a routine question from approved text only.
- **Inputs:** approved answer; customer message.
- **Prompt:**
```
Knowledge base (use only this): [paste]. Customer message: [paste]. Write a reply under 100 words, friendly and professional. If the answer is not in the knowledge base, reply with exactly: "ESCALATE: [reason]". Do not promise refunds, compensation or dates that are not in the knowledge base.
Use synthetic or redacted data only: remove names, contact details and account numbers first.
Mark any statement you cannot match to the input above as NOT IN INPUT.
```
- **Expected output:** reply or ESCALATE line.
- **Verification:** each fact traces to the knowledge base; no unsupported promise.

### CS-02 Complaint summary for a manager
- **Purpose:** the manager reads a summary, not a long thread.
- **Inputs:** complaint thread.
- **Prompt:**
```
Summarise this thread in five lines: what happened (dates and facts only), what the customer asked for, what we offered, risk level (low, medium, high) with one reason, and a suggested next step for a person. Quote the customer's words for any claim about what they said. Thread: [paste]
Use synthetic or redacted data only: remove names, contact details and account numbers first.
```
- **Expected output:** five labelled lines.
- **Verification:** quotes match the thread; dates match.

## 5. Financial Management

### FM-01 Categorise bank lines for review
- **Purpose:** a first pass for the bookkeeper; the owner decides.
- **Inputs:** chart of categories; bank lines with personal account details removed.
- **Prompt:**
```
Categories (use only these): Sales, Supplies, Rent, Utilities, Software, Travel, Bank charges, Owner transfer, Unknown. For each row return: Date, Description (unchanged), Suggested category, Confidence (High, Medium, Low), Reason in 10 words. Mark Low when the description is unclear. Do not decide tax treatment. Rows: [paste]
Use synthetic or redacted data only: remove names, contact details and account numbers first.
Mark any statement you cannot match to the input above as NOT IN INPUT.
```
- **Expected output:** table with confidence.
- **Verification:** review every Low and Medium line; reconcile totals to the statement.

### FM-02 Cash-flow movement explanation
- **Purpose:** plain-language reading of two months of cash figures.
- **Inputs:** two-month cash table.
- **Prompt:**
```
Here is my cash table for two months (below). For each month, explain in plain language the three largest movements, using only the figures given. Show the arithmetic for each closing balance. Do not recommend any product. Table: [paste]
```
- **Expected output:** explanations with arithmetic.
- **Verification:** recalculate closing balances by hand.

## 6. Business Operations

### BO-01 SOP from rough notes
- **Purpose:** turn observed steps into a checkable procedure.
- **Inputs:** notes from observing the task.
- **Prompt:**
```
Rough notes on how we [task]: [paste]. Write a one-page SOP with headings: Purpose, Owner, Steps (numbered), Checks, Exceptions. Do not add steps not in my notes. Put anything missing under "To confirm".
```
- **Expected output:** SOP with a To confirm list.
- **Verification:** each step appears in the notes; the owner reviews the To confirm list.

### BO-02 Stock exception report
- **Purpose:** find rows where the closing figure does not recalculate.
- **Inputs:** stock sheet export.
- **Prompt:**
```
Stock sheet (CSV): [paste columns Item, Opening, In, Out, Closing]. Recalculate Closing = Opening + In − Out for each row. Report rows where the recalculated value differs from the sheet's Closing, with both values. Do not estimate missing values; list them as MISSING.
```
- **Expected output:** exception list.
- **Verification:** recalculate two rows by hand.

## 7. Productivity

### PR-01 Meeting notes to actions
- **Purpose:** action items from notes.
- **Inputs:** raw meeting notes.
- **Prompt:**
```
Meeting notes: [paste]. Produce: 1. Decisions made (quoting the note). 2. Action items in a table: Task, Owner ("NOT STATED" if missing), Due date ("NOT STATED" if missing). 3. Open questions. Do not add any decision or owner not in the notes.
```
- **Expected output:** three sections.
- **Verification:** each owner and date appears in the notes.

### PR-02 Weekly team update from facts
- **Purpose:** a short update in three headings.
- **Inputs:** bullet list of completed work, sales and issues.
- **Prompt:**
```
Facts (use only these): [paste]. Write a team update under 200 words with three headings: Done, Next week, Need help with. Neutral tone. Do not add praise that is not in the facts.
```
- **Expected output:** three headed sections.
- **Verification:** every line traces to a fact.

## 8. Automation

### AU-01 Automation design card
- **Purpose:** plan an automation before building it.
- **Inputs:** a plain description of the process.
- **Prompt:**
```
Process: [describe]. Design an automation plan with four labelled sections: Trigger, Action, Check, Log. List every point where a person must approve. List any field that contains personal information. Flag any step that could send money or change a customer record. Do not recommend a specific product.
Use synthetic or redacted data only: remove names, contact details and account numbers first.
```
- **Expected output:** four sections, approval points, personal-data fields.
- **Verification:** review against the design card in Chapter 12; run the test cases.

## 9. Business Planning

### BP-01 Ninety-day plan from priorities
- **Purpose:** a plan with exit checks.
- **Inputs:** three priorities; available hours per week.
- **Prompt:**
```
My three priorities: [list]. Available hours per week: [number]. Build a 90-day plan in four phases with an exit check for each phase. Keep the total hours within my available hours. Show the hours per phase with arithmetic. Do not add priorities.
```
- **Expected output:** four phases with checks and hours.
- **Verification:** total hours recomputed; no added priority.

## 10. Decision Support

### DS-01 Options with the facts and their sources
- **Purpose:** lay out options for a decision.
- **Inputs:** the decision, the options, the facts with sources.
- **Prompt:**
```
Decision: [describe]. Options: [list]. Facts (each with its source): [paste]. For each option, list the facts that support it and the facts that oppose it, each with its source. Do not recommend an option. Mark any missing fact as MISSING.
```
- **Expected output:** pro and con lists per option.
- **Verification:** every fact has a source you can open.

### DS-02 Continue, revise or stop
- **Purpose:** apply a pre-agreed rule to measured results.
- **Inputs:** the rule; the measures.
- **Prompt:**
```
Decision rule (written before the test): [paste]. Measures: [paste with values and dates]. Apply the rule to the measures and state the outcome, with the arithmetic. If the rule cannot be applied with the data, write "CANNOT DECIDE: [missing item]".
Return the answer as short labelled sections, in plain text.
```
- **Expected output:** outcome with arithmetic, or CANNOT DECIDE.
- **Verification:** the outcome follows from the rule as written.
