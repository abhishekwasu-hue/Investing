# Chapter 6: The Testing Matrix

A testing matrix is a list of cases, each with an input, an expected result and a recorded actual result. It is the difference between an automation you trust and one you hope works. This chapter sets out the standard cases for every automation, how to run them without writing code, and how to decide when an automation is ready to go live.

## The standard cases

Every automation is tested with these eight cases, at minimum:

| # | Case | Input | Expected result |
|---|---|---|---|
| 1 | Normal case | A complete, valid record | Every step runs; output as designed |
| 2 | Missing required field | A record without a required field | Record goes to the exception route; no output sent |
| 3 | Wrong format | A date or amount in an unexpected format | Conversion applied, or exception route |
| 4 | Duplicate | The same record sent twice | Only one output; duplicate logged |
| 5 | Edge value | Zero, the largest allowed value, empty text | Behaves as designed |
| 6 | Unexpected label or value | A value not on any fixed list | Review route; not guessed |
| 7 | Human route | A case the card says needs approval | Approval requested; nothing sent |
| 8 | Forced failure | A connection turned off for one step | Failure logged; alert sent; no partial output |

Add cases for each condition on the design card.

## Running the matrix

1. Prepare the test records in the test copy of the sources.
2. Write the expected result for each case in the matrix before running it.
3. Run each case once. Record the actual result, the time and the run identifier.
4. Mark each case PASS or FAIL. Do not mark a case PASS if any part of the expected result is missing.
5. Fix each failure, then re-run the whole matrix, not just the failed case.

## The go-live rule

An automation goes live only when every case has passed on the current version of the design card and the flow. Record the date and version. Any change to the flow restarts the matrix.

**Prompt (untested in this environment):**

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Here is my testing matrix (below) with expected and actual results. For each case, state PASS or FAIL. Mark a case FAIL if any part of the expected result is missing from the actual result. Do not interpret causes. Matrix: [paste]
Return the answer as short labelled sections, in plain text.
```

## A matrix, filled in

*Hypothetical example.* The enquiry intake matrix after the first full run, with the design card's own condition added as case 9:

| # | Case | Expected | Actual | Result | Evidence |
|---|---|---|---|---|---|
| 1 | Complete enquiry | Row added; owner notified; log "success" | As expected | PASS | Row ID and log line |
| 2 | No phone | Exception sheet; no row; log "exception" | As expected | PASS | Exception row |
| 3 | Date near midnight in another time zone | Date converted to the business time zone | Date one day early | FAIL | Row export |
| 4 | Submitted twice | One row; duplicate logged | As expected | PASS | Log lines |
| 5 | Message of 1,200 characters | Notes cut at 1,000 and flagged | As expected | PASS | Row export |
| 6 | Subject not in list | Exception sheet, "unmapped subject" | As expected | PASS | Exception row |
| 7 | Human route | Not applicable in version 1 (no approval point) | — | N/A | Card note |
| 8 | Sheet connection off | Retried 3 times; alert; no partial row | As expected | PASS | Alert and log |
| 9 | Year group missing | Exception sheet | As expected | PASS | Exception row |

Case 3 failed. After the time zone fix, all cases were re-run, not just case 3, and all passed. A case that does not apply is marked N/A with the reason, never PASS.

## Evidence that someone else can check

A PASS without evidence is an opinion. For each case, keep something another person could inspect: the log line with its run ID, an export of the row, a screenshot of the exception sheet, or the alert message. Store the evidence in one folder per matrix version, named with the automation, the version and the date.

## Hypothetical example

*A hypothetical dental-practice booking assistant ("Chairside", a fictional name) ran the matrix before go-live. Case 4 (duplicate) failed: the same booking request was added twice when the form was submitted twice. The owner added a check on the request identifier, re-ran all eight cases, and all passed. The live switch-on was made the following day.*

## Checklist

- [ ] All eight standard cases are in the matrix.
- [ ] Expected results are written before each run.
- [ ] Failures are fixed and the whole matrix is re-run.
- [ ] The go-live date and version are recorded.

## Common mistakes

- **Testing only the normal case.**
- **Re-running only the failed case after a fix.**
- **Going live with a failed case explained away.**
