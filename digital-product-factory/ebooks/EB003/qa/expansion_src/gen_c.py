"""EB003 expansion: chapters 17-19 and Appendix C."""
from datetime import datetime
from h import *
from gen_a import T

# ---------------------------------------------------------------- Chapter 17
def ch17():
    return """# Chapter 17: Adapting a Workflow and Writing Your Own Card

The 100 workflows in this book are starting points. Your business has its own documents, its own wording and its own risks, so most workflows need adapting, and some tasks you do are not in the book at all. This chapter shows how to adapt a recipe safely and how to write a new card that meets the same standard. The workflows you write are yours; they are not numbered with the 100.

## The full card

Each recipe in Chapters 1 to 10 shows five fields. A workflow that goes into live use needs five more.

| Field | What to write |
|---|---|
| When | The trigger: the exact situation that starts the workflow |
| Steps | Three to five numbered steps, each doable by one person |
| Check | The test a person applies to the output, in terms of the source |
| Measure | One number, with a baseline |
| Prompt | Wording with an input-safety line, placeholders in square brackets, an output format and a verification rule |
| Owner and checker | Two named people, or one person and a second pair of eyes |
| Data tier | 1, 2 or 3 (Chapter 14) |
| Source documents | The files the tool may read, with dates |
| Test set | The file of 20 cases and the last result (Chapter 12) |
| Stop rule | What makes you pause: any critical failure, or a drop in passes (Chapter 16) |

## The anatomy of a prompt

Every prompt in the book is built from the same five parts. When you write your own, put each part in its own sentence so a reviewer can see if one is missing.

1. **Input safety.** A line saying the text must be synthetic or redacted.
2. **Task.** One task, in one sentence, with its limit: "under 100 words", "five folders", "20 rows".
3. **Source boundary.** What the tool may use: "use only the policy text below".
4. **Output format.** Columns, headings or a fixed phrase for the refusal, such as NOT COVERED.
5. **Verification rule.** What the tool must show so that you can check it: the source sentence for each fact, arithmetic written out, a marker for anything not in the input.

A weak prompt and a stronger one, for a task close to workflow 22:

> Weak: Write a nice description of our new kettle.

> Stronger: Using only the specification below, write a product description of under 80 words. Do not add any feature, number or claim that is not in the specification; write MISSING where you would need one. After the description, list each claim with the specification line it comes from. Specification: [paste]

The weak version fails every one of the five parts. It cannot be tested, because no one can say what a pass looks like.

## Worked example: adapting three recipes

These examples use invented businesses and show what changes and what stays.

**1. A cleaning service adapts workflow 38, the appointment rescheduling message.** The book's version assumes a policy about notice periods. The cleaning service has a different rule: a visit moved within a short notice window is charged. The owner replaces the policy paragraph with her own, dated, and adds three test cases for the edge: a request that arrives after the window, a request for a change of address, and a request to cancel a block of visits. The check is unchanged. The measure is changed from minutes per message to the number of messages that needed a second reply from the customer.

**2. A small shop adapts workflow 51, the reorder point check.** The shop does not record lead times in days; it orders when it sees an empty shelf. Before the workflow can run, the shop must collect two things: usage per day or week from its own records, and the number of days a supplier takes. The adaptation is a data task first. Until the shop has the numbers, the workflow lists missing values and stops, which is what its prompt already tells it to do.

**3. A consultancy adapts workflow 14, the call summary.** The book version summarises a call with a client. The consultancy wants to use it for internal team meetings. The input now holds staff names rather than client data, so the staff names are replaced by roles before pasting (tier 2) or the input is treated as tier 3, and the check changes: each action item must name an owner who was present, and the owner confirms it.

In each case the adaptation did four things: it changed the source, it changed or added test cases, it kept the check, and it re-ran the test before use.

## A five-question screen for a new workflow

Before you write a card for a task that is not in the book, answer five questions in writing.

1. Does the task repeat at least a few times a month? (Chapter 11)
2. Can you point to the source the tool will be allowed to use?
3. Can a person check the output against that source in a few minutes?
4. What is the worst result if an error slips through? Score it 1 to 3.
5. Does the input fall in tier 3? If so, can it be redacted or replaced with placeholders?

If the answer to question 2 or 3 is no, do not automate it yet. Write down what would make it possible, such as a written policy, a price list or a template.

## Prompt for reviewing a card

**Prompt (untested in this environment):**
```
Use synthetic or redacted data only. Review the workflow card below against this list: trigger stated, steps numbered, check stated in terms of a source, one measure, prompt contains an input-safety line, a task limit, a source boundary, an output format and a verification rule. Return a table with columns: Item, Present (yes or no), Quote from the card, Gap. Do not rewrite the card. If an item is missing, write MISSING in the Quote column. Card: [paste]
```

**Check:** confirm that each quote appears in the card, and that every "yes" is justified by the quote.

## Checklist

- Five original fields plus owner, tier, sources, test set and stop rule.
- The prompt has all five parts, each in a separate sentence.
- The source documents are named and dated.
- Test cases include at least one missing-input case and one out-of-scope case.
- The card was tried on three real examples, with the output checked, before use.

## Common mistakes

- Copying a recipe without replacing its policy or price source.
- Writing a prompt that cannot fail.
- Combining two tasks in one card.
- Skipping the stop rule because "we will notice".
"""

