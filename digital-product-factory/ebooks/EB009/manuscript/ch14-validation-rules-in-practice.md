# Chapter 14: Validation Rules in Practice

Chapter 2 asked for a data map and Chapter 5 for validation after every AI step. This chapter turns both into a working catalogue of rules, then applies them to a batch of records so you can see which rules catch what. A rule is a test with a yes or no answer that a person who cannot see the data could still apply. Every record, name and number here is synthetic.

## A catalogue of rules

| Kind of rule | Plain statement | Example | Watch out for |
|---|---|---|---|
| Presence | A required field has a value | Name is not empty after trimming spaces | A single space or a dash counts as filled unless you test for it |
| Type | The value is the right kind | Quantity is a whole number | "12 units" is text, not a number |
| Range | The number lies within limits | Quantity from 1 to 500 | Decide whether the limits are included |
| Length and shape | Digits, length or pattern | Phone has ten digits after removing spaces and dashes | The right length depends on your market; write your own rule |
| Date | A real date in one agreed format and window | YYYY-MM-DD, within the planning window | Day and month swapped in 07/12/2026 |
| List | The value is on the allowed list | Budget band is A, B, C or D | Capital letters, spaces, "Other" |
| Uniqueness | The key has not been seen before | Request number is new | Same person, different request |
| Cross-field | Two fields agree | Sum of lines equals total | Rounding; missing lines |
| Cross-system | The value exists in another list | Product code is in the price list | The list itself is out of date |

An email check that tests the shape (one @, something before it, a dot in the part after it) can only reject obvious typing errors; it cannot tell whether the address exists or belongs to the person. State that limit on the design card instead of implying more assurance.

## Applying the rules to twelve records

The example form rules, written before the test: name not empty; phone has exactly ten digits after removing spaces and dashes (an example rule for this form only); email has the shape above; date is YYYY-MM-DD and from 1 November 2026 to 31 March 2027; quantity is a whole number from 1 to 500; band is A, B, C or D. A script applied them to twelve synthetic records:

| Request | Rule results | Route |
|----------------|-------------------------------------|------------------|
| R201 | Accepted | Continue |
| R202 | Name missing | Exception queue |
| R203 | Email shape wrong | Exception queue |
| R204 | Phone not 10 digits; Date not YYYY-MM-DD | Exception queue |
| R205 | Quantity not 1 to 500 | Exception queue |
| R206 | Quantity not 1 to 500 | Exception queue |
| R207 | Band not in list | Exception queue |
| R208 | Date outside window | Exception queue |
| R209 | Accepted | Continue |
| R210 | Phone not 10 digits | Exception queue |
| R211 | Email shape wrong | Exception queue |
| R212 | Accepted | Continue |

Counts: 3 accepted and 9 sent to the exception queue, from 12 records. The 9 rejected records fired 10 failed rule results in total, because R204 failed two rules. Read the table for what it teaches. R206 (quantity 600) is a range failure, and R212 (quantity 500) passes because the rule includes 500, an edge case Chapter 6 asks you to test. R209 (date in January 2027) passes only because the rule's window runs to March 2027; the window itself is a business decision, so write it on the card. R204's date "07/12/2026" is rejected rather than guessed, because it could be 7 December or 12 July.

Two routes matter more than the rules. Every failing record goes to the exception queue with its reasons in plain words. No failing record is corrected by the automation unless a rule the owner has approved says how.

## Validating AI-extracted values

When an AI step reads a document and returns an amount and its lines, the cross-field rule is the strongest check, because it does not depend on trusting the reading. Six synthetic documents:

| Document | Extracted lines | Sum of lines | Extracted total | Check |
|-------------|----------------|--------------:|-------------:|-------------------|
| INV-1 | 1200 + 800 + 500 | 2500 | 2500 | Match |
| INV-2 | 4500 + 1500 | 6000 | 6000 | Match |
| INV-3 | 300 + 300 + 300 | 900 | 1000 | Differs by 100 |
| INV-4 | 2000 + 2000 + 450 | 4450 | 4450 | Match |
| INV-5 | 750 + 250 | 1000 | 1250 | Differs by 250 |
| INV-6 | 1800 + 200 + 100 | 2100 | 2100 | Match |

Four match and two differ (INV-3 by 100, INV-5 by 250), so those two go to review. A match does not prove the reading is correct (two errors can cancel), and a difference does not say which number is wrong. It says: a person looks. Keep these checks beside Chapter 5's allowed-value and presence checks.

## Writing rules that a person can maintain

Write each rule on the design card in one line, with its reason: "Quantity 1 to 500: the largest order in the last year was 320." A rule without a reason is deleted by the next person who finds it annoying. Give each rule an owner for its limits, because limits change when the business does. When a rule rejects a legitimate record, do not loosen it silently; log the case, change the rule in the change log (Chapter 18), and re-run the matrix.

## Prompt: draft rules from a sample (for a person to approve)

**Prompt (untested in this environment):**

```
Input safety: use synthetic or redacted text only. Do not paste real names, phone numbers, email addresses or account numbers.
Below is a list of form fields with five synthetic example values each. For each field, propose one validation rule in the kinds presence, type, range, shape, date or list. Return a table with columns: field, rule in one line, an example that passes, an example that fails, and what the rule cannot check. Mark any limit that depends on my business as OWNER TO DECIDE. Do not invent limits. Fields: [paste]
```

## Hypothetical example

*A hypothetical tailoring shop ("Stitch Line", a fictional name) found that its order form let customers type measurements in either centimetres or inches into one box. Orders were cut wrongly twice. The shop added a unit dropdown, a range rule for each unit, and a routing rule that sent any measurement outside the range to the shop's own review list. After the change, the matrix included one case for each unit and one for each end of the range.*

## Checklist

- [ ] Every rule has a one-line statement, an owner for its limits and a reason.
- [ ] Edge values (limits themselves, empty, zero) are in the test cases.
- [ ] Rejected records carry their reasons to the exception queue.
- [ ] AI-extracted amounts are checked against their lines or an independent total.
- [ ] The limits of each rule (what it cannot prove) are stated.

## Common mistakes

- **Accepting a value because it "looks right".**
- **Loosening a rule quietly after one false rejection.**
- **Treating a shape check as proof that an email or phone number is real.**
