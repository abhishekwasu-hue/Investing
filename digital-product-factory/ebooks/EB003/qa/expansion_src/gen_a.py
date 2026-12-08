"""EB003 expansion: chapters 11-13. Every number is computed and asserted here."""
import re, pathlib
from h import *
MS = pathlib.Path(__file__).resolve().parents[2] / "manuscript"

def titles():
    t = {}
    for f in sorted(MS.glob("ch0*.md")) + [MS / "ch10-strategy-and-planning.md"]:
        for m in re.finditer(r"^## (\d+)\. (.*)$", f.read_text(), re.M):
            t[int(m.group(1))] = m.group(2)
    assert sorted(t) == list(range(1, 101)), "book must contain workflows 1..100 exactly once"
    return t
T = titles()

# ---------------------------------------------------------------- Chapter 11
def ch11():
    # (workflow no, runs per month, manual minutes per run, error cost 1-3, data tier 1-3) -- invented inputs
    cand = [(1,20,25,2,3),(3,4,20,1,2),(4,8,15,1,2),(8,4,30,1,1),(22,12,20,2,1),
            (32,60,5,2,3),(36,2,45,1,3),(41,10,30,3,3),(51,4,40,3,2),(63,20,10,2,2)]
    def verdict(h, risk):
        if h < 2: return "Not now"
        if risk <= 3: return "Wave 1"
        if risk <= 5: return "Wave 2"
        return "Wave 3"
    rows = []; res = {}
    for n, runs, mins, err, tier in cand:
        h = D(runs * mins) / D(60); risk = err + tier; v = verdict(h, risk); res[n] = (h, risk, v)
        rows.append((f"{n} {T[n]}", runs, mins, f"{h:.2f}", f"{err} + {tier} = {risk}", v))
    exp = {1:("Wave 2"),3:"Not now",4:"Wave 1",8:"Wave 1",22:"Wave 1",32:"Wave 2",36:"Not now",41:"Wave 3",51:"Wave 2",63:"Wave 2"}
    # 1: 8.33h risk5 -> W2 ; 3: 1.33 not now ; 4: 2.0 risk3 W1 ; 8: 2.0 risk2 W1 ; 22: 4.0 risk3 W1 ; 32: 5.0 risk5 W2 ;
    # 36: 1.5 not now ; 41: 5.0 risk6 W3 ; 51: 2.67 risk5 W2 ; 63: 3.33 risk4 W2
    for n, v in exp.items(): assert res[n][2] == v, (n, res[n])
    assert str(res[1][0].quantize(D("0.01"))) == "8.33" and str(res[4][0]) .startswith("2")
    w1 = sum(1 for r in res.values() if r[2] == "Wave 1"); w2 = sum(1 for r in res.values() if r[2] == "Wave 2")
    w3 = sum(1 for r in res.values() if r[2] == "Wave 3"); nn = sum(1 for r in res.values() if r[2] == "Not now")
    assert (w1, w2, w3, nn) == (3, 4, 1, 2)
    w1h = sum(res[n][0] for n in (4, 8, 22)); assert w1h.quantize(D("0.01")) == D("8.00")
    grid = tbl(["Workflow", "Runs a month", "Manual min per run", "Hours a month", "Error cost + tier = risk", "Verdict"],
               rows, ["l", "r", "r", "r", "c", "l"])
    return f"""# Chapter 11: Choosing and Sequencing Your Workflows

You now hold 100 recipes. Nobody should run 100 of them, and nobody should start with the most interesting one. This chapter gives a selection method that uses your own volumes and your own error costs, a rule for putting workflows into waves, and a data-tier label that tells you how carefully to prepare the input. All figures below are invented to show the method; replace them with yours.

## Four numbers per workflow

For every workflow you are considering, write down four things. Ask the person who does the task now, and do not guess on their behalf.

- **Runs a month.** How many times the task is actually done, counted from a calendar or a log, not remembered.
- **Manual minutes per run.** Time one ordinary run with a clock. Include finding the input and tidying the result.
- **Error cost (1 to 3).** 1 means a slip is caught inside the team at no cost. 2 means a slip costs rework or a short apology. 3 means a slip reaches money, a legal record, safety or a customer's trust before anyone notices.
- **Data tier (1 to 3).** The tier labels in Appendix C: 1 is text you wrote or published, 2 is internal business information without personal identifiers, 3 is anything that may contain personal data, a contract, a money decision or a decision about a person.

## The rule

Write the rule before you see the scores, so you cannot bend it towards a favourite idea. This one is an example; change the thresholds if you wish, and keep the changed rule in writing.

1. Hours a month = runs x manual minutes / 60. This is the ceiling on the saving, not the saving: the check takes time too (Chapter 13).
2. If hours a month are under 2, the verdict is **Not now**. The gain is too small to justify a test and a routine.
3. Otherwise, risk = error cost + data tier. Risk 2 or 3 is **Wave 1**, risk 4 or 5 is **Wave 2**, risk 6 is **Wave 3**.

Wave 1 workflows are started first, one at a time. Wave 2 workflows need a named checker who is not the person who prepared the input. Wave 3 workflows touch money, contracts or people with a high error cost; start them only after Waves 1 and 2 have run steadily, and keep the check on every output.

## Worked example

The table scores ten workflows from this book for an invented small business. The inputs are invented; the verdicts are computed by the rule above.

{grid}
The rule gives {w1} Wave 1 workflows, {w2} Wave 2, {w3} Wave 3 and {nn} marked Not now. Three observations follow from the table.

- The Wave 1 workflows together have a ceiling of {w1h:.2f} hours a month. That is a modest but real amount, and the work involved carries little risk, which is where a first month belongs.
- Order status replies (32) have the largest volume of all, and still sit in Wave 2 because the input contains customer details. High volume does not cancel a high data tier.
- Invoice matching (41) has the same ceiling as order status replies, 5.00 hours, but lands in Wave 3 because an unnoticed error reaches a payment. The numbers do not say the workflow is bad. They say: not first.

## Sequencing: one workflow at a time

Run the waves like this. Each step needs the next chapter's test.

1. Pick one Wave 1 workflow. Write its card (Chapter 17), test it on 20 cases (Chapter 12) and time it (Chapter 13).
2. Run it for four weeks with every output checked. Hold a ten-minute review at the end of each week.
3. At week four decide keep, change or drop, in writing. Only then start the next workflow.
4. When three workflows are running steadily, add the first Wave 2 workflow, with its named checker.

Starting two workflows in the same week is a mistake for a practical reason: if errors rise, you cannot tell which change caused them.

## Checklist

- Four numbers written for each candidate workflow, from records or a stopwatch.
- The rule written down before scoring, with thresholds you chose.
- Exactly one workflow in its first four weeks at any time.
- Every Wave 2 and Wave 3 workflow has a named checker.
- A date in the diary for the keep, change or drop decision.

## Common mistakes

- Choosing by how impressive the output looks rather than by runs and minutes.
- Treating the hours ceiling as a promised saving.
- Scoring error cost as 1 because "we always catch it", without evidence that you do.
- Skipping the data tier because the sample input looked harmless.
"""