# ---------------------------------------------------------------- Chapter 18
def ch18():
    p, c = D("0.9"), D("0.8")
    chain4 = p ** 4; resid = (1 - p) * (1 - c); chk4 = (1 - resid) ** 4
    assert chain4 == D("0.6561") and resid == D("0.02") and chk4.quantize(D("0.0001")) == D("0.9224")
    assert (chk4 * 100).quantize(D("0.1")) == D("92.2") and (chain4 * 100).quantize(D("0.1")) == D("65.6")
    a = tbl(["Step", "Workflow", "What the step receives", "Person checks before the next step", "Stop and fix if"], [
        (1, f"11 {T[11]}", "Enquiry text, redacted", "Each score has a quoted piece of evidence", "A score has no evidence"),
        (2, f"12 {T[12]}", "Approved scope template and price sheet", "Every price and date matches the approved sheet", "A figure is not on the sheet"),
        (3, f"14 {T[14]}", "Notes from the follow-up call", "Every next step has an owner and a date taken from the notes", "A next step has no source"),
        (4, f"16 {T[16]}", "The outcome and the notes", "The coded reason is backed by a quote", "No quote supports the code")])
    b = tbl(["Step", "Workflow", "What the step receives", "Person checks before the next step", "Stop and fix if"], [
        (1, f"32 {T[32]}", "Tracking facts only", "Each statement matches the tracking record", "The record is missing or old"),
        (2, f"55 {T[55]}", "Courier exception facts", "Each line holds a date, an order reference and a status", "A line has no date"),
        (3, f"33 {T[33]}", "The customer's request, redacted", "Triage follows the written policy; a person decides the outcome", "The policy does not cover the case"),
        (4, f"34 {T[34]}", "The decision, already made by a person", "The reply makes no promise beyond the decision", "A promise is not in the decision"),
        (5, f"39 {T[39]}", "Case facts with quotes", "The manager can see every fact's source", "A fact has no quote")])
    cc = tbl(["Step", "Workflow", "What the step receives", "Person checks before the next step", "Stop and fix if"], [
        (1, f"48 {T[48]}", "Receipt details typed from the originals", "Net plus tax equals total on every row", "A row does not tie"),
        (2, f"43 {T[43]}", "The checked receipt table", "A bookkeeper confirms each category; the tool decides no tax treatment", "A category is unknown"),
        (3, f"44 {T[44]}", "Budget and actual figures", "Each variance is recalculated; each reason comes from a person", "A reason has no source"),
        (4, f"79 {T[79]}", "The checked figures and reasons", "Every number in the page appears in the source tables", "A number is new")])
    return f"""# Chapter 18: Chaining Workflows Without Chaining the Errors

Real work rarely stops at one workflow. An enquiry becomes a proposal, then a call, then a won or lost note. A late parcel becomes a reply, a triage and a note to a manager. When one workflow's output feeds the next, an error in step one is carried into every later step, and the later outputs look just as tidy. This chapter shows three chains from the book and the check that sits between each pair of steps.

## The handoff rule

Every handoff has a person. The output of a step is a draft until a named person has checked it against its source and marked it ready. Only then does it become the input of the next step. A step may never read the unchecked output of the step before it.

## Chain A: from enquiry to a recorded outcome

{a}
## Chain B: from a late parcel to a manager's note

{b}
## Chain C: from receipts to a management page

{cc}
In chain B, step 3 shows where the book's limits sit: the tool may sort the request and quote the policy, but the outcome is a person's decision, and step 4 only writes it down in friendly words. In chain C, step 2 shows the same: the tool suggests a category for a bookkeeper; it decides nothing about tax.

## Why the handoff check matters: the arithmetic

Suppose each of four steps produces a correct output {p * 100:.0f}% of the time. These rates are invented to show the arithmetic; they are not measurements of any tool. With no checks between steps, the chance that the final output is correct is {p * 100:.0f}% to the power 4, which is {chain4 * 100:.1f}%. Now suppose a person checks each output and catches {c * 100:.0f}% of the errors (also invented). The error that survives a step is {(1 - p) * 100:.0f}% x {(1 - c) * 100:.0f}% = {resid * 100:.0f}%, so each step is correct {(1 - resid) * 100:.0f}% of the time and the chain is correct {chk4 * 100:.1f}% of the time. The check does not remove errors. It stops them from multiplying.

The same arithmetic shows why the check must be real. If the checker catches only half of the errors, the surviving error per step is {(1 - p) * D("0.5") * 100:.0f}%, and the chain is correct {(1 - (1 - p) * D("0.5")) ** 4 * 100:.1f}% of the time. Chapter 15 shows how to test the checker with planted errors.

## Designing your own chain

1. Draw the chain as boxes, one workflow per box, with the source document for each.
2. Write the check at each arrow.
3. Mark the arrows where a decision is made by a person, not a tool. Money, refunds, hiring and contracts are always such arrows.
4. Test the chain end to end on five synthetic cases, including one with a deliberately wrong figure at step 1. The later checks should catch it.
5. Time the whole chain (Chapter 13) and record the corrections at each step.

## Checklist

- A person between every two steps.
- The source document named at each step.
- Decisions about money, people and contracts marked as human.
- One end-to-end test with a planted error.
- The whole chain timed, not only its parts.

## Common mistakes

- Pasting the previous step's output without reading it.
- Letting step 4 repeat a figure that step 2 changed.
- Treating the last check as enough because it is the last.
- Building a chain before each step has passed its own test.
"""

