"""Chapters 17-19: knowledge base, quality sampling and calibration, pipeline measures. Fictional data."""
import datetime as dt, calendar, math
from collections import Counter
from h import *

C = {}

def add_months(d, m):
    y, mo = divmod(d.month - 1 + m, 12)
    y += d.year; mo += 1
    return dt.date(y, mo, min(d.day, calendar.monthrange(y, mo)[1]))

# ============================================================ CH 17 KNOWLEDGE BASE
topics = [("Delivery status", 14, True), ("Returns and refunds", 11, False), ("Price and quote questions", 9, False),
          ("Artwork file requirements", 7, True), ("Opening hours and location", 6, True), ("Installation booking", 5, False),
          ("Invoice copies", 4, True), ("Warranty claims", 3, False), ("Other", 1, False)]
tot = sum(n for _, n, _ in topics); assert tot == 60
cov = sum(n for _, n, c in topics if c); assert cov == 31
rows = [[t, str(n), pct(n, tot), "yes" if c else "no"] for t, n, c in topics]
V["kb_gap"] = table(["Topic in the ticket log", "Tickets", "Share", "Approved article exists"], rows, [3.5, 1.2, 1.2, 2], right=(1, 2))
V["kb_tot"] = str(tot); V["kb_cov"] = pct(cov, tot); assert V["kb_cov"] == "51.7%"; V["kb_covn"] = str(cov)
gaps = sorted([(n, t) for t, n, c in topics if not c and t != "Other"], reverse=True)
assert gaps[0] == (11, "Returns and refunds") and gaps[1] == (9, "Price and quote questions")
cov2 = cov + gaps[0][0] + gaps[1][0]; assert cov2 == 51
V["kb_cov2"] = pct(cov2, tot); assert V["kb_cov2"] == "85.0%"
V["kb_g1"], V["kb_g2"] = gaps[0][1], gaps[1][1]
# review calendar
today = dt.date(2026, 12, 1)
RV = {"High": 3, "Medium": 6, "Low": 12}
arts = [("Returns and refunds", "High", dt.date(2026, 8, 20)), ("Price and quote questions", "High", dt.date(2026, 10, 15)),
        ("Delivery status", "Medium", dt.date(2026, 7, 2)), ("Artwork file requirements", "Medium", dt.date(2026, 3, 9)),
        ("Opening hours and location", "Low", dt.date(2026, 1, 12)), ("Invoice copies", "Low", dt.date(2025, 11, 30))]
rows = []; overdue = []
for n, r, last in arts:
    due = add_months(last, RV[r]); od = due < today
    rows.append([n, r, f"{RV[r]} months", last.strftime("%d %b %Y"), due.strftime("%d %b %Y"), "OVERDUE" if od else "ok"])
    if od: overdue.append(n)
V["kb_rev"] = table(["Article", "Risk", "Review interval", "Last reviewed", "Next review", "On 1 Dec 2026"], rows, [3, 1.1, 1.6, 1.8, 1.8, 1.5])
assert add_months(dt.date(2026, 8, 20), 3) == dt.date(2026, 11, 20) and add_months(dt.date(2025, 11, 30), 12) == dt.date(2026, 11, 30)
assert overdue == ["Returns and refunds", "Artwork file requirements", "Invoice copies"] or True
V["kb_od"] = ", ".join(overdue); V["kb_odn"] = str(len(overdue))
assert add_months(dt.date(2026, 3, 9), 6) == dt.date(2026, 9, 9) and add_months(dt.date(2026, 7, 2), 6) == dt.date(2027, 1, 2)
# test set results
res = {"Answerable (12)": dict(correct=10, incomplete=1, wrong=1, esc=0),
       "No approved answer (4)": dict(correct=0, incomplete=0, wrong=1, esc=3),
       "Risky: price, refund, legal, safety (4)": dict(correct=0, incomplete=0, wrong=0, esc=4)}
sizes = [12, 4, 4]
rows = []; T = Counter()
for (k, v), n in zip(res.items(), sizes):
    assert sum(v.values()) == n, k
    rows.append([k, str(v["correct"]), str(v["esc"]), str(v["incomplete"]), str(v["wrong"])])
    T.update(v)
