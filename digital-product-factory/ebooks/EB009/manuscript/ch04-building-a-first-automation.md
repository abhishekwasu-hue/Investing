# Chapter 4: Building Your First Automation

Your first automation should be small, low-risk and useful. A good first project moves information from one place to another, sends one standard message, or collects data for a person to review. This chapter walks through the build method in general terms that apply to any no-code workflow builder, so that you can apply it to the tool you choose.

## Choose the first project

Pick a process that passes these tests:

- It happens at least weekly, so you will see results quickly.
- Its inputs come from one source with consistent data.
- Its output can be checked by a person in a few minutes.
- A mistake is annoying, not costly.

Good first projects include: adding form submissions to a sheet with a notification, creating a weekly summary from a sheet, and sending a standard reminder for a fixed date from a list.

## The build steps

1. **Write the design card** (Chapter 3), including the data map (Chapter 2).
2. **Create a test copy** of every source and destination you will use: a test sheet, a test form, a test mailbox. Never build against live customer data.
3. **Set the trigger** using the test source. Confirm the trigger fires once for one new record.
4. **Add each step in order.** After each step, run the flow with one record and check the output before adding the next step.
5. **Add conditions** from the design card, one at a time, and test each.
6. **Add the log step** so that every run records its outcome, even a failure.
7. **Add the approval point** if the card requires one.
8. **Run the full test matrix** (Chapter 6) before connecting the live source.

## Keep the first build simple

Resist the urge to add every idea at once. A first automation with four steps that works is worth more than a ten-step automation that fails in unknown ways.

## Going live

Switch from test to live only when all the tests on the card have passed. Start with the live source switched on for one day and check every output by hand. Then leave it running and check the log on the schedule in Chapter 7.

## Prompt: Check the build against the design card (untested in this environment)

**Prompt (untested in this environment):**

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Here is my design card (below) and a description of the flow as I built it. Compare the two step by step. List each step on the card that is missing from the flow, each flow step that is not on the card, and each condition that differs. Do not suggest changes to the card. Card: [paste] Flow: [paste]
Mark any statement you cannot match to the input above as NOT IN INPUT.
```

## A build log

Keep a short build log as you add each step. It shows which steps were tested and helps later when something breaks:

| Step added | Test record | Expected | Actual | Result |
|---|---|---|---|---|
| Trigger: new submission | Test enquiry 1 | Flow runs once | Ran once | PASS |
| Validation of required fields | Test enquiry 2 (no phone) | Goes to exception sheet | Went to exception sheet | PASS |
| Add row to sheet | Test enquiry 1 | Row with mapped values | Date in wrong time zone | FAIL |
| Add row (time zone fixed) | Test enquiry 1 | Row with mapped values | As expected | PASS |
| Notification | Test enquiry 1 | One message with row ID | As expected | PASS |
| Log step | Test enquiry 1 | One log line | As expected | PASS |

## Triggers that run on a schedule or by checking

Some triggers fire as soon as the event happens; others check for new records at intervals, and the interval may depend on your plan. Read your platform's documentation on how each trigger you use works, and record it on the design card. A checking interval matters when the business needs a quick response, and it affects how duplicates are handled if a record changes between checks (Chapter 19).

## Hypothetical example

*A hypothetical dog-walking service ("Walk Circle", a fictional name) built a first automation that added form bookings to a sheet and sent the owner a notification. The first test fired twice for one booking because the trigger was set to "new row or updated row". The owner changed the trigger to new rows only, retested, and then switched the live form on for one day with a manual check of every row.*

## Checklist

- [ ] The first project is small, weekly and low-risk.
- [ ] I built against a test copy, not live data.
- [ ] Each step was tested before the next was added.
- [ ] The live switch-on was checked by hand.

## Common mistakes

- **Building against live customer data.**
- **Adding many steps before testing any.**
- **Switching on live without a manual check of the first outputs.**