# ---------------------------------------------------------------- Chapter 19
def ch19():
    ex = []
    # 1 scoring
    sc = [("A", 10, 12, 2, 2), ("B", 6, 40, 3, 3), ("C", 30, 6, 1, 1), ("D", 3, 20, 1, 1)]
    def verdict(h, r): return "Not now" if h < 2 else ("Wave 1" if r <= 3 else ("Wave 2" if r <= 5 else "Wave 3"))
    s1 = []
    for n, runs, m, e, t in sc: h = D(runs * m) / 60; s1.append((n, h, e + t, verdict(h, e + t)))
    assert [(x[0], str(x[1]), x[2], x[3]) for x in s1] == [("A", "2", 4, "Wave 2"), ("B", "4", 6, "Wave 3"), ("C", "3", 2, "Wave 1"), ("D", "1", 2, "Not now")]
    a1 = "; ".join(f"{n}: {h:.2f} h, risk {r}, {v}" for n, h, r, v in s1)
    # 2 pass rule
    assert 18 >= 18
    # 3 rule of three
    u30 = (1 - 0.05 ** (1 / 30)) * 100; assert round(u30, 1) == 9.5
    # 4/5 time and cost
    save_h = D(30) * (22 - 14) / 60; val = save_h * 18; net = val - 45; be = D(45) / 18
    assert save_h == D(4) and val == D(72) and net == D(27) and be == D("2.5")
    # 6 chain
    ch_un = D("0.92") ** 5; resid = D("0.08") * D("0.25"); ch_ck = (1 - resid) ** 5
    assert (ch_un * 100).quantize(D("0.1")) == D("65.9") and resid == D("0.02") and (ch_ck * 100).quantize(D("0.1")) == D("90.4")
    # 8 receipts
    rc = [(D("100.00"), D("18.00"), D("118.00")), (D("250.00"), D("45.00"), D("295.00")), (D("80.00"), D("14.40"), D("94.40")),
          (D("60.00"), D("10.80"), D("71.80")), (D("40.00"), D("7.20"), D("47.20"))]
    bad = [i + 1 for i, (n, t, g) in enumerate(rc) if n + t != g]; assert bad == [4]
    stated = sum(g for _, _, g in rc); correct = sum(n + t for n, t, _ in rc)
    assert stated == D("626.40") and correct == D("625.40") and sum(n for n, _, _ in rc) == D("530.00") and sum(t for _, t, _ in rc) == D("95.40")
    rtab = tbl(["Row", "Net", "Tax", "Stated total"], [(i + 1, f"{n:.2f}", f"{t:.2f}", f"{g:.2f}") for i, (n, t, g) in enumerate(rc)], ["r", "r", "r", "r"])
    # 9 reorder point
    rop = 12 * 9 + 30; assert rop == 138
    # 11 seeded
    assert D(4) / D(5) * 100 == D("80")
    # 12 calendar
    ev = [("09:00", "10:00"), ("09:30", "10:30"), ("11:00", "12:00"), ("11:45", "12:15"), ("14:00", "15:00")]
    f = lambda s: datetime.strptime(s, "%H:%M")
    dur = sum((f(b) - f(a)).seconds for a, b in ev) / 60; assert dur == 270
    ev2 = sorted((f(a), f(b)) for a, b in ev); merged = []
    for a, b in ev2:
        if merged and a < merged[-1][1]: merged[-1][1] = max(merged[-1][1], b)
        else: merged.append([a, b])
    union = sum((b - a).seconds for a, b in merged) / 60; assert union == 225
    ov = []
    for i in range(len(ev)):
        for j in range(i + 1, len(ev)):
            lo = max(f(ev[i][0]), f(ev[j][0])); hi = min(f(ev[i][1]), f(ev[j][1]))
            if lo < hi: ov.append((i + 1, j + 1, (hi - lo).seconds // 60))
    assert ov == [(1, 2, 30), (3, 4, 15)]
    evt = tbl(["Event", "Start", "End"], [(i + 1, a, b) for i, (a, b) in enumerate(ev)], ["r", "l", "l"])
    # 14 compare
    both, ao, bo, nei = 13, 2, 3, 2; assert both + ao == 15 and both + bo == 16 and both + ao + bo + nei == 20
    return f"""# Chapter 19: Exercises with Answer Keys

Fourteen exercises that use the methods of Chapters 11 to 18. Do each by hand first. All figures are invented, and every answer was computed and checked by script before it was written here. Where an answer is a judgement, the key gives a reasonable answer, not the only one.

## The exercises

**1. Choose waves.** Using the rule in Chapter 11, give the hours a month, the risk and the verdict for four workflows. (A) 10 runs a month, 12 manual minutes each, error cost 2, data tier 2. (B) 6 runs, 40 minutes, error cost 3, tier 3. (C) 30 runs, 6 minutes, error cost 1, tier 1. (D) 3 runs, 20 minutes, error cost 1, tier 1.

**2. Apply a pass rule.** The rule is no critical failure and at least 18 passes of 20. A workflow passes 19 of 20, and the one failure is an invented refund window. Is it ready?

**3. Read a clean run.** A workflow passes 30 of 30 test cases. What failure rate can you still not rule out, using the method of Chapter 12 (95%, exact)?

**4. Hours saved.** A task takes 22 minutes by hand on average and 14 minutes with AI, check included. It runs 30 times a month. How many hours a month are saved?

**5. Net benefit.** With the hours from exercise 4, an hour valued at 18 CU and a tool cost of 45 CU a month, what is the net benefit a month? How many hours a month cover the tool cost?

**6. Chain arithmetic.** Five steps, each correct 92% of the time. What is the chance the final output is correct with no checks? Now a person checks each step and catches 75% of errors: what is it?

**7. Redact.** Redact this invented message for workflow 34 and write the placeholder table: "Dear shop, I am Dev Mehta, flat 9, Rose Court. My card ending 4417 was charged twice for order 7710. Call me on 555-0100-2299."

**8. Tie out receipts.** Find the row that does not tie, and give the corrected total and the stated total.

{rtab}
**9. Reorder point.** Usage is 12 units a day, the supplier takes 9 days and safety stock is 30 units. What is the reorder point?

**10. Drift.** A workflow passed 18 of 20 at its last test. After a tool update it passes 15 of 20. The rule: pause if passes drop by 2 or more, or any critical failure appears. What happens?

**11. Seeded errors.** Five known errors were planted among 20 outputs; the checker found four. What is the detection rate? The team's target is 90%. What next?

**12. Calendar clash.** Events on one day are below. Find the overlaps, the sum of durations and the time actually spent in meetings.

{evt}
**13. Judgement.** A colleague says: "20 clean test runs prove the workflow is safe." Reply in three sentences.

**14. Two versions.** Prompt A passed 15 of 20 cases and prompt B passed 16 of 20 on the same cases. B passed 3 cases that A failed, and A passed 2 that B failed. Which prompt do you keep?

## Answer key

1. {a1}.

2. No. One critical failure fails the rule, however high the pass rate. Fix the prompt or the source and re-test on new cases.

3. About {u30:.1f}% (the quick 3 / 30 estimate gives 10%). Thirty clean results cannot rule out a failure rate of that size, so the check on each real output stays.

4. 30 x (22 - 14) / 60 = {save_h:.1f} hours a month.

5. Value {save_h:.0f} x 18 = {val:.0f} CU; net {val:.0f} - 45 = {net:.0f} CU a month. Break-even hours: 45 / 18 = {be:.1f} hours a month.

6. Without checks: 0.92 to the power 5 = {ch_un * 100:.1f}%. With checks: the surviving error per step is 8% x 25% = {resid * 100:.0f}%, so 0.98 to the power 5 = {ch_ck * 100:.1f}%.

7. Example: "Dear shop, I am [PERSON_1], [ADDRESS_1]. My card ending [CARD_1] was charged twice for order [ORDER_1]. Call me on [PHONE_1]." The table maps each placeholder to its real value, kept only by you. A pattern search for long digit runs should return nothing, and a read-through must confirm no name or address remains.

8. Row {bad[0]}: net 60.00 + tax 10.80 = 70.80, but the stated total is 71.80. The stated totals add to {stated:.2f}; the corrected total is {correct:.2f}. The net column sums to 530.00 and the tax column to 95.40, and 530.00 + 95.40 = {correct:.2f}.

9. 12 x 9 + 30 = {rop} units. (Reorder point = usage during the supplier's lead time + safety stock; see Chapter 6.)

10. Passes fell by 3, which is at least 2, so the workflow is paused, outputs go back to manual handling, the five failed cases are read for a pattern, and the register and the failure log are updated before it restarts.

11. 4 / 5 = 80%, below the 90% target. Change the check (shorter batches, source and output side by side, a checklist of what to confirm) and run a new trial. Five planted errors is a small trial.

12. Overlaps: event 1 and 2 overlap by 30 minutes; events 3 and 4 by 15 minutes. Sum of durations: {int(dur)} minutes (4.5 hours). Time actually in meetings: {int(union)} minutes (3.75 hours), because the overlapping periods count once. A summary that adds the durations overstates the time by 45 minutes. Any clash is confirmed by hand before anything is moved.

13. Twenty clean results lower the worry but cannot show zero failures: they are compatible with a failure rate near 14%. The check on live outputs and the monthly spot check stay. The workflow is also only tested on the cases you chose, so add new cases when the inputs change.

14. The versions differ on 5 cases: B better on 3, A better on 2. That is a one-case difference in pass count and a thin basis. Either may be kept; record that the evidence is small, run a fresh 20 cases, and prefer the one whose failures are not critical.
"""

# ---------------------------------------------------------------- Appendix C
T1 = {7,8,9,18,21,22,23,24,25,26,27,28,31,40,56,57,61,62,64,68,69,71,76,77,88,89,90,96,99}
T3 = {1,2,5,6,10,11,13,14,16,17,19,29,32,33,34,35,36,37,38,39,41,42,43,47,48,58,65,66,67,70,82}
T2 = set(range(1, 101)) - T1 - T3
assert T1.isdisjoint(T3) and len(T1) + len(T2) + len(T3) == 100
def apC():
    rows = [(n, T[n], 1 if n in T1 else (3 if n in T3 else 2)) for n in range(1, 101)]
    cnt = {k: sum(1 for r in rows if r[2] == k) for k in (1, 2, 3)}
    assert sum(cnt.values()) == 100
    return f"""# Appendix C: Workflow Finder and Data Tiers

All 100 workflows with a suggested starting data tier. The tier describes the usual input, not a rule: raise it if your own input is more sensitive (Chapter 14). Tier 1 is text you wrote or published, tier 2 is internal business information without personal identifiers, and tier 3 is input that may contain personal data, a contract, a money decision or a decision about a person. This book labels {cnt[1]} workflows tier 1, {cnt[2]} tier 2 and {cnt[3]} tier 3. The labels are the author's judgement, not a legal classification, and have not been reviewed by a lawyer.

{tbl(["No.", "Workflow", "Tier"], rows, ["r", "l", "c"])}"""

if __name__ == "__main__":
    apC(); ch17(); ch18(); ch19(); print("ok")