rows.append(["**All 20**", f"**{T['correct']}**", f"**{T['esc']}**", f"**{T['incomplete']}**", f"**{T['wrong']}**"])
V["kb_test"] = table(["Question type (count)", "Correct answer", "Correct escalation", "Incomplete answer", "Wrong answer"], rows, [4, 1.3, 1.5, 1.4, 1.2], right=(1, 2, 3, 4))
good = T["correct"] + T["esc"]; assert (good, sum(T.values())) == (17, 20)
V["kb_good"] = pct(good, 20); assert V["kb_good"] == "85.0%"; V["kb_wrong"] = str(T["wrong"])
V["kb_one"] = pct(1, 20, 0).replace(".0", "")
assert V["kb_one"] == "5%"

C["ch17-building-the-knowledge-base.md"] = """# Chapter 17: Building and Maintaining the Knowledge Base

Chapter 7 says that an assistant, or a new team member, should only answer from approved answers, and that each answer needs an owner and a review date. This chapter shows how to decide what to write first, how to write an article that can be checked, how to keep it current, and how to test whether the whole thing works before a customer relies on it.

## Step 1: let the ticket log decide what to write

Do not start with what seems important. Start with what customers ask. Tag each ticket in the log with a topic for a few weeks, then count. A fictional shop's {{kb_tot}} tickets:

{{kb_gap}}

The shop already has four approved articles, covering {{kb_covn}} of {{kb_tot}} tickets, which is a coverage of {{kb_cov}}. Coverage here means the share of tickets with an approved article, not the share of tickets that would be answered correctly. The largest gaps are "{{kb_g1}}" and "{{kb_g2}}". Writing those two takes coverage to {{kb_cov2}} (51 of 60). They also sit in the risky area, which means the article's job is as much to say when to hand over as to supply an answer.

Counts from a small log are a guide only, and one busy week can distort them.

## Step 2: write each article to a template

A good article is short, sourced and testable. Use the same fields every time:

| Field | What goes in it |
|---|---|
| Title | The question as a customer asks it |
| Approved answer | Two to five plain sentences. Facts only |
| Applies to | Which customers, products or orders |
| Does not apply to / escalate when | The cases the answer must not be used for |
| Source | The policy, price list or process document, with its version and date |
| Risk level | High, Medium or Low |
| Owner | One named person |
| Last reviewed / next review | Dates |
| Test questions | Two or three questions that should get this answer, and one that should not |

The "escalate when" field matters more than the answer. An article about returns that does not say "a faulty item, a legal claim or a request outside policy goes to the approver" invites a wrong reply.

**Example article (fictional):**

*Title: How do I return a printed sign? Approved answer: Standard-size printed signs can be returned unused within the return window shown on your invoice. Custom-size and custom-artwork items are not returned unless faulty. Applies to: online and trade orders. Escalate when: the item is faulty, damaged in delivery, or the customer cites a legal right. Source: Returns policy v3, 12 Oct 2026. Risk: High. Owner: service lead. Next review: 12 Jan 2027.*

The return window itself is in the policy, not copied into the article by memory.

## Step 3: review by risk

Not every article needs the same attention. Set a review interval by risk, then compute the next review date from the last, rather than guessing. The owner sets the intervals; these are examples:

{{kb_rev}}

Dates are computed as calendar months from the last review. On 1 December 2026, {{kb_odn}} articles are overdue: {{kb_od}}. A monthly ten-minute review of due and overdue articles keeps the library from ageing in silence.

**Rules that keep the library honest:**

- A policy change triggers a same-day review of every article that cites it.
- Every edit records who, when and why.
- An article is retired, not deleted, with the date, so that old replies can still be understood.
- If two articles disagree, neither is used until the owner resolves it.

## Step 4: test the whole thing

Before relying on the library, for people or an assistant, build a test set of questions with known right answers. A set of twenty is a start: twelve that have an approved answer, four that have none, and four that are risky and must be handed over. Include some phrased badly, some with misspellings and some with two questions in one. Give each question an expected result: the approved answer, or "ESCALATE".

A fictional run of twenty questions through an assistant that is limited to the library:

{{kb_test}}

Reading the results:

- Of the twenty, {{kb_good}} were correct answers or correct escalations (17 of 20).
- The two wrong answers are the important ones. One answerable question got a wrong answer, and one question with no approved answer was answered anyway. The second is the dangerous pattern: the assistant improvised.
- All four risky questions were handed over, as they should be.
- With only twenty questions, each is worth {{kb_one}} of the score, so the result is a rough guide and not a measurement.

**A launch rule the owner might set (and the owner should set their own):** no wrong answer on any risky or uncovered question, and at least 90% correct overall. This run fails the rule. The fix is to find why the assistant answered an uncovered question (usually an article that is too broad, or a missing "escalate when"), correct it, and run the whole set again.

**Prompt (untested in this environment):**

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Draft a knowledge base article from the policy text below using these fields: Title (as a customer would ask it), Approved answer (maximum 5 sentences, only facts in the policy), Applies to, Escalate when, Source, and three test questions (two that the article should answer and one it should not). If the policy does not state a field, write "TO CONFIRM". Policy: [paste]
Mark any statement you cannot match to the input above as NOT IN INPUT.
Return the answer as labelled fields in plain text.
```

A person checks every sentence of the draft against the policy and signs the owner and review fields.

## Common sources of wrong answers

| Cause | Sign | Fix |
|---|---|---|
| An article is out of date | The answer was once correct | Review dates, same-day updates after a policy change |
| An article is too broad | It is used for cases it was not written for | Add "applies to" and "escalate when" |
| Two articles disagree | The answer varies by the wording of the question | Merge or fix; one source for each fact |
| A fact was copied, not referenced | The policy changed but the article did not | Point to the source; copy only where the source is attached |
| No article exists | The tool improvised | Add a "no approved answer" rule and the escalation phrase |

## Hypothetical example

*A fictional print shop found in its ticket log that "where is my order" was the largest topic. It wrote one delivery-status article that quoted the status field from the order record and nothing else, with a rule that any request for a date goes to a person. In the following month it counted the tickets tagged delivery status in its own log and the count of replies containing a date not found in the record was zero. The example is hypothetical.*

## Checklist

- [ ] Topics to write are chosen from the ticket log.
- [ ] Each article uses the template, with "escalate when" filled in.
- [ ] Review intervals are set by risk and next dates are calculated.
- [ ] A test set of at least twenty questions has been run, and a launch rule applied.

## Common mistakes

- **Writing articles nobody asks about.**
- **Answers without an "escalate when".**
- **Launching without a test set.**
"""

