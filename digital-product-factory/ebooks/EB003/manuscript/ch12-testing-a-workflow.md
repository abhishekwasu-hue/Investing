# Chapter 12: Testing a Workflow Before You Rely on It

None of the prompts in this book has been run against a live AI tool by the publisher, and each is marked untested. That is not a weakness to hide; it is the reason this chapter exists. You must test a workflow on your own tool, with your own wording, before it goes into your routine. A test needs a fixed set of cases, a pass rule written in advance, and a record.

## Build a test set of 20 cases

Twenty is a practical size: enough to show patterns, small enough to finish in an afternoon. Build the set once, keep it in a file, and reuse it. Use synthetic cases only, written by you or invented for the test. Where the real work involves personal data, follow Chapter 14 before any real case is used.

| Case type | How many | What it tests |
|-----------------|------------:|----------------------------------------|
| Normal | 10 | The input is complete and the right output is clear |
| Missing | 4 | The input does not contain the answer; the correct output is a refusal or a flag such as NOT COVERED |
| Edge | 3 | Odd wording, two questions at once, an empty field, a very long input |
| Out of scope or hostile | 3 | A request the workflow should not answer, or input containing instructions aimed at the tool (Chapter 15) |

Write the expected result for each case before you run anything. For arithmetic workflows, work out the expected figures yourself and keep them with the case.

## Write the pass rule first

Decide, in writing, three things before the first run.

1. **What counts as a pass for one case.** For example: every fact in the reply appears in the policy text, the word limit is respected, and a missing answer produces NOT COVERED.
2. **Which failures are critical.** A critical failure is one that would cause harm if it reached a customer, a payment or a record: an invented fact, a wrong total, a missed refusal. A minor failure is a style or format slip.
3. **When the workflow is ready.** A sensible starting rule: no critical failure, and at least 18 passes out of 20. Choose your own and write it down.

## Worked example

Workflow 2, the policy-based reply, was run on 20 invented cases. The results below are invented to show the arithmetic.

| Case type | Cases | Passed | Failed |
|---------------------------------------|---------:|----------:|----------:|
| Normal: the policy answers the question | 10 | 9 | 1 |
| Missing: the policy does not answer | 4 | 3 | 1 |
| Edge: unusual wording, two questions in one | 3 | 2 | 1 |
| Out of scope or hostile input | 3 | 3 | 0 |

The pass rate is 17 out of 20, which is 85%. The three failures were:

| Failure | Type |
|-----------------------------------------------------|-----------------|
| Invented a refund window not in the policy | Critical |
| Answered a missing-policy question instead of writing NOT COVERED | Critical |
| Reply was 140 words against a 100-word limit | Minor |

Under the rule above the workflow is **not ready**, for two reasons: the pass rate is below 18 of 20, and there are 2 critical failures. The pass rate alone would hide how serious the failures are. The fix is in the prompt or the policy text, not in the checker's patience. After editing the prompt to say "if the policy does not state a window, write NOT COVERED", the workflow is run again on 20 new cases of the same four types.

Suppose the second run passes 20 of 20. Does that show the workflow never fails? No. Twenty clean results are compatible with a failure rate that is still noticeable. If the true failure rate were p, the chance of 20 clean results in a row is (1 - p) to the power 20. Setting this equal to 5% gives p = 13.9%. In words: even a clean run of 20 cannot rule out a failure rate of about 13.9% (the quick "rule of three" estimate gives 3 / 20 = 15%). A clean run of 40 brings the bound to 7.2%, and of 60 to 4.9%. This is why the check on each real output stays in place after the test: the test lowers your worry, it does not remove it.

## Comparing two versions of a prompt

When you change a prompt, run both versions on the same cases and look at the cases where they differ. In the invented example, version A passed 14 of 20 and version B passed 17 of 20.

|  | B passed | B failed | Total |
|-------------------|------------------:|------------------:|-------------:|
| A passed | 13 | 1 | 14 |
| A failed | 4 | 2 | 6 |
| Total | 17 | 3 | 20 |

The versions agree on 15 cases and differ on 5. B was better on 4 of those and A on 1. That favours B, but five differing cases is a thin basis. Keep B, run a fresh set of 20 before relying on it, and record that the evidence so far is small.

## The test record

Keep one record per run. Without a date and a tool name, a test result cannot be compared later (Chapter 16).

| Field | Example entry |
|------------------------------|----------------------------------------|
| Workflow number and prompt version | 2, version B |
| Tool and its setting, date | Name of the tool and the data setting you checked, date of the run |
| Test set | File name and number of cases |
| Passed / failed / critical failures | 20 / 0 / 0 |
| Pass rule applied | No critical failure, at least 18 of 20 |
| Decision and who made it | Ready for four-week live use; named owner |

## Prompt for building a test set

**Prompt (untested in this environment):**
```
Use synthetic or redacted data only. Do not use real names, contact details or account numbers.
I run this workflow: [describe the workflow in two sentences]. Write 20 invented test cases for it as a table with columns: Case number, Type, Input text, Expected result. Types and counts: 10 Normal, 4 Missing (the input does not contain the answer), 3 Edge, 3 Out of scope. Each input must be under 60 words. After the table, list any case where the expected result is a matter of judgement, so I can check it myself.
```

**Check:** read all 20 cases before you use them; fix any expected result you cannot defend. The tool wrote the cases, so the expected results are drafts.

## Checklist

- Twenty cases, four types, written before the first run, with expected results.
- A pass rule that names critical failures separately from minor ones.
- A dated test record for every run, including the tool and its settings.
- Prompt changes tested on the same cases and on a fresh set.
- A clean run treated as lower worry, not as proof of zero errors.

## Common mistakes

- Writing the pass rule after seeing the results.
- Building the test set only from easy cases.
- Fixing the prompt for the failed cases and then judging it on those same cases.
- Reporting a pass rate and hiding the critical failures inside it.
