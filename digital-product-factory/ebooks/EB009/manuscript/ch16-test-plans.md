# Chapter 16: Writing and Running a Test Plan

Chapter 6 introduced eight standard test cases and the rule that expected results are written before a run. This chapter shows a complete plan for one automation, how failures are logged and fixed, how to test an AI step with a table of counts, and how little a clean run of test cases proves. The automation and every figure are invented. No live automation or AI tool was run to produce the results shown; they illustrate how to record a plan, and your own plan will have your own cases.

## From eight standard cases to a full plan

The eight standard cases are the frame. For each automation, add at least one case per rule on the design card and one per edge of every limit (just inside, at, and just outside). An enquiry-intake automation with a required-field rule, a date rule, a quantity limit of 1 to 500, a band list and a duplicate rule needs far more than eight rows. The plan below has 16. The column "Std case" maps each row to the standard case it extends; the counts are case 1: 2, case 2: 2, case 3: 3, case 4: 2, case 5: 4, case 6: 1, case 7: 1, case 8: 1, total 16, so every standard case has at least one row.

| Test | Std case | What is tried | Expected (written first) | Run 1 |
|---------|:-------:|----------------------|----------------------------|---------|
| T1 | 1 | Complete valid enquiry | Row added; owner notified; log: success | PASS |
| T2 | 2 | Name missing | Exception queue with reason; no row | PASS |
| T3 | 2 | Email missing | Exception queue with reason; no row | PASS |
| T4 | 3 | Date typed 07/12/2026 | Exception queue; date not guessed | FAIL |
| T5 | 3 | Phone with spaces and a dash | Cleaned to digits; row added | PASS |
| T6 | 4 | Same request ID submitted twice | One row; second logged as duplicate | FAIL |
| T7 | 5 | Quantity 500 | Accepted (limit included) | PASS |
| T8 | 5 | Quantity 501 | Exception queue | PASS |
| T9 | 5 | Quantity 0 | Exception queue | PASS |
| T10 | 5 | Message field empty | Row added with empty note | PASS |
| T11 | 6 | Band value E (not on list) | Review queue; not mapped | PASS |
| T12 | 7 | Amount above approval limit | Approval requested; nothing sent | PASS |
| T13 | 8 | Notification step disconnected | Failure logged; alert sent; no row left half-written | FAIL |
| T14 | 1 | Form submitted outside office hours | Same as T1 | PASS |
| T15 | 3 | Name with an apostrophe and an accent | Stored unchanged | PASS |
| T16 | 4 | Same person, a different request ID | Two rows (different requests) | PASS |

## Reading the first run

Run 1 shows 13 passes and 3 failures, 13 + 3 = 16. The failures are the useful part of the plan: they are the bugs found before a customer found them. Each goes into a defect log with its cause and its fix. Record them in the same form every time:

| ID | Found by | What happened | Cause | Fix |
|-------|----------|--------------------|-------------------|--------------------|
| D1 | T4 | Date 07/12/2026 stored as 7 December | Rule for date format missing in the data map | Added format rule; any other format goes to exceptions |
| D2 | T6 | Two rows for one request ID | No lookup before create | Added lookup by request ID; log 'duplicate' |
| D3 | T13 | Alert sent but one row existed without owner notified | Row created before notification step | Moved the log and notification into one step order; wrote row last |

After the fixes, the **whole plan** is run again, all 16 cases, not just T4, T6 and T13. The reason is regression: a fix can break something that passed. In the example, moving the log step in D3 could have affected T1, so T1 is re-run too. Record Run 2 beside Run 1 and mark the date, the version of the design card and the tester. A plan with 16 of 16 on the current version is the go-live condition from Chapter 6.

## Testing an AI step

An AI step is tested differently, because the same input may not always give the same output and because the answer is a judgement. The plan: collect a set of real-looking, **synthetic or redacted** examples whose correct label you decided in advance, run each through the step, and fill in a table of counts. The invented test below has 40 examples, 10 per label, with a fixed list of four labels plus a route to human review when the step cannot decide:

| True label | Called Billing | Called Delivery | Called Product | Called Other | Sent to review | Total |
|-------------|-----------:|------------:|-----------:|----------:|-----------:|---------:|
| Billing | 8 | 1 | 0 | 0 | 1 | 10 |
| Delivery | 1 | 8 | 0 | 0 | 1 | 10 |
| Product | 0 | 1 | 7 | 1 | 1 | 10 |
| Other | 1 | 0 | 1 | 7 | 1 | 10 |

Reading it: 30 of 40 correct (8 + 8 + 7 + 7), 4 sent to review (1 + 1 + 1 + 1), and 6 confidently wrong (1 + 1 + 2 + 2). The last number is the one that matters, because a confident wrong label travels onward unless a rule or a person stops it. 6 of 40 is 15%. Per label, of the items the step called Billing, 8 of 10 truly were; Delivery 8 of 10; Product 7 of 8; Other 7 of 8. The mistakes are not spread evenly: look at which labels get confused and fix the label definitions or the examples in the prompt before accepting the step.

What this test does not show: whether 40 examples are representative of the real mix, whether a new model version or an edited prompt behaves the same (so repeat the test after any change), and what happens on kinds of message nobody thought to include. Decide the acceptance rule before the run, for example "no more than 2 confident errors in 40, and every error must be in a label that a person approves before use", and apply it as written.

## What a clean run proves, and how little

If an AI step or a rule gets every case in a test right, the true error rate is not zero. If the cases were independent and representative (a strong assumption that a hand-made list rarely satisfies), a run with no errors in n cases still allows an error rate up to about 1 - 0.05^(1/n) at 95% confidence. That is a calculation, not a measurement of your business:

| Test cases, all correct | Upper bound on the true error rate (95%) | Quick rule 3 / n |
|-------------------:|----------------------------------:|--------------:|
| 20 | 13.9% | 15.0% |
| 30 | 9.5% | 10.0% |
| 50 | 5.8% | 6.0% |
| 100 | 3.0% | 3.0% |

The "3 / n" shortcut is the same idea in its common approximate form. The lesson is plain: twenty clean cases still leave room for an error rate of one in seven. That is the reason Chapter 5 asks for a human approval point before any customer or money action, and the reason this book never treats a test result as a guarantee.

## Prompt: turn a design card into test cases

**Prompt (untested in this environment):**

```
Input safety: use synthetic or redacted text only. Do not paste names, contact details, account numbers or passwords.
Below is a design card with its rules and limits. Write test cases as a table with columns: test ID, standard case number from this list (1 normal, 2 missing required field, 3 wrong format, 4 duplicate, 5 edge value, 6 unexpected label, 7 human route, 8 forced failure), what is tried (synthetic values only), and the expected result. Include for each limit one case just inside, one at and one just outside. Do not write actual results. Mark any rule that is too vague to test as UNTESTABLE AS WRITTEN. Card: [paste]
```

## Hypothetical example

*A hypothetical bakery ("Crumb Lane", a fictional name) tested a label step on 30 messages and got 29 right and 1 wrong. The owner wrote in the plan that the one wrong message was a customer complaint labelled as a general question, and added a rule: any message containing a complaint word goes to a person whatever the label. The test was re-run after the prompt and the rule changed, and the count was recorded with the date.*

## Checklist

- [ ] Every rule and every limit on the card has at least one test case.
- [ ] Expected results are written before Run 1.
- [ ] Every failure is in the defect log with its cause and fix.
- [ ] The whole plan is re-run after any fix.
- [ ] An AI step has a count table and an acceptance rule written beforehand.
- [ ] A clean test is described as "no errors found in n cases", not "no errors".

## Common mistakes

- **Writing expected results after seeing the actual ones.**
- **Re-running only the cases that failed.**
- **Reading a clean run as a guarantee.**