# ---------------------------------------------------------------- Chapter 12
def ch12():
    # run 1 of workflow 2 (policy-based reply) on 20 invented test cases
    comp = [("Normal: the policy answers the question", 10, 9), ("Missing: the policy does not answer", 4, 3),
            ("Edge: unusual wording, two questions in one", 3, 2), ("Out of scope or hostile input", 3, 3)]
    n = sum(c[1] for c in comp); passed = sum(c[2] for c in comp)
    assert (n, passed) == (20, 17)
    rate1 = D(passed) / D(n) * 100; assert rate1 == D("85")
    comp_rows = [(a, b, c, b - c) for a, b, c in comp]
    ctab = tbl(["Case type", "Cases", "Passed", "Failed"], comp_rows, ["l", "r", "r", "r"])
    fails = [("Invented a refund window not in the policy", "Critical"), ("Answered a missing-policy question instead of writing NOT COVERED", "Critical"),
             ("Reply was 140 words against a 100-word limit", "Minor")]
    assert len(fails) == n - passed
    crit = sum(1 for f in fails if f[1] == "Critical"); assert crit == 2
    ftab = tbl(["Failure", "Type"], fails)
    def upper(nn):  # 95% upper bound on failure rate when 0 failures seen in nn independent cases: solve (1-p)^nn = 0.05
        return 1 - 0.05 ** (1.0 / nn)
    u20, u40, u60 = upper(20), upper(40), upper(60)
    assert round(u20 * 100, 1) == 13.9 and round(u40 * 100, 1) == 7.2 and round(u60 * 100, 1) == 4.9
    assert abs((1 - u20) ** 20 - 0.05) < 1e-12
    r3 = 3 / 20; assert round(r3 * 100) == 15
    # comparing two prompt versions on the same 20 cases
    both, a_only, b_only, neither = 13, 1, 4, 2
    assert both + a_only + b_only + neither == 20 and both + a_only == 14 and both + b_only == 17
    pa, pb = 14, 17
    return f"""# Chapter 12: Testing a Workflow Before You Rely on It

None of the prompts in this book has been run against a live AI tool by the publisher, and each is marked untested. That is not a weakness to hide; it is the reason this chapter exists. You must test a workflow on your own tool, with your own wording, before it goes into your routine. A test needs a fixed set of cases, a pass rule written in advance, and a record.

## Build a test set of 20 cases

Twenty is a practical size: enough to show patterns, small enough to finish in an afternoon. Build the set once, keep it in a file, and reuse it. Use synthetic cases only, written by you or invented for the test. Where the real work involves personal data, follow Chapter 14 before any real case is used.

| Case type | How many | What it tests |
|---|---:|---|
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

{ctab}
The pass rate is {passed} out of {n}, which is {rate1:.0f}%. The three failures were:

{ftab}
Under the rule above the workflow is **not ready**, for two reasons: the pass rate is below 18 of 20, and there are {crit} critical failures. The pass rate alone would hide how serious the failures are. The fix is in the prompt or the policy text, not in the checker's patience. After editing the prompt to say "if the policy does not state a window, write NOT COVERED", the workflow is run again on 20 new cases of the same four types.

Suppose the second run passes 20 of 20. Does that show the workflow never fails? No. Twenty clean results are compatible with a failure rate that is still noticeable. If the true failure rate were p, the chance of 20 clean results in a row is (1 - p) to the power 20. Setting this equal to 5% gives p = {u20 * 100:.1f}%. In words: even a clean run of 20 cannot rule out a failure rate of about {u20 * 100:.1f}% (the quick "rule of three" estimate gives 3 / 20 = {r3 * 100:.0f}%). A clean run of 40 brings the bound to {u40 * 100:.1f}%, and of 60 to {u60 * 100:.1f}%. This is why the check on each real output stays in place after the test: the test lowers your worry, it does not remove it.

## Comparing two versions of a prompt

When you change a prompt, run both versions on the same cases and look at the cases where they differ. In the invented example, version A passed {pa} of 20 and version B passed {pb} of 20.

| | B passed | B failed | Total |
|---|---:|---:|---:|
| A passed | {both} | {a_only} | {pa} |
| A failed | {b_only} | {neither} | {20 - pa} |
| Total | {pb} | {20 - pb} | 20 |

The versions agree on {both + neither} cases and differ on {a_only + b_only}. B was better on {b_only} of those and A on {a_only}. That favours B, but five differing cases is a thin basis. Keep B, run a fresh set of 20 before relying on it, and record that the evidence so far is small.

## The test record

Keep one record per run. Without a date and a tool name, a test result cannot be compared later (Chapter 16).

| Field | Example entry |
|---|---|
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
"""