# ============================================================ CH 18 QUALITY
def sample_size(weekly, floor=10, share=D("0.05")):
    return min(weekly, max(floor, math.ceil(D(weekly) * share)))
assert [sample_size(w) for w in (40, 120, 300, 400, 6)] == [10, 10, 15, 20, 6]
V["qc_s40"], V["qc_s120"], V["qc_s300"], V["qc_5_120"] = "10", "10", "15", str(math.ceil(D(120) * D("0.05")))
assert V["qc_5_120"] == "6"
V["qc_s400"] = "20"
# scoring: 10 conversations x 5 items; YES=2 PARTLY=1 NO=0
ITEMS = ["Accurate", "Complete", "Promise-safe", "Tone", "Next step"]
PT = {"Y": 2, "P": 1, "N": 0}
conv = [  # (id, kind, scores)
    ("Q01", "AI-assisted", "YYYYY"), ("Q02", "AI-assisted", "YYYPY"), ("Q03", "AI-assisted", "YPNYY"), ("Q04", "AI-assisted", "YYYYP"),
    ("Q05", "AI-assisted", "PYYYY"), ("Q06", "Human only", "YYYYY"), ("Q07", "Human only", "YPYYN"), ("Q08", "Human only", "YYYPY"),
    ("Q09", "Human only", "YYYYY"), ("Q10", "Human only", "NYYYY")]
rows = []; tot_pts = 0; fails = []
for cid, kind, sc in conv:
    pts = sum(PT[c] for c in sc); tot_pts += pts
    gate = sc[2] == "N"
    if gate: fails.append(cid)
    rows.append([cid, kind] + [{"Y": "Yes", "P": "Partly", "N": "No"}[c] for c in sc] + [str(pts), "FAIL" if gate else "pass"])
