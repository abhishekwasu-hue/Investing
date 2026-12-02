# Chapter 12: Business Automation

Automation means a process runs with less manual work: when a form is submitted, a row is added to a spreadsheet and a confirmation is sent. AI can sit inside an automation, for example to classify a message before it is routed. Automation without coding, and the testing approach needed for it, are covered in more depth in the companion title *No-Code AI Automation for Small Business*. This chapter sets the principles you need before you connect anything.

## Automate only a process you already run well by hand

If the manual version fails often, automation will fail faster and more quietly. Run the process by hand for two weeks and record errors. Automate only when the error rate is low and understood.

## The four-step automation rule

1. **Trigger:** what starts the process (a new email, a form submission, a new order).
2. **Action:** what should happen (add a row, send a reply, create a task).
3. **Check:** what must be true before the action runs (required fields present, amount under a limit).
4. **Log:** where each run is recorded, so you can find failures.

If you cannot write all four steps on one page, the process is not ready.

## Where a human must stay in the loop

- Any message sent to a customer for the first time
- Any payment, refund or change to a price
- Any change to a customer record
- Any decision about a complaint, a legal matter or a person's employment

A safe pattern: the automation drafts, a person approves with one click, and the approved draft is sent.

## Testing an automation

Before you turn on any automation, test it with at least:

- [ ] A normal case
- [ ] A missing field
- [ ] A duplicate submission
- [ ] A case that should be routed to a human
- [ ] A test that the failure log records an error

Record each test with the date, input, expected result and actual result. Keep this record with the process document.

## Prompt: Design a workflow (for planning, not execution)

**Prompt (untested in this environment):**

```
Process: [describe current manual steps].
Design a simple automation plan with four labelled sections: Trigger, Action, Check, Log.
List every point where a human must approve. List any data fields that contain personal information.
Do not recommend a specific product unless I ask. Flag any step that could send money or change a customer record.
Use synthetic or redacted data only: remove names, contact details and account numbers first.
```

The output is a plan for you to review. It is not a working automation.

## Cost and limits to check

Automation platforms often charge by task, run or operation. Before you build, calculate the expected monthly count: runs per day multiplied by the number of steps that count as billable operations, using the platform's current price page. Record the date you checked the price.

## Measuring automation

Track: number of runs, number of failures, time saved per run (from your baseline), and the number of manual corrections. A failure that needs a fix within a day is a process risk; track it separately.

## Hypothetical example

*A hypothetical dental-supplies seller planned to route website enquiries to the right person by product type. The first test sent three of ten test enquiries to the wrong person, because the product-type field was free text. The owner changed the field to a drop-down list, retested with ten enquiries, and all ten were routed correctly. The example illustrates testing; the numbers are hypothetical.*

## When not to automate

Some processes should remain manual, even if they could technically be automated. Do not automate a process when:

- it happens fewer than four times a month, so the setup and testing cost exceeds the saving;
- its rules change often and no one has time to update the automation;
- a mistake would be sent to a customer or a supplier before anyone sees it;
- the decision depends on information that is not recorded in a system the automation can read.

For each case you decline, write one sentence on why. Revisit the decision after a quarter, when volumes and rules are clearer.

## Checklist

- [ ] The manual process ran well for two weeks.
- [ ] Trigger, action, check and log are written.
- [ ] Human approval points are listed.
- [ ] Every test case in the list has been run and recorded.
- [ ] The monthly operation count and cost have been checked on the vendor's current price page.

## Common mistakes

- **Automating a broken process.**
- **Sending automatic messages without a test to a real address.**
- **No log**, so failures are discovered by customers.
