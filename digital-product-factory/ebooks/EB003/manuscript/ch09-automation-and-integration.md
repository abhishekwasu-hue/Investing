# Chapter 9: Automation and Integration Workflows

Automation workflows connect a trigger, a step and a result, often across apps. The main risk is not the first run but the silent failure and the wrong recipient. Each workflow here is written as a design card: trigger, check, human approval point and log. Test each one with a normal case, a missing field, a duplicate and a case that must go to a human before switching it on (see *Using AI in Your Small Business*, Chapter 12).

## 81. Form-to-spreadsheet intake with validation

**When:** customers or staff submit information through a form.
**Steps:** 1) Trigger: new form submission. 2) Check: required fields present and values in allowed lists. 3) Action: add a row to the spreadsheet. 4) Log: a failure record when a check fails, with the form ID.
**Check:** a failed check never writes to the main sheet; it goes to an "exceptions" sheet.
**Measure:** share of submissions landing in the main sheet without manual correction.
**Prompt (untested in this environment):**
```
Design an automation card for a form-to-spreadsheet intake. Fields: [list]. Required fields: [list]. Allowed values: [list]. Output sections: Trigger, Check, Action, Exception route, Log. Flag any step that writes customer data.
Use synthetic or redacted data only: remove names, contact details and account numbers first.
```

## 82. Message routing by category with approval

**When:** incoming messages must reach the right person.
**Steps:** 1) Trigger: new message. 2) Classify into your fixed categories. 3) Action: draft a routing note, not a reply. 4) Human approval: owner confirms the route before it is sent.
**Check:** categories are limited to your list; any uncertain message goes to a "human triage" route.
**Measure:** share of messages routed correctly, from a monthly sample you check.
**Prompt (untested in this environment):**
```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Classify this message into one category from: [list]. If unsure, choose TRIAGE. Give the one-line reason. Do not write a reply. Message: [paste]
Mark any statement you cannot match to the input above as NOT IN INPUT.
```

## 83. Scheduled reminders

**When:** deadlines must be remembered by a team.
**Steps:** 1) Trigger: a date from the deadline list, a set number of days before. 2) Action: send a reminder to the named owner. 3) Log: each reminder sent and whether it was acknowledged.
**Check:** the reminder text includes the deadline exactly as recorded.
**Measure:** share of deadlines met after reminders begin.
**Prompt (untested in this environment):**
```
Write a reminder message under 40 words for this deadline. Use only these facts: item [name], owner [name], due date [date exactly as recorded]. Do not add urgency wording beyond the facts.
Use synthetic or redacted data only: remove names, contact details and account numbers first.
```

## 84. Document generation from a template

**When:** the same document is produced for many customers.
**Steps:** 1) Trigger: a completed record. 2) Action: fill template fields from the record. 3) Human approval: a sample of documents is reviewed before a batch is sent.
**Check:** every placeholder is filled; unfilled placeholders stop the batch.
**Measure:** documents with a field error found after sending.
**Prompt (untested in this environment):**
```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
List the placeholders in this template and the record field each should use. Flag any placeholder with no matching field as MISSING. Do not fill any value. Template: [paste] Fields: [list]
Mark any statement you cannot match to the input above as NOT IN INPUT.
```

## 85. Webhook notification triage

**When:** many system alerts arrive and most are noise.
**Steps:** 1) Trigger: an incoming alert. 2) Classify: critical, review or ignore, using your rules. 3) Action: critical alerts notify a person at once. 4) Log: every alert and its class.
**Check:** critical rules are written and tested; ignored alerts are sampled weekly.
**Measure:** number of critical alerts that a person acted on within your response time.
**Prompt (untested in this environment):**
```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Classify each alert as CRITICAL, REVIEW or IGNORE using only these rules: [paste]. For each, give the rule number used. If no rule applies, choose REVIEW. Alerts: [paste]
Mark any statement you cannot match to the input above as NOT IN INPUT.
Return the answer as short labelled sections, in plain text.
```

## 86. Approval chain design

**When:** an action needs sign-off from more than one person.
**Steps:** 1) List the steps and the approver for each. 2) Define the time limit for each approval. 3) Define the escalation when the limit passes.
**Check:** no step can be approved by the person who requested it.
**Measure:** average approval time per step.
**Prompt (untested in this environment):**
```
Design an approval chain for this action: [describe]. For each step: approver role, time limit, escalation if time passes. Rule: the requester cannot approve their own request. Do not name individuals.
Use synthetic or redacted data only: remove names, contact details and account numbers first.
Return the answer as short labelled sections, in plain text.
```

## 87. Error alert design

**When:** automations fail without anyone knowing.
**Steps:** 1) Define what counts as a failure. 2) Define who is alerted and how. 3) Define the first action the alerted person takes.
**Check:** every automation in use has a failure alert that has been tested by forcing a failure.
**Measure:** time from failure to person aware of it.
**Prompt (untested in this environment):**
```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Write an error alert design for this automation: [describe]. Include: failure conditions, alert recipient role, alert message template under 40 words, first action for the recipient. Do not invent failure conditions not described.
```

## 88. Backup checklist

**When:** important records live in tools that could be lost or locked.
**Steps:** 1) List each system and its key data. 2) Ask for a backup checklist with frequency and a restore test date. 3) Run one restore test and record the result.
**Check:** a restore test has been completed, not only the backup.
**Measure:** days since last successful restore test.
**Prompt (untested in this environment):**
```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
For these systems and data: [list], create a backup checklist: system, data to back up, frequency, where stored (TO CONFIRM), restore test date. Do not include any credential. List anything unclear under TO CONFIRM.
Mark any statement you cannot match to the input above as NOT IN INPUT.
```

## 89. Test cases for a workflow

**When:** you have built an automation and need a test plan.
**Steps:** 1) Describe the trigger and actions. 2) Ask for test cases: normal, missing field, duplicate, human route. 3) Run each test and record the actual result.
**Check:** the expected result for each case is written before the test runs.
**Measure:** number of defects found in tests versus in use.
**Prompt (untested in this environment):**
```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
For this workflow: [describe trigger and actions], write test cases in a table: case, input, expected result. Include a normal case, a missing field, a duplicate, and a case that must go to a human. Do not run anything.
Mark any statement you cannot match to the input above as NOT IN INPUT.
```

## 90. Workflow documentation card

**When:** an automation must be understood by someone else.
**Steps:** 1) Describe the workflow in your words. 2) Ask for a one-page card: purpose, owner, trigger, steps, approval points, data used, log location, how to switch off. 3) Store the card with the workflow.
**Check:** the card lists every data field used; the switch-off steps are tested.
**Measure:** number of questions from new staff about the workflow.
**Prompt (untested in this environment):**
```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Create a one-page workflow card from this description: [paste]. Headings: Purpose, Owner, Trigger, Steps, Approval points, Data used, Log location, How to switch off. Mark any unknown item as TO CONFIRM.
```
