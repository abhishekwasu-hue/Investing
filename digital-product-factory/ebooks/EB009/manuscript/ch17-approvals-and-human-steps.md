# Chapter 17: Approvals and Human Steps

Earlier chapters place approval points before customer messages, money actions and decisions about people. This chapter shows how to design those human steps so that they work in practice: a clear approval queue, enough context to decide quickly, time limits and escalation, a record of every decision, and separation of duties where money is involved.

## The approval queue

Approvals should arrive in one place the approver checks regularly, such as a sheet, a task list or the platform's own approval feature. Each item shows:

- what the automation proposes to do;
- the source data it used, side by side with the proposal;
- any validation warnings;
- the options: approve, reject with a reason, or edit and approve.

The approver should be able to decide most items in under a minute. If decisions regularly take longer, the queue is missing context or the task is not suited to automation.

## Time limits and escalation

Decide what happens if nobody acts. For each approval point, set a time limit and the action at the limit: remind the approver, pass the item to a deputy, or hold it and alert the owner. Never let an item proceed automatically because the time ran out, unless the design card says that is safe and the owner has approved that rule.

## Recording decisions

Log every decision with the item identifier, the approver, the decision, the time and any reason or edit. The record shows who approved what if a question arises later, and it is the data for improving the automation: if approvers keep making the same edit, the template or the rule should change.

*Hypothetical example.* In a month, an approver handled 120 drafted invoice reminders: 96 approved unchanged, 18 edited and approved, and 6 rejected. The edits were mostly the same correction to a payment-terms sentence, so the template was changed. The approve-unchanged rate was 96 ÷ 120 = 80 percent before the change; the owner will compare it the following month.

## Separation of duties for money

Where an automation prepares a payment, a refund or a change to bank details, the person who requests or prepares it should not be the only person who approves it. In a very small business this may mean the owner approves what an assistant prepares, or a second person reviews a sample afterwards. Changes to supplier bank details deserve particular care: confirm them through a known contact method, not the message that requested the change. Your accountant can advise on controls suited to your size.

## Avoiding approval fatigue

If every item needs approval, approvers start clicking without reading. Reduce the load by:

- approving only the items that need it (customer-facing, money, exceptions);
- moving low-risk, well-tested items to sample checks once their record supports it;
- grouping similar items so they can be checked together.

Write the rule for moving from full approval to sampling on the design card, with the evidence required (for example, no rejections in the last 200 items) and the owner's sign-off.

## Testing human steps

Add matrix cases for each approval outcome: approve, reject, edit and approve, and no action within the time limit. Check that a rejected item never proceeds and that the log records each decision.

## Hypothetical example

*A hypothetical property manager automated repair requests to contractors, with approval for any job over a set amount. Approvals were sent to the manager's personal email and were often missed during holidays, so jobs stalled. The approval queue was moved to a shared task list with a deputy, a two-day time limit and an alert to the owner, and stalled jobs became rare by the business's own log. The details are invented for illustration.*

## Checklist

- [ ] Approvals arrive in one queue with source data and warnings.
- [ ] Each approval point has a time limit and an escalation action.
- [ ] Every decision is logged with approver, time and reason.
- [ ] Money actions have separation of duties.
- [ ] The rule for moving to sampling is written and approved.

## Common mistakes

- **Items that proceed automatically when time runs out.**
- **Approvals without the source data.**
- **Approving bank-detail changes on the strength of the requesting message.**
