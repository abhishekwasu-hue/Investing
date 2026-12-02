# Chapter 3: Design Cards

A design card is a one-page specification for an automation. It is written before building and updated after testing. It is what allows you, or someone else, to understand, change or switch off the automation later. Without a design card, an automation becomes a black box that works until it does not.

## The design card fields

1. **Name and purpose:** what the automation does, in one sentence, and why it is worth doing.
2. **Owner:** the named person responsible for the automation and its log.
3. **Trigger:** the exact event that starts it, and its frequency.
4. **Steps:** the actions in order, each with its condition.
5. **Data map:** a link to the map from Chapter 2.
6. **AI step (if any):** the task, the allowed labels or output format, the validation rule, and the human approval point (Chapter 5).
7. **Human approval points:** each step where a person must act before the next step runs.
8. **Errors and logs:** what happens when a step fails, where the log is kept, and who is alerted (Chapter 7).
9. **Test record:** the date of each test and its result (Chapter 6).
10. **Switch-off step:** how to stop the automation in under five minutes.
11. **Cost:** the number of runs per month and the cost basis (Chapter 8).
12. **Last review date.**

## Writing steps in plain words

Each step is written as: "When [condition], [action] using [data], and record [result] in [log]." Avoid vague steps such as "process the enquiry". A step that a person could not perform from the card is not clear enough.

## Keeping cards current

Update the card when a step changes, when a test fails, or when a platform changes its features. A card with a last-review date older than three months is marked for review.

**Prompt (untested in this environment):**

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Write a design card in the twelve fields below for this automation: [describe trigger and steps in your own words]. Write each step in the form "When [condition], [action] using [data], and record [result] in [log]". Mark any field you cannot complete as TO CONFIRM. Do not add steps not described. Fields: [paste the twelve field names]
```

## A design card, filled in

*Hypothetical example.* The card for the enquiry intake:

| Field | Entry |
|---|---|
| Name and purpose | Enquiry intake: copy each web enquiry to the enquiry sheet and notify the owner, to remove hand copying (baseline 5.5 hours a week). |
| Owner | The agency owner. |
| Trigger | New form submission; expected 80–150 a week. |
| Steps | 1. When a submission arrives, check required fields using the data map, and record the result in the log. 2. When all required fields pass, add a row to the enquiry sheet using the mapped values, and record the row ID in the log. 3. When the row is added, send the owner a one-line notification with the row ID, and record "notified" in the log. |
| Data map | Linked: Enquiry intake map, version 2. |
| AI step | None in version 1. |
| Human approval points | None: no message goes to the customer. |
| Errors and logs | Failed validation goes to the exception sheet; a temporary failure is retried 3 times, 5 minutes apart; anything unresolved alerts the owner. Log: run log sheet. |
| Test record | Matrix version 1: 8 cases passed and 1 not applicable (date recorded on the matrix). |
| Switch-off step | Turn off the flow in the builder; the form keeps collecting, and new submissions are copied by hand from the form's own response list. |
| Cost | About 440 runs a month × 3 billable steps = 1,320 units (Chapter 8). |
| Last review date | Recorded at each quarterly review. |

A person who has never seen the automation could switch it off, explain what it does and check its output from this card alone. That is the test of a good card.

## Hypothetical example

*A hypothetical bookshop ("Page Turn", a fictional name) wrote a design card for its special-order alert: when a special order arrives, notify the shop assistant and log it. The card's step list showed a missing condition: the alert also fired for orders cancelled before arrival. The condition was added and tested before use.*

## Checklist

- [ ] Every automation has a design card before it is built.
- [ ] Each step is written in plain words with its condition.
- [ ] Human approval points and the switch-off step are on the card.
- [ ] The card has a last-review date.

## Common mistakes

- **Writing the card after building, from memory.**
- **Steps that describe outcomes rather than actions.**
- **No switch-off step.**
