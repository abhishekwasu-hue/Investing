# Chapter 10: Governance and the 90-Day Rollout

Automation in a shop changes what happens to stock, prices and customers. It needs the same discipline as any other change: written rules, tests, owners, logs and a way to switch it off. This final chapter sets out the governance layer and a 90-day rollout. Add one automation at a time, and keep the previous manual process available until the new one has passed its checks.

## The automation register

Keep one register with a line for each automation:

| Automation | Purpose | Owner | Approval point | Test record | Log location | Switch-off step |
|---|---|---|---|---|---|---|

Each automation is added to the register only after its tests are recorded (see the method in EB001, Chapter 12, and EB003, Chapter 9).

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

Every automation in the shop appears in one register. A hypothetical example:

| Automation | Owner | Inputs | Output | Human approval point | Tested (date) | Switch-off step |
|---|---|---|---|---|---|---|
| Reorder flags | Owner | Sales history, stock, lead times | Flags and quantities | Owner approves every order | Date | Stop using the worksheet flags |
| Online stock sync | Assistant | Stock source | Online availability | Weekly mismatch review | Date | Set items to manual availability |
| Return confirmation message | Assistant | Return record | Customer email | Grade C and D handled by a person | Date | Disable template; send manually |

The register is reviewed monthly. An automation without an owner, a test date or a switch-off step is paused until they are added.


## Reviewing an automation after thirty days

Thirty days after an automation starts, review it against its register entry: net time saved (Chapter 1); errors caught by the human approval point; any failure or mismatch and its cause; and whether the switch-off step still works. Decide keep, change or stop, and record the decision with the date. Repeat the review quarterly while the automation runs.

## Hypothetical example

*A hypothetical toy shop ("Playhouse Market", a fictional name) ran its stock-mismatch routine alongside the manual count for four weeks. The automation found all the variances the manual count found, plus one the manual count had missed. The owner then made the automation the primary routine, kept the manual count for the high-value items, and recorded the switch-off steps in the register.*
