# Chapter 18: Chaining Workflows Without Chaining the Errors

Real work rarely stops at one workflow. An enquiry becomes a proposal, then a call, then a won or lost note. A late parcel becomes a reply, a triage and a note to a manager. When one workflow's output feeds the next, an error in step one is carried into every later step, and the later outputs look just as tidy. This chapter shows three chains from the book and the check that sits between each pair of steps.

## The handoff rule

Every handoff has a person. The output of a step is a draft until a named person has checked it against its source and marked it ready. Only then does it become the input of the next step. A step may never read the unchecked output of the step before it.

## Chain A: from enquiry to a recorded outcome

| Step | Workflow | What the step receives | Person checks before the next step | Stop and fix if |
|---------|------------------|----------------|-------------------|-------------|
| 1 | 11 Lead scoring from a fixed rubric | Enquiry text, redacted | Each score has a quoted piece of evidence | A score has no evidence |
| 2 | 12 Proposal first draft from a scope template | Approved scope template and price sheet | Every price and date matches the approved sheet | A figure is not on the sheet |
| 3 | 14 Call summary and next steps | Notes from the follow-up call | Every next step has an owner and a date taken from the notes | A next step has no source |
| 4 | 16 Win and loss reason coding | The outcome and the notes | The coded reason is backed by a quote | No quote supports the code |

## Chain B: from a late parcel to a manager's note

| Step | Workflow | What the step receives | Person checks before the next step | Stop and fix if |
|---------|-----------------|----------------|-------------------|---------------|
| 1 | 32 Order status reply from tracking facts | Tracking facts only | Each statement matches the tracking record | The record is missing or old |
| 2 | 55 Delivery exceptions log | Courier exception facts | Each line holds a date, an order reference and a status | A line has no date |
| 3 | 33 Return request triage | The customer's request, redacted | Triage follows the written policy; a person decides the outcome | The policy does not cover the case |
| 4 | 34 Complaint acknowledgement | The decision, already made by a person | The reply makes no promise beyond the decision | A promise is not in the decision |
| 5 | 39 Escalation summary for a manager | Case facts with quotes | The manager can see every fact's source | A fact has no quote |

## Chain C: from receipts to a management page

| Step | Workflow | What the step receives | Person checks before the next step | Stop and fix if |
|---------|-------------------|-----------------|-------------------|----------|
| 1 | 48 Receipt data to table | Receipt details typed from the originals | Net plus tax equals total on every row | A row does not tie |
| 2 | 43 Expense category suggestions for a bookkeeper | The checked receipt table | A bookkeeper confirms each category; the tool decides no tax treatment | A category is unknown |
| 3 | 44 Monthly variance explanation | Budget and actual figures | Each variance is recalculated; each reason comes from a person | A reason has no source |
| 4 | 79 One-page management report | The checked figures and reasons | Every number in the page appears in the source tables | A number is new |

In chain B, step 3 shows where the book's limits sit: the tool may sort the request and quote the policy, but the outcome is a person's decision, and step 4 only writes it down in friendly words. In chain C, step 2 shows the same: the tool suggests a category for a bookkeeper; it decides nothing about tax.

## Why the handoff check matters: the arithmetic

Suppose each of four steps produces a correct output 90% of the time. These rates are invented to show the arithmetic; they are not measurements of any tool. With no checks between steps, the chance that the final output is correct is 90% to the power 4, which is 65.6%. Now suppose a person checks each output and catches 80% of the errors (also invented). The error that survives a step is 10% x 20% = 2%, so each step is correct 98% of the time and the chain is correct 92.2% of the time. The check does not remove errors. It stops them from multiplying.

The same arithmetic shows why the check must be real. If the checker catches only half of the errors, the surviving error per step is 5%, and the chain is correct 81.5% of the time. Chapter 15 shows how to test the checker with planted errors.

## Designing your own chain

1. Draw the chain as boxes, one workflow per box, with the source document for each.
2. Write the check at each arrow.
3. Mark the arrows where a decision is made by a person, not a tool. Money, refunds, hiring and contracts are always such arrows.
4. Test the chain end to end on five synthetic cases, including one with a deliberately wrong figure at step 1. The later checks should catch it.
5. Time the whole chain (Chapter 13) and record the corrections at each step.

## Checklist

- A person between every two steps.
- The source document named at each step.
- Decisions about money, people and contracts marked as human.
- One end-to-end test with a planted error.
- The whole chain timed, not only its parts.

## Common mistakes

- Pasting the previous step's output without reading it.
- Letting step 4 repeat a figure that step 2 changed.
- Treating the last check as enough because it is the last.
- Building a chain before each step has passed its own test.
