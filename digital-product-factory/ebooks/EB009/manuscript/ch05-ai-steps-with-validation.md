# Chapter 5: AI Steps with Validation

An AI step is a point in an automation where a language model reads some input and returns an output: a label, an extracted field, a summary or a draft message. Used well, it handles messy text that rules cannot. Used carelessly, it returns plausible output that the next step treats as fact. This chapter sets the rules for AI steps: bounded tasks, fixed output formats, validation after every AI step, and a human approval point where the output affects a person or money.

## Bounded tasks

Give each AI step one narrow task with a fixed output. Good examples:

- Label an enquiry as one of five categories.
- Extract the date and amount from a receipt into named fields.
- Draft a reminder from a template and the fields provided.

Poor examples: "decide what to do with this customer", "write whatever the customer needs", "summarise everything". These have no limits to validate against.

## Fixed output formats

Ask for output in a fixed structure the next step can read: a single label from a list, a JSON object with named fields, or a table with set columns. Free-form output makes validation impossible.

**Prompt (untested in this environment):**

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Classify the enquiry below into exactly one label from this list: [label list]. Return only the label. If none fits, return OTHER. Enquiry: [paste]
Mark any statement you cannot match to the input above as NOT IN INPUT.
```

## Validation after every AI step

Validation is a rule the automation applies to the output before it uses it:

- **Allowed values:** the label must be in the list; otherwise route to a review queue.
- **Presence:** required fields must be present and non-empty.
- **Format:** dates, numbers and emails must match their format.
- **Consistency:** an extracted total must equal the sum of its extracted lines, where both exist.

When validation fails, the item goes to a review queue with the reason, not to the next step. This is the main protection against confident errors.

## Approval points

Put a human approval point before any AI output that:

- sends a message to a customer;
- changes a record that affects money or a commitment;
- makes a decision about a person.

The approval step shows the output next to its source, so the approver can check it in seconds.

## Testing AI steps

Test an AI step with at least twenty real examples, including unclear ones, and record the output for each. Count the correct, incorrect and unclear results. Set the rule for when the step is trusted (for example, no incorrect results in the last fifty items, with unclear items routed to review). Repeat the test after any change to the prompt or the model.

## Reading the test results

*Hypothetical example.* A car-repair garage tested an AI step that labels service requests (the full case is at the end of this chapter). Its 30 test requests, recorded by the label the person expected and the label the AI step returned:

| Expected label | Tested | Correct | Incorrect | Unclear |
|---|---|---|---|---|
| Brakes | 8 | 8 | 0 | 0 |
| Engine | 7 | 6 | 1 | 0 |
| Electrical | 6 | 5 | 0 | 1 |
| Bodywork | 5 | 5 | 0 | 0 |
| Other | 4 | 2 | 1 | 1 |
| **Total** | **30** | **26** | **2** | **2** |

26 of 30 correct is 86.7 percent. The breakdown shows where the misses fall: both incorrect labels and one unclear label involved "engine" or "other", where customers described symptoms rather than parts. The garage added two example descriptions to the prompt, repeated the full test with 30 new requests, and kept the review queue for anything unclear.

## Validation rules, written out

| Output | Rule | If it fails |
|---|---|---|
| Label | Exactly one value from the five labels | Review queue, reason "label not in list" |
| Extracted date | Valid date, not in the future | Review queue, reason "date invalid" |
| Extracted amount | Number greater than 0 | Review queue, reason "amount invalid" |
| Line items and total | Sum of lines equals total, to the cent | Review queue, reason "total mismatch" |
| Draft message | Contains no placeholder text and no figure not in the input | Approval queue with the difference highlighted |

## Hypothetical example

*A hypothetical car-repair garage ("Bay Two", a fictional name) used an AI step to label incoming service requests as brakes, engine, electrical, bodywork, or other. In the first test of 30 requests, 26 were labelled correctly, 2 were incorrect, and 2 were marked unclear. The garage routed unclear items and incorrect-risk items to the manager's review, and kept the step for labels only.*

The counts belong to this hypothetical example.

## Checklist

- [ ] Each AI step has one bounded task and a fixed output format.
- [ ] Validation runs after every AI step, with a review queue.
- [ ] Approval points are placed before any customer or money action.
- [ ] The step is tested on at least twenty examples, with the results recorded.

## Common mistakes

- **Letting unvalidated AI output move to the next step.**
- **Open-ended tasks with no limits.**
- **Testing only the easy examples.**