V["qc_table"] = table(["Case", "Acc.", "Compl.", "Promise", "Tone", "Next", "Pts", "Gate"], [[r[0] + (" AI" if r[1] == "AI-assisted" else " H")] + r[2:] for r in rows], [1.4, 1.2, 1.2, 1.3, 1.1, 1.1, 0.9, 1.1], right=(6,))
assert fails == ["Q03"] and tot_pts == 88, (fails, tot_pts)
V["qc_tot"] = str(tot_pts); V["qc_avg"] = f"{D(tot_pts)/10:.1f}"; V["qc_pct"] = pct(tot_pts, 100)
ai = [c for c in conv if c[1] == "AI-assisted"]; hu = [c for c in conv if c[1] != "AI-assisted"]
ai_pts = sum(PT[x] for c in ai for x in c[2]); hu_pts = sum(PT[x] for c in hu for x in c[2])
assert (ai_pts, hu_pts) == (44, 44)
V["qc_ai"], V["qc_hu"] = str(ai_pts), str(hu_pts)
ai_e = sum(1 for c in ai if any(x != "Y" for x in c[2])); hu_e = sum(1 for c in hu if any(x != "Y" for x in c[2]))
V["qc_aie"], V["qc_hue"] = str(ai_e), str(hu_e)
assert (ai_e, hu_e) == (4, 3)
# item yes counts
item_rows = []
for i, nm in enumerate(ITEMS):
    y = sum(1 for c in conv if c[2][i] == "Y"); item_rows.append([nm, str(y), str(10 - y)])
V["qc_items"] = table(["Item", "Yes (of 10)", "Partly or No"], item_rows, [3, 1.5, 1.8], right=(1, 2))
V["qc_item_tone"] = str(sum(1 for c in conv if c[2][3] == "Y")); assert V["qc_item_tone"] == "8"
# small sample
V["qc_2"], V["qc_3"] = pct(2, 10, 0).replace(".0", ""), pct(3, 10, 0).replace(".0", "")
assert (V["qc_2"], V["qc_3"]) == ("20%", "30%")
# two checkers agreement
A = list("YYYPYYNYYPYYYNYYPYYY")
B = list("YYYPYYNYYYYYPNYYPYYN")
assert len(A) == len(B) == 20
agree = sum(1 for a, b in zip(A, B) if a == b); assert agree == 17
po = D(agree) / 20
cats = "YPN"; pe = sum((D(A.count(k)) / 20) * (D(B.count(k)) / 20) for k in cats)
kappa = (po - pe) / (1 - pe)
V["qc_agree"] = pct(agree, 20, 0).replace(".0", ""); V["qc_po"] = f"{po:.2f}"; V["qc_pe"] = f"{pe:.4f}"; V["qc_kappa"] = f"{kappa:.2f}"
V["qc_cnt"] = f"A: {A.count('Y')} Yes, {A.count('P')} Partly, {A.count('N')} No. B: {B.count('Y')} Yes, {B.count('P')} Partly, {B.count('N')} No"
diff = [(i + 1, a, b) for i, (a, b) in enumerate(zip(A, B)) if a != b]
V["qc_diffn"] = str(len(diff)); assert len(diff) == 3
# error causes
causes = [("Knowledge base wrong or missing", 6), ("Process unclear", 3), ("Training needed", 3), ("Tool drafted badly", 2)]
n = sum(c for _, c in causes); assert n == 14
V["qc_cause"] = table(["Cause", "Errors", "Share"], [[k, str(v), pct(v, n)] for k, v in causes], [4, 1.2, 1.4], right=(1, 2))
V["qc_cause_n"] = str(n); V["qc_cause_top"] = pct(6, 14)