# ---------------------------------------------------------------- Chapter 13
def ch13():
    VALUE = D("15"); TOOL = D("20"); SETUP_H = D("6")  # invented: value of an hour, monthly tool cost, setup hours
    wf = [(4, 8, [14, 16, 15, 17, 13], [11, 10, 12, 9, 10]),
          (32, 60, [4, 5, 6, 5, 5], [3, 4, 3, 4, 3]),
          (41, 10, [32, 28, 35, 30, 30], [27, 31, 29, 26, 27])]
    rows = []; tot_h = D(0)
    for n, runs, man, ai in wf:
        mm = D(sum(man)) / 5; ma = D(sum(ai)) / 5; save = mm - ma; hrs = D(runs) * save / 60
        rows.append((n, T[n], runs, f"{mm:.1f}", f"{ma:.1f}", f"{save:.1f}", f"{hrs:.2f}")); tot_h += hrs
    assert [r[3] for r in rows] == ["15.0", "5.0", "31.0"] and [r[4] for r in rows] == ["10.4", "3.4", "28.0"]
    assert [r[5] for r in rows] == ["4.6", "1.6", "3.0"] and [r[6] for r in rows] == ["0.61", "1.60", "0.50"]
    assert tot_h.quantize(D("0.01")) == D("2.71")
    value = tot_h * VALUE; net = value - TOOL; setup = SETUP_H * VALUE
    assert value.quantize(D("0.01")) == D("40.70") and net.quantize(D("0.01")) == D("20.70") and setup == D("90")
    payback = setup / net; assert payback.quantize(D("0.01")) == D("4.35")
    half = tot_h / 2 * VALUE - TOOL; assert half.quantize(D("0.01")) == D("0.35")
    be = TOOL / VALUE; assert be.quantize(D("0.01")) == D("1.33")
    third = tot_h / 3 * VALUE - TOOL; assert third < 0 and third.quantize(D("0.01")) == D("-6.43")
    grid = tbl(["Workflow", "Runs a month", "Manual mean (min)", "With AI, check included (min)", "Saved per run (min)", "Hours saved a month"],
               [(f"{r[0]} {r[1]}",) + tuple(r[2:]) for r in rows], ["l", "r", "r", "r", "r", "r"])
    return f"""# Chapter 13: Measuring Time Saved and What It Costs

Every workflow card in this book ends with one measure. This chapter shows how to turn those measures into a decision: is the workflow worth keeping once the checking time and the tool cost are counted? The currency in the examples is "CU", an invented unit. Every figure is invented.

## Measure what actually happens

Take five ordinary runs of the manual method and time each one from start to finish. Then take five runs of the AI-assisted method, and time all of it: preparing the input, waiting, reading the output, checking it against the source, correcting it, and entering the result. The check is the part people leave out, and leaving it out turns a loss into an apparent gain.

Write the start and finish points down and use the same ones every time. Five runs give a rough mean, not a precise one; record the lowest and highest as well.

## Worked example

Three workflows were timed over five runs each. The minutes are invented.

{grid}
Calculations: mean manual minutes are the five times added and divided by five, and hours saved a month are runs x minutes saved per run / 60. Added together, the three workflows save {tot_h:.2f} hours a month on these numbers.

Look at the third row. Invoice matching saves {rows[2][5]} minutes a run on average, yet the individual with-AI times (27, 31, 29, 26, 27) include one run of 31 minutes, as long as the manual mean. A saving this small, with a high error cost, is exactly where a check can swallow the gain. The measured number supports a cautious verdict: keep the workflow on a trial, and keep checking every output.

## Put a value on the hours

Choose a value per hour and state it. In the example it is {VALUE:.0f} CU an hour, an invented figure. Use your own number, and use a conservative one: the hour is only worth that if it is spent on work that earns or saves money.

| Item | Working | Result |
|---|---|---:|
| Hours saved a month | from the table | {tot_h:.2f} h |
| Value of hours saved | {tot_h:.2f} x {VALUE:.0f} CU | {value:.2f} CU |
| Tool cost a month (invented) | | {TOOL:.2f} CU |
| **Net benefit a month** | {value:.2f} - {TOOL:.2f} | **{net:.2f} CU** |
| Set-up effort, once (6 hours of writing and testing, invented) | 6 x {VALUE:.0f} CU | {setup:.2f} CU |
| **Payback of set-up** | {setup:.0f} / {net:.2f} | **{payback:.2f} months** |

## Stress-test the result

Two questions show how fragile the gain is.

1. **Half the volume.** If the runs fall to half, hours saved fall to {tot_h / 2:.2f}, the value to {tot_h / 2 * VALUE:.2f} CU, and the net to {half:.2f} CU a month. The benefit is almost gone.
2. **Break-even hours.** The tool cost of {TOOL:.0f} CU is covered by {be:.2f} hours a month ({TOOL:.0f} / {VALUE:.0f}). Below that, the tool costs more than it saves. At one third of the volume the net is {third:.2f} CU.

This is why Chapter 11 puts volume first. A workflow that runs rarely can be a good idea and a poor investment.

## What the measure does not show

- It does not show quality. Two minutes saved on a reply that upsets a customer is a loss. Pair every time measure with the error measure from Chapter 12.
- It does not show effects on other people's time. If staff spend longer fixing the output downstream, the saving moved; it did not appear.
- It does not show whether the freed hours were used well. That is a management decision.

## A monthly measure table

| Workflow | Runs | Mean minutes with AI, check included | Corrections per 10 runs | Errors that reached the customer or a record | Keep, change or drop |
|---|---:|---:|---:|---:|---|
| (number and name) | | | | | |

Fill one row per live workflow each month. The last column is a decision, not a feeling.

## Checklist

- Five manual runs and five AI-assisted runs timed with the same start and finish.
- Checking and correcting time included in the AI-assisted time.
- Value per hour stated, conservative and your own.
- Half-volume and break-even calculations done before committing.
- Time measure always paired with an error measure.

## Common mistakes

- Timing the tool's output and ignoring the check.
- Using a high hourly value to make a weak case look strong.
- Comparing the best AI run with the average manual run.
- Reading a fall in minutes as a rise in quality.
"""
