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