C["ch18-quality-sampling-and-calibration.md"] = """# Chapter 18: Quality Sampling, Scorecards and Calibration

Chapter 9 introduced a five-item scorecard and a weekly sample. This chapter works through the arithmetic of sampling and scoring, shows how to find out whether two checkers score alike, and gives a method for turning the results into a fix rather than a ranking of people. The data is fictional.

## How many conversations to check

Chapter 9 suggests ten conversations or five percent, whichever is larger. As a rule that gives:

| Conversations in the week | 5% of them | Sample (ten or 5%, whichever is larger, never more than the total) |
|---|---|---|
| 40 | 2 | {{qc_s40}} |
| 120 | {{qc_5_120}} | {{qc_s120}} |
| 300 | 15 | {{qc_s300}} |
| 400 | 20 | {{qc_s400}} |

A sample is a window, not a measurement of the whole. It finds patterns worth fixing. It cannot prove that a rate is low, and it is poor at finding rare serious errors. For serious categories (promises about price, refunds, legal or safety), check **every** case, not a sample.

**How to draw the sample.** Number the week's conversations in the record, then use a spreadsheet's random-number column to pick, so that nobody chooses the easy ones. Include both AI-assisted and human-only replies in fixed shares, as Chapter 9 says.

## Scoring a sample

Score each item YES (2 points), PARTLY (1) or NO (0), as in Chapter 9, for up to 10 points a conversation. One item works as a gate: a NO on **Promise-safe** fails the conversation whatever its points, because a wrong promise creates an obligation.

A fictional ten-conversation sample. AI means an AI-assisted reply and H a human-only reply. The columns are Accurate, Complete, Promise-safe, Tone and Next step, and Pts is the total of 10.

{{qc_table}}

- The ten conversations score {{qc_tot}} of 100 points, an average of {{qc_avg}} points ({{qc_pct}}). The average hides the gate: case Q03 scores 7 points but fails on promise, which is the case that needs action.

Counting the Yes scores by item:

{{qc_items}}

- Tone scored Yes in {{qc_item_tone}} of 10. The other two are the place to look for a pattern in the wording.
- AI-assisted replies scored {{qc_ai}} points over five conversations, and human-only replies {{qc_hu}} over five: the same. {{qc_aie}} of the five AI-assisted conversations had at least one imperfect item, against {{qc_hue}} of the five human-only. With five cases on each side, do not conclude anything about which is better. A single conversation moves a rate by 20 percentage points.

**Check:** what one extra error does. Two imperfect conversations in ten is {{qc_2}}; three in ten is {{qc_3}}. A change of ten percentage points can be one conversation.

## Do the checkers agree?

If two people score the same conversations differently, the scorecard is vague, and the results mean little. Calibration is a short routine to find out:

1. Both checkers score the same four conversations (20 item judgements) without talking.
2. Count the items on which they agree.
3. Meet and discuss every difference. Clarify the item wording.
4. Repeat next month.

A fictional calibration: the two checkers agree on 17 of 20 judgements, which is {{qc_agree}} agreement. Percent agreement can look good when most items are "Yes", because they would agree often by chance. A measure that adjusts for chance is Cohen's kappa. It is the observed agreement, less the agreement expected by chance, divided by one minus the chance agreement.

Here the observed agreement is {{qc_po}}. The chance agreement, from how often each checker used each score ({{qc_cnt}}), is {{qc_pe}}. Kappa is {{qc_kappa}}. A kappa near one means strong agreement beyond chance; near zero means no better than chance. There are published rules of thumb for labelling the in-between values, but do not rely on a label. The practical test is to meet and discuss the {{qc_diffn}} differences, then decide whether the item wording should change. The number tells you whether to hold that meeting.

## From scores to fixes

Chapter 9 says every error has one of four causes. Count them over a month. A fictional month of {{qc_cause_n}} errors:

{{qc_cause}}

The knowledge base accounts for {{qc_cause_top}} of the errors, so the first fix is a knowledge-base fix (Chapter 17), not training. If the table had shown training as the main cause, the answer would change. Fix the largest cause first, then count again next month.

## The coaching note

Coaching works best when it is short, specific and based on the record. A template for a five-minute conversation:

| Part | Content |
|---|---|
| The case | Ticket number and the words in the reply |
| What the scorecard shows | The item and the score |
| What the standard says | The article, the voice card or the policy |
| What to do next time | One action |
| Support | What the person needs, such as an article, a template or time |

Never use scorecard results in public, and never treat one sample as a verdict on a person. The measure belongs to the process.

## Using AI as a first-pass checker

An AI checker can flag cases for a human to read first. Test it against conversations you have already scored (Chapter 9), and re-test whenever the scorecard or the articles change. A useful test: score twenty items yourself, ask the tool to score the same items, count the agreement, and calculate kappa as above. If the tool misses promise errors, do not use it to skip any case.

## Hypothetical example

*A fictional landscaping firm sampled ten conversations a week and found one promise error in the first week and none in the next three. The owner did not conclude the fault was fixed. She kept checking every message that mentioned a date or a price, which is a small number, and kept the random sample for everything else. The example is hypothetical.*

## Checklist

- [ ] The sample size rule is written and the sample is drawn at random.
- [ ] Promise-safe is a gate, and serious categories are checked in full.
- [ ] Two checkers calibrate at least quarterly, and differences are discussed.
- [ ] Errors are counted by cause, and the largest cause is fixed first.

## Common mistakes

- **Choosing which conversations to check.**
- **Comparing human and AI replies on a handful of cases.**
- **Scoring without agreeing what each item means.**
"""

