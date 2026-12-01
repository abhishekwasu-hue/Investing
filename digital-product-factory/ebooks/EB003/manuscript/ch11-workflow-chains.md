# Chapter 11: Workflow Chains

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

**Hand-offs:** the return reason and condition; the routing decision (restock, repair, write off); the corrected stock count; the reorder flag.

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

![Figure 11.1: How a workflow chain runs, with checkpoints before irreversible steps.](diagrams/eb003-chain-checkpoints.svg)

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

## Hypothetical example

*A hypothetical two-person interior-fitting business ("Linen & Oak", a fictional name) chose Chain 2, quote to cash, because invoices were often sent days after a job and occasionally at the wrong price. The owner wrote the chain card with herself as owner and set the end-to-end measure as days from quote acceptance to payment received. Before the chain, her own records for the last ten paid jobs showed a median of 31 days. The figures are invented for illustration.*

*In the first month, the margin check (step 46) found one quote where materials had risen since the quote was drafted; she revised it before confirming. At step 84, the line-by-line comparison caught one invoice generated from an older quote version. She added the accepted version number to the quote template so that it travelled to the invoice. After three months, her records for the next ten paid jobs showed a median of 22 days. She noted that the improvement could not be credited to the chain alone, because two of the ten customers were repeat clients who always paid quickly. She kept the chain and added a review date.*

## Checklist

- [ ] Each chain has a card with one named owner.
- [ ] Only checked records pass between steps; drafts never do.
- [ ] Hand-off fields are listed for every step.
- [ ] Human checkpoints sit before every irreversible step.
- [ ] A failed check stops the chain until a person resolves it.
- [ ] One end-to-end measure has a recorded baseline and a review date.
- [ ] Automated chains have test cases, error alerts and documentation cards.

## Common mistakes

- **Passing an AI draft forward as if it were a record.** The next step treats it as fact.
- **A checkpoint after the payment, the message or the stock change.** It catches errors too late.
- **Many owners and no owner.** Each step has a name; the result has none.
- **Automating before the chain works by hand.** Automation spreads an untested process faster.
- **Measuring each step but not the whole.** Every step can improve while the customer waits longer.
