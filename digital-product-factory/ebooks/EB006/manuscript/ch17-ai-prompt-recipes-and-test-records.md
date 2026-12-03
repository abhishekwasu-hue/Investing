# Chapter 17: AI Prompt Recipes and Test Records

The earlier chapters each include one or two prompts tied to a task. This chapter collects the method behind them: what makes a bookkeeping prompt safe and checkable, ten further recipes you can adapt, and a way to test and record how a prompt behaves, so that you rely on evidence and not on how confident the answer sounds. No prompt in this book has been run against a live AI service by the author; each is labelled untested, and the test record in this chapter is how you change that for your own tool and data.

## Rules before any prompt

### Data classes

Decide what class a piece of data belongs to before it goes near a tool.

| Class | Examples | Rule |
|------------------------------------|----------------------------------------------------|----------------------------------------------------|
| Synthetic | Invented transactions, test lists, made-up names | May be used freely; label as synthetic |
| Redacted | Real figures with names, identifiers and account numbers removed and checked by a person | May be used in a tool whose data terms you have read, dated and accepted |
| Restricted | Bank and card numbers, passwords, identifiers, payroll lists, full contracts, tax filings | Never pasted into a general AI tool |

If you are unsure, treat the data as restricted. Redaction is done by a person, before pasting, and the redacted text is re-read (Chapter 15). A prompt that asks the tool to redact data for you has already received the restricted data.

### Five parts of a checkable prompt

1. **Input safety line:** what must be removed before pasting.
2. **The task in one sentence,** with the facts supplied in the prompt.
3. **The rule for the output:** columns, labels, length.
4. **What not to do:** decide tax treatment, adjust balances, add facts.
5. **Marker for unsupported statements:** "Mark any statement you cannot match to the input above as NOT IN INPUT."

### Verify before use

Every output has a verification step before it touches the books. The commonest are: recompute the totals; check two rows against the original; confirm that no row was added, dropped or altered; and read every number that matters against its source. If a tool returns a figure you cannot trace to the input, discard that output and do not retry until you know why.

## Ten recipes

Each recipe has the same layout: purpose, prompt, how to verify, and the limit.

### Recipe 1: Normalise supplier names

**Purpose:** The same supplier appears under several names in bank lines, making reports unreliable.

**Prompt (untested in this environment):**

```
Input safety: use synthetic or redacted text only. Remove account numbers and personal names.
Below is a list of payee descriptions from bank lines. Group descriptions that appear to be the same business. For each group, propose one standard name and list the original descriptions under it. If two descriptions might be different businesses, list them separately and write UNSURE. Do not merge anything you cannot support from the text. Descriptions: [paste]
Return the answer as short labelled groups, in plain text.
```

**Verify:** Read each group against the original lines. A wrong merge hides a payment. **Limit:** the tool groups by wording; only your records show whether two names are one business.

### Recipe 2: Flag possible duplicate entries

**Purpose:** Find lines worth a second look.

**Prompt (untested in this environment):**

```
Input safety: use synthetic or redacted rows only. Remove names and account numbers.
From the rows below (date, supplier, invoice number, amount), list pairs that share the same supplier and either the same invoice number or the same amount within [number] days. For each pair, show the two row numbers and the reason. Do not delete, merge or correct any row. Rows: [paste]
Mark any statement you cannot match to the input above as NOT IN INPUT.
```

**Verify:** Open each pair in the capture log and compare with the documents. **Limit:** a pair is a lead, not a finding. Genuine repeat purchases share suppliers and amounts.

### Recipe 3: Draft a query for a missing invoice

**Purpose:** Ask a supplier for a document without guessing.

**Prompt (untested in this environment):**

```
Input safety: use synthetic or redacted text only. No account numbers.
Write a polite email, under 90 words, asking a supplier for a copy of the invoice for a payment I made. Use only these facts: payment date [date], amount [amount and currency], payment reference [reference]. Ask them to reply with the invoice number and a copy. Do not state what the payment was for. Do not add any fact I did not give you.
Return the answer as an email with a subject line, in plain text.
```

**Verify:** Check every fact against your bank line. **Limit:** the email must not say what the payment was for if you do not know.

### Recipe 4: Turn a policy into a checklist

**Purpose:** Convert your own written rule into steps people can tick.

**Prompt (untested in this environment):**

```
Input safety: use redacted text only. Remove names.
Convert the policy text below into a numbered checklist of at most ten steps. Keep each step to one action. Use only the actions the policy states; do not add steps. If the policy is unclear on a point, write a step labelled UNCLEAR with the sentence it comes from. Policy: [paste]
Mark any statement you cannot match to the input above as NOT IN INPUT.
Return the answer as a numbered list.
```

**Verify:** Read every step against a sentence in the policy. **Limit:** a checklist from a bad policy is a bad checklist.

### Recipe 5: Compare two months

**Purpose:** Surface large movements for review.

**Prompt (untested in this environment):**

```
Input safety: use synthetic or redacted figures only.
Below are two columns of totals by account, for the previous month and the current month. For each account, calculate the change and the percentage change; show the arithmetic. List the accounts where the change exceeds [amount] and the percentage exceeds [percent]. Do not suggest causes. Figures: [paste]
Mark any statement you cannot match to the input above as NOT IN INPUT.
```

**Verify:** Recompute three changes by hand. **Limit:** the list shows where to look; it does not say what happened.

### Recipe 6: Draft chart-of-accounts definitions

**Purpose:** A first draft of "what goes in, what does not" for each account, to be approved by your accountant.

**Prompt (untested in this environment):**