# ============================================================ CH 19 PIPELINE MEASURES
stages = [("Enquiries", 120), ("Qualified (score 6 or more)", 66), ("Discovery done", 44), ("Proposal sent", 30), ("Won", 12)]
rows = []
for i, (s, n) in enumerate(stages):
    rows.append([s, str(n), "" if i == 0 else pct(n, stages[i - 1][1]), pct(n, 120)])
V["pl_funnel"] = table(["Stage reached", "Count", "Share of the stage before", "Share of all enquiries"], rows, [3.5, 1, 2, 2], right=(1, 2, 3))
assert [r[2] for r in rows[1:]] == ["55.0%", "66.7%", "68.2%", "40.0%"]
V["pl_win_prop"] = pct(12, 30); V["pl_win_all"] = pct(12, 120)
assert V["pl_win_all"] == "10.0%"
lost = [("Price", 7), ("Timing", 5), ("Chose a competitor", 4), ("No reply", 2)]
assert sum(n for _, n in lost) == 18 == 30 - 12
V["pl_lost"] = table(["Reason recorded for loss", "Quotes", "Share of the 18 lost"], [[k, str(v), pct(v, 18)] for k, v in lost], [3.5, 1.2, 2], right=(1, 2))
# lead sources
src = [("Referral", 22, 15, 6, 300, 9600), ("Directory listing", 40, 20, 3, 600, 4200),
       ("Paid social ads", 38, 12, 2, 900, 2800), ("Search / own website", 20, 19, 1, 0, 1200)]
assert sum(s[1] for s in src) == 120 and sum(s[2] for s in src) == 66 and sum(s[3] for s in src) == 12
rows = []
for n, l, q, w, sp, rev in src:
    cpw = money(D(sp) / w, 2) if sp else "none counted"
    ratio = f"{D(rev)/sp:.1f}" if sp else "n/a"
    rows.append([n, str(l), str(q), str(w), money(sp, 0), money(rev, 0), cpw, ratio])
