# Chapter 10: Governance and the 90-Day Rollout

Automation in a shop changes what happens to stock, prices and customers. It needs the same discipline as any other change: written rules, tests, owners, logs and a way to switch it off. This chapter sets out the governance layer and a 90-day rollout. Add one automation at a time, and keep the previous manual process available until the new one has passed its checks.

## The automation register

Keep one register with an entry for each automation. Each entry records the automation's name, its purpose, its owner, the point where a person approves, the test record, where its log is kept, and the switch-off step.

Each automation is added to the register only after its tests are recorded (see the method in *AI for Small Business Owners*, Chapter 12, and *100 Practical AI Workflows for Business*, Chapter 9).

## Testing before use

Test each automation with:

- a normal case;
- a missing or wrong field;
- a duplicate;
- a case that must go to a person;
- a forced failure, to check the alert and the switch-off.

Record the expected and actual results. Do not switch on an automation with a failed test.

## Switching off

Every automation has a written switch-off step that a named person can carry out in minutes. Test it once. A switch-off that has never been tested is not a switch-off.

## The 90-day rollout

- **Days 1–30:** map routines (Chapter 1), fix product data (Chapter 2), set up the worksheet (Chapter 3), and write the approval gates (Chapter 4). No automation switched on yet.
- **Days 31–60:** switch on one low-risk automation (for example, service messages or the stock-mismatch routine). Run it alongside the manual process and compare results.
- **Days 61–90:** review the measures, switch the automation to sole use if it passed, and choose the next one from the map.

The measures to track are: time per routine cycle, count of errors reaching customers, stock variance value, oversell incidents, and the number of approvals returned for correction.

**Prompt (untested in this environment):**

```
From this log of the first 60 days (automation name, runs, failures, errors reaching customers, approvals returned), produce a summary table with each measure, its value, and the arithmetic for any rate. Do not state causes or recommend a decision. Log: [paste]
Use synthetic or redacted data only: remove names, contact details and account numbers first.
Mark any statement you cannot match to the input above as NOT IN INPUT.
```


## An automation register, filled in

Every automation in the shop appears in one register. A hypothetical example with three entries, shown side by side:

| Field | Reorder flags | Online stock sync | Return message |
|---|---|---|---|
| Owner | Owner | Assistant | Assistant |
| Inputs | Sales history, stock, lead times | Stock source | Return record |
| Output | Flags and quantities | Online availability | Customer email |
| Human approval point | Owner approves every order | Weekly mismatch review | Grades C and D handled by a person |
| Tested | (date) | (date) | (date) |
| Switch-off step | Stop using the worksheet flags | Set items to manual availability | Disable template; send manually |

The register is reviewed monthly. An automation without an owner, a test date or a switch-off step is paused until they are added.


## Reviewing an automation after thirty days

Thirty days after an automation starts, review it against its register entry: net time saved (Chapter 1); errors caught by the human approval point; any failure or mismatch and its cause; and whether the switch-off step still works. Decide keep, change or stop, and record the decision with the date. Repeat the review quarterly while the automation runs.

## Hypothetical example

*A hypothetical toy shop ("Playhouse Market", a fictional name) ran its stock-mismatch routine alongside the manual count for four weeks. The automation found all the variances the manual count found, plus one the manual count had missed. The owner then made the automation the primary routine, kept the manual count for the high-value items, and recorded the switch-off steps in the register.*