```
Input safety: use synthetic or redacted account names only; no figures and no names of people.
For each account name below, write a one-sentence definition of what goes in and a one-sentence note of what does not go in. Use ordinary bookkeeping meaning. Do not mention any tax treatment. Do not add accounts I did not list. Accounts: [paste list]
Return the answer as a table with the columns Account, Goes in, Does not go in.
```

**Verify:** Read each definition against how your business uses the account, then take the list to your accountant. **Limit:** a definition is only useful if it matches your business.

### Recipe 7: Order the close tasks

**Purpose:** Turn your own list of close tasks into a calendar draft.

**Prompt (untested in this environment):**

```
Input safety: use task names only, no figures or names.
Below is my list of month-end tasks with the person responsible (by role). Arrange them into three working days so that each task comes after the tasks it depends on. Show the dependency you assumed for each task. Do not add tasks. Tasks: [paste]
Return the answer as a table with the columns Day, Task, Role, Depends on.
```

**Verify:** Check each dependency: reconciliation before reports, trial balance before reports. **Limit:** you know your volumes; adjust the days.

### Recipe 8: Create a synthetic test set

**Purpose:** Make safe data for testing a categorisation feature (Chapter 2).

**Prompt (untested in this environment):**

```
Generate 50 fictional bank transaction lines for a small candle business. Columns: Date, Description, Amount, Correct category. Use only these categories: [paste your chart]. Make about ten descriptions deliberately vague. Use fictional supplier names only. Do not invent real brands, people or account numbers.
Return the answer as a table in plain text.
```

**Verify:** Read every row; correct any wrong category yourself, since you are creating the answer key. **Limit:** synthetic lines may be too tidy; add some messy descriptions of your own.

### Recipe 9: Turn meeting notes into actions

**Purpose:** Record advice from your accountant as dated actions.

**Prompt (untested in this environment):**

```
Input safety: use redacted notes only. Remove names, tax identifiers and amounts you do not need.
From the notes below, list: decisions made, actions with an owner and a date if stated, and questions still open. Use only what is written; write NOT STATED for any missing owner or date. Notes: [paste]
Return the answer as three short labelled lists, in plain text.
```

**Verify:** Send the result back to your accountant for confirmation, as in Chapter 14. **Limit:** it is not a record until the adviser confirms it.

### Recipe 10: Match two lists by invoice number

**Purpose:** First pass at a supplier statement reconciliation (Chapter 7).

**Prompt (untested in this environment):**

```
Input safety: use synthetic or redacted lists only. No bank details or personal names.
List A is a supplier statement (invoice number, date, amount): [paste]. List B is my ledger for the same supplier (invoice number, date, amount): [paste]. Match by invoice number. Output three lists: matched with equal amounts; matched with different amounts, showing both; in one list only, naming which. Show the total of each list. Do not decide which side is right.
Mark any statement you cannot match to the input above as NOT IN INPUT.
```

**Verify:** The totals of matched plus unmatched must equal each list's original total; recheck two lines. **Limit:** timing items (payments in transit) need your judgement.

## Testing a prompt and recording the result

A prompt becomes trustworthy through evidence. The test method:

1. **Choose 10 to 20 synthetic cases** where you know the right answer, including some awkward ones.
2. **Run the prompt** and save the output unedited.
3. **Score each case** against your answer key.
4. **Record the tool, version as shown in the product, date, and the exact prompt text.**
5. **Decide the use rule:** what you will accept without review (often nothing), what you will check, what you will not use it for.
6. **Repeat after any change** in the tool, the prompt or your data.

A fictional test of Recipe 2 on 12 synthetic rows, where the answer key contains three true duplicate pairs:

| Measure | Count |
|----------------------------------------------------|--------------------------:|
| True duplicate pairs in the answer key | 3 |
| Pairs the tool listed | 4 |
| Listed pairs that are true duplicates | 3 |
| Listed pairs that are not duplicates | 1 |
| True duplicate pairs the tool missed | 0 |

Of the 4 pairs listed, 3 were true: 3 / 4 = 75%. Of the 3 true pairs, the tool found 3 / 3 = 100%. The result says what happened on twelve rows; it does not say the tool will find every duplicate in your real data, and the one false pair is the reason the output is a lead to review and not a list to act on. The test record keeps this as evidence and as a baseline for the next test.

### A test record template

| Field | Entry |
|---------------------------------------------|--------------------------|
| Prompt name and version | |
| Tool, version and settings | |
| Date tested and by whom | |
| Data used (synthetic set reference) | |
| Cases, correct, wrong, unsupported statements | |
| Notes on errors | |
| Use rule decided | |
| Next test due | |

## Keeping a prompt library

Keep your tested prompts in one document with a version, the date of the last test and the use rule. When you find a prompt that failed, keep it, with a note, so no one reuses it. Review the library each quarter and retire prompts that no longer serve.

## Worked example

*A hypothetical consultancy ("Harbour Advisory", fictional) tested its duplicate-flagging prompt on twelve synthetic rows and found one false pair out of four listed. Its use rule: the list goes to the bookkeeper as leads only, every pair is opened against the documents, and no entry is changed on the strength of the list. The record, and the date for the next test, went into the procedures file.*

## Checklist

- [ ] Data is classed as synthetic, redacted or restricted before any prompt is used.
- [ ] Each prompt carries an input safety line, an output format and a marker for unsupported statements.
- [ ] Every output is verified against its source before it touches the books.
- [ ] Each prompt has a test record with a date, a result and a use rule.
- [ ] Tested prompts and failed prompts are kept in one library.

## Common mistakes

- **Pasting restricted data to make a task quicker.**
- **Reusing a prompt without re-testing after a tool change.**
- **Accepting a prompt's output because it sounds confident.**
- **Not keeping a record of failed prompts.**