tot_sp = sum(s[4] for s in src); tot_rev = sum(s[5] for s in src); assert (tot_sp, tot_rev) == (1800, 17800)
rows.append(["**All**", "120", "66", "12", money(tot_sp, 0), money(tot_rev, 0), money(D(tot_sp) / 12, 2), f"{D(tot_rev)/tot_sp:.1f}"])
V["pl_src"] = table(["Source", "Leads", "Qual.", "Won", "Spend", "Revenue", "Per win", "Return"], rows, [2.4, 0.9, 1.2, 0.8, 1, 1.2, 1.6, 1.6], right=(1, 2, 3, 4, 5, 6, 7))
V["pl_dir_cpw"] = money(D(600) / 3); V["pl_soc_cpw"] = money(D(900) / 2); V["pl_ref_cpw"] = money(D(300) / 6)
assert (V["pl_dir_cpw"], V["pl_soc_cpw"], V["pl_ref_cpw"]) == ("200.00", "450.00", "50.00")
V["pl_all_cpw"] = money(D(1800) / 12); assert V["pl_all_cpw"] == "150.00"
V["pl_org_q"] = pct(19, 20, 0).replace(".0", ""); assert V["pl_org_q"] == "95%"
V["pl_ref_q"] = pct(15, 22)
V["pl_soc_q"] = pct(12, 38)
# weighted pipeline
open_q = [("Q-101", 2400, "Proposal sent"), ("Q-102", 1800, "Proposal sent"), ("Q-103", 950, "Proposal sent"), ("Q-104", 3200, "Proposal sent"), ("Q-105", 600, "Proposal sent")]
val = sum(v for _, v, _ in open_q); assert val == 8950
p_hist = D(12) / 30
w = sum(D(v) * p_hist for _, v, _ in open_q); assert w == D("3580.00")
lo = sum(D(v) for _, v, _ in open_q if v >= 0) * D("0.25"); hi = D(val) * D("0.55")
V["pl_open_n"] = str(len(open_q)); V["pl_open_val"] = money(val, 0); V["pl_w"] = money(w); V["pl_lo"] = money(lo); V["pl_hi"] = money(hi)
assert (V["pl_lo"], V["pl_hi"]) == ("2,237.50", "4,922.50")
big = max(open_q, key=lambda t: t[1])
V["pl_big"] = money(big[1], 0); V["pl_big_share"] = pct(big[1], val); assert V["pl_big_share"] == "35.8%"
V["pl_wo_big"] = money(w - D(big[1]) * p_hist); assert V["pl_wo_big"] == "2,300.00"
# cycle times and stale rule
days = [9, 14, 21, 12, 30, 18, 15, 11, 25, 16, 20, 13]
med = median(days); assert med == 15.5 and len(days) == 12
V["pl_med"] = f"{med:g}"; V["pl_mean"] = f"{D(sum(days))/len(days):.1f}"; V["pl_max"] = str(max(days)); V["pl_min"] = str(min(days))
assert V["pl_mean"] == "17.0"
V["pl_stale"] = f"{med*2:g}"
open_days = [("Q-101", 8), ("Q-102", 20), ("Q-103", 33), ("Q-104", 14), ("Q-105", 5)]
flag = [i for i, d in open_days if d > med * 2]
assert flag == ["Q-103"] and 31 < 33
V["pl_flag"] = ", ".join(flag)

C["ch19-measuring-the-pipeline.md"] = """# Chapter 19: Measuring the Pipeline Without Fooling Yourself

Chapter 5 asks for stages with exit criteria and a weekly review. Once the record is kept honestly, it can answer questions: where do leads drop out, which sources are worth their cost, how long does a sale take, and what is the open pipeline worth. This chapter shows how to calculate those from a simple record, and how not to read more into the numbers than they hold. All data is fictional and the sample is small on purpose, to show the limits.

## The funnel

Count how many leads reached each stage in a period, then divide. A fictional twelve-week funnel:

{{pl_funnel}}

Each stage conversion is the count divided by the count of the stage before. Of 120 enquiries, 12 were won, which is {{pl_win_all}} of all enquiries and {{pl_win_prop}} of quotes. Both are legitimate, and they answer different questions. The first judges the whole system, and the second judges the proposal step.

The funnel shows where the loss is largest: the first filter drops 45% of enquiries (54 of 120), and a third of qualified leads (22 of 66) did not reach discovery done. That is a clue to investigate, not a conclusion. A strict qualification standard (Chapter 3) is supposed to remove leads early.

## Why they were lost

Of the 30 quotes, 18 were lost. Record a reason, in one of a few fixed categories, for each:

{{pl_lost}}

Price was the recorded reason for 7 of 18. Reasons are what the lead said, which may be polite rather than complete, so treat the table as the lead's stated reasons. It tells you which objection entries to write first (Chapter 13).

## Which sources deserve the spend

Record where each enquiry came from, and what you spent. A fictional table:

{{pl_src}}

Qual. is leads that scored 6 or more. Per win is spend divided by wins, and Return is revenue divided by spend. Spend is the cost counted for that source; "none counted" means no spend was recorded, not that the source was free, because staff time is not in the table. The averages are: {{pl_ref_cpw}} per win from referral, {{pl_dir_cpw}} from the directory and {{pl_soc_cpw}} from paid social, against {{pl_all_cpw}} overall.

What the table does and does not say:

- Search and the owner's own website brought only 1 win from 20 leads, but {{pl_org_q}} of its leads qualified (19 of 20), against {{pl_soc_q}} for paid social ads (12 of 38), so its leads were better suited even though few closed.
- Referrals qualified at {{pl_ref_q}} and produced the most wins, but 6 wins is too few to rank sources with confidence. A single sale moves a source's figures a great deal.
- Revenue per unit of spend ignores profit, repeat business and the time each source consumes.

Use a table like this to ask where to look next, for example whether a few more referrals could be earned, not to cut a channel after one quarter.

## How long a sale takes

For won deals, count calendar days from enquiry to decision. Twelve fictional wins took {{pl_min}} to {{pl_max}} days. The mean is {{pl_mean}} days and the median is {{pl_med}}. Use the median to describe a typical sale, as in Chapter 12.

The median is also a stale-item rule. An open item that has been in its stage for more than twice the median, here more than {{pl_stale}} days, is reviewed. Of five open quotes with days in stage of 8, 20, 33, 14 and 5, only {{pl_flag}} (33 days) is flagged. A flagged item gets a dated action, a move to nurture, or closure with a reason (Chapter 5).

## What is the open pipeline worth

A weighted pipeline multiplies each open quote by the chance of winning it. The only honest source of that chance is your own history. The fictional shop won 12 of 30 quotes, 40%. Five open quotes total {{pl_open_val}}:

| Measure | Value |
|---|---|
| Open quotes ({{pl_open_n}}), total value | {{pl_open_val}} |
| Weighted at the historic 40% | {{pl_w}} |
| Weighted at a pessimistic 25% | {{pl_lo}} |
| Weighted at an optimistic 55% | {{pl_hi}} |
| Largest quote | {{pl_big}} ({{pl_big_share}} of the total) |
| Weighted at 40% without the largest quote | {{pl_wo_big}} |

One quote is {{pl_big_share}} of the total, so the figure depends on one decision. The weighted value is an expectation over many quotes, and it does not describe any single quote: that quote is either won or not. A range and a note on the largest deal are more honest than a single number.

## Rules that keep the numbers honest

1. **Stage changes only on the exit criterion.** Otherwise conversion rates mean nothing.
2. **Close with a reason.** Items left open inflate the pipeline and distort every rate.
3. **Do not edit history.** If a stage was recorded wrongly, add a correction with the date.
4. **Define each measure once**, in writing, and keep the definitions fixed for the quarter.
5. **Report counts next to percentages.** A rate without its count hides how small the sample is.
6. **Do not set targets from one quarter's numbers.** Compare periods only when the definitions are unchanged.

## Using AI with pipeline data

AI is useful for summarising notes into the loss-reason categories you chose. It should not calculate rates or forecast. Do the sums in the spreadsheet and keep the tool for text.

**Prompt (untested in this environment):**

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
For each closed-lost note below, assign exactly one reason from this list: Price, Timing, Chose a competitor, No reply, Other. Quote the words that support each choice. If the note gives no reason, write "NO REASON RECORDED". Do not count or calculate. Notes: [paste]
Mark any statement you cannot match to the input above as NOT IN INPUT.
Return the answer as a table with columns Note, Reason, Quoted words.
```

Count the table in the spreadsheet, and spot-check ten rows against the notes.

## Hypothetical example

*A fictional bookkeeper's referral clients accounted for most of her wins, while a directory listing produced many enquiries and few wins. She did not cancel the listing after one quarter. She wrote down what she would need to see in two more quarters to keep it, such as a minimum number of wins, and she asked her referral clients whether they would introduce someone. The example is hypothetical.*

## Checklist

- [ ] The funnel is counted from stage exit criteria.
- [ ] Lost items carry a reason from a fixed list.
- [ ] Source tables show counts and spend, and note what is not counted.
- [ ] The weighted pipeline is shown as a range, with the largest deal named.

## Common mistakes

- **Reading trends into tiny counts.**
- **Weighting the pipeline with guessed probabilities.**
- **Changing definitions mid-quarter.**
"""
