"""Chapter 23 (exercises with answer keys), expansions of chapters 1-10 (inserted into the original text), claim edits, glossary."""
import datetime as dt, math
from h import *
from gen_c import add_months

C = {}   # new files
EXP = {}  # existing file -> list of (marker line, text inserted before it)
REP = {}  # existing file -> list of (old, new) exact replacements
APPEND = {}  # existing file -> text appended

# ---------------------------------------------------------------- exercise answers
ans = {}
# E1
a, b = dt.datetime(2026, 10, 9, 15, 30), dt.datetime(2026, 10, 13, 11, 0)
assert a.weekday() == 4
ans[1] = work_hours(a, b); assert ans[1] == 11.5
# E2
s = dt.date(2026, 11, 6); assert s.weekday() == 4
ans[2] = [fd(add_wd(s, o)) for o in (2, 5, 10, 15)]
assert ans[2] == ["Tue 10 Nov 2026", "Fri 13 Nov 2026", "Fri 20 Nov 2026", "Fri 27 Nov 2026"]
# E3
t = [3, 5, 4, 6, 40, 5, 4, 7, 5]
ans[3] = (median(t), D(sum(t)) / 9, nearest_rank(t, 80)); assert ans[3][0] == 5 and sum(t) == 79 and ans[3][2] == 7
# E4
LV = {"High": 3, "Medium": 2, "Low": 1}
def prio(u, i):
    x = LV[u] + LV[i]; return "P1" if x == 6 else "P2" if x == 5 else "P3" if x >= 3 else "P4"
tk = [("Customer cannot log in to pay a deposit due today", "High", "Medium"), ("Question about colour options", "Low", "Low"),
      ("Wrong item delivered, event on Saturday", "High", "High"), ("Asks for a copy of an invoice", "Low", "Medium"),
      ("Delivery date question, delivery is two weeks away", "Medium", "Low"), ("Complaint about a rude phone call", "Medium", "High")]
ans[4] = [prio(u, i) for _, u, i in tk]; assert ans[4] == ["P2", "P4", "P1", "P3", "P3", "P2"]
# E5
q = D(5) * D("42.50") + D(2) * D("60"); assert q == D("332.50")
dsc = r2(q * 8 / 100); assert dsc == D("26.60")
net = q - dsc + D("12"); assert net == D("317.90")
tx = r2(net * 8 / 100); assert tx == D("25.43")   # 25.432
tot = net + tx; assert tot == D("343.33")
dep = r2(tot * 40 / 100); assert dep == D("137.33") and tot - dep == D("206.00")
ans[5] = (q, dsc, net, tx, tot, dep, tot - dep)
# E6
m, mk, p50 = D(40) * 100 / 100, D(40) * 100 / 60, D(60) / D("0.5")
assert f"{mk:.1f}" == "66.7" and p50 == 120
# E7
fn = [80, 44, 28, 20, 7]
conv = [pct(fn[i], fn[i - 1]) for i in range(1, 5)]; assert conv == ["55.0%", "63.6%", "71.4%", "35.0%"]
allp = pct(7, 80); assert allp == "8.8%"
# E8
def ss(w): return min(w, max(10, math.ceil(D(w) * D("0.05"))))
assert (ss(85), ss(260), ss(8)) == (10, 13, 8)
# E9
cov = 12 + 9 + 6 + 5; assert cov == 32; covp = pct(32, 48); assert covp == "66.7%"
# E10
ol = [1200, 800, 2500, 450]; assert sum(ol) == 4950; wv = D(sum(ol)) * D("0.35"); assert wv == D("1732.50")
assert pct(2500, 4950) == '50.5%'
assert (b - a).total_seconds()/3600 == 91.5
# E11
need = 28 * 12; assert need == 336; util = D(need) * 100 / 400; assert util == D("84")
mx = D(400) * D("0.8") / 12; assert math.floor(mx) == 26
# E12
assert pct(18, 24) == "75.0%"
# E13
g = [30, 45, 25, 35]; run = [sum(g[:i + 1]) for i in range(4)]; assert run == [30, 75, 100, 135] and 135 - 120 == 15
# E14
md_ = 12; od = [10, 25, 24, 40]; fl = [x for x in od if x > 2 * md_]; assert fl == [25, 40]
# E17
nx = add_months(dt.date(2026, 8, 31), 6); assert nx == dt.date(2027, 2, 28)

C["ch23-exercises-with-answer-keys.md"] = f"""# Chapter 23: Exercises with Answer Keys

Work through these on paper or in a spreadsheet before looking at the answers. All data is invented. Calendar exercises use Monday to Friday working days and no holidays. Money is in an unnamed currency, and tax rates in the exercises are invented for arithmetic only.

## Exercises

**1. Working hours.** The working day is 09:00 to 17:00, Monday to Friday. An enquiry arrives on Friday 9 October 2026 at 15:30 and is answered on Tuesday 13 October at 11:00. How many working hours elapsed?

**2. Cadence dates.** A quote is sent on Friday 6 November 2026. The cadence touches fall 2, 5, 10 and 15 working days later. Write the four dates.

**3. Median, mean and percentile.** Nine hours-to-answer values are 3, 5, 4, 6, 40, 5, 4, 7, 5. Find the median, the mean to two decimals and the 80th percentile by nearest rank. Which would you use to describe a typical case, and why?

**4. Priority.** Use the grid in Chapter 15 (High 3, Medium 2, Low 1; total 6 is P1, 5 is P2, 3 or 4 is P3, 2 is P4) to give the priority of each ticket:

| Ticket | Urgency | Impact |
|---|---|---|
| a. Customer cannot log in to pay a deposit due today | High | Medium |
| b. Question about colour options | Low | Low |
| c. Wrong item delivered, event on Saturday | High | High |
| d. Asks for a copy of an invoice | Low | Medium |
| e. Delivery date question, delivery is two weeks away | Medium | Low |
| f. Complaint about a rude phone call | Medium | High |

**5. A quote.** Five units at 42.50 each and 2 hours of labour at 60.00. Apply an 8% discount to that subtotal, then add delivery of 12.00, then add tax at an invented 8%. Round each calculated amount half up to two decimals. A 40% deposit is due: calculate the deposit, and the balance as the total minus the deposit.

**6. Margin and markup.** An item costs 60 and sells for 100. Find the margin and the markup, as percentages of price and cost respectively. What price gives a 50% margin on a cost of 60?

**7. Funnel.** 80 enquiries; 44 qualified; 28 reached discovery; 20 proposals; 7 won. Give each stage conversion (as a share of the stage before) and the share of all enquiries that were won.

**8. Sample size.** Use "ten or 5%, whichever is larger, never more than the total" for weeks with 85, 260 and 8 conversations.

**9. Coverage.** 48 tickets in the log. Approved articles exist for topics with 12, 9, 6 and 5 tickets. What is the coverage? Name one limit on what that number tells you.

**10. Weighted pipeline.** Open quotes are 1,200, 800, 2,500 and 450. The shop's own history says 35% of quotes are won. Give the weighted value. What would you add beside the figure?

**11. Capacity.** 28 contacts a day take 12 minutes each. One person has 400 productive minutes a day. What is the load? What is the largest whole number of contacts a day that keeps the load at or below 80%?

**12. Agreement.** Two checkers agree on 18 of 24 judgements. What is the percent agreement? Why might that figure flatter them?

**13. Goodwill budget.** The monthly budget is 120. Gestures in order: 30, 45, 25, 35. When does the budget run out, and by how much is it exceeded?

**14. Stale items.** The median time in the proposal stage for won deals is 12 days. Open items have been in the stage 10, 25, 24 and 40 days. Using the rule "more than twice the median", which are reviewed?

**15. Qualification, by evidence.** Score each enquiry with the Chapter 3 criteria (Need, Fit, Timing, Access, 0 to 2, evidence required) for a shop that makes shop signs. Enquiry 1: "We run a cafe and want signs for two new windows. We open on 14 March and need them by 1 March. Budget is flexible, and I handle all the signage decisions." Enquiry 2: "How much for a sign?"

**16. Find the unsupported statements.** The record says: order 1042, status "in production", no delivery date recorded, customer asked for a Friday delivery, no promise made. A draft reply says: "Your order is in production. It will be with you on Friday. We will deliver free of charge as an apology for the wait." Which statements are not supported by the record, and what should the reply say?

**17. Review date.** An article was reviewed on 31 August 2026 and has a six-month review interval. What is the next review date if you count calendar months and use the last day of the month when the target month is shorter?

## Answer key

**1.** Friday 15:30 to 17:00 is 1.5 hours. Monday is a full day, 8 hours. Tuesday 09:00 to 11:00 is 2 hours. The weekend does not count. Total **{ans[1]} working hours**. (Calendar time would have been 91.5 hours.)

**2.** **{ans[2][0]}, {ans[2][1]}, {ans[2][2]} and {ans[2][3]}.**

**3.** Sorted: 3, 4, 4, 5, 5, 5, 6, 7, 40. Median **{ans[3][0]}** (the fifth value). Mean = 79 / 9 = **{ans[3][1]:.2f}**. For the 80th percentile, 0.8 x 9 = 7.2, rounded up to position 8, which is **{ans[3][2]}**. The median describes a typical case because the 40 pulls the mean up to 8.78. The 40 still needs to be read as a customer who waited.

**4.** a **{ans[4][0]}**, b **{ans[4][1]}**, c **{ans[4][2]}**, d **{ans[4][3]}**, e **{ans[4][4]}**, f **{ans[4][5]}**. Item c is also a case where a person should look at once, whatever the arithmetic says.

**5.** Subtotal 5 x 42.50 + 2 x 60.00 = 212.50 + 120.00 = **{money(ans[5][0])}**. Discount 8% = 26.60, net 305.90. With delivery: **{money(ans[5][2])}**. Tax 8% = 25.432, shown as **{money(ans[5][3])}**. Total **{money(ans[5][4])}**. Deposit 40% = 137.332, shown as **{money(ans[5][5])}**. Balance = {money(ans[5][4])} minus {money(ans[5][5])} = **{money(ans[5][6])}**.

**6.** Margin = (100 - 60) / 100 = **40%**. Markup = (100 - 60) / 60 = **66.7%**. A 50% margin means cost is half the price, so the price is 60 / 0.5 = **120**.

**7.** 44/80 = **{conv[0]}**; 28/44 = **{conv[1]}**; 20/28 = **{conv[2]}**; 7/20 = **{conv[3]}**. Won as a share of all enquiries: 7/80 = **{allp}** (8.75% to two decimals).

**8.** 85 conversations: 5% is 4.25, rounded up to 5, and ten is larger, so **10**. 260: 5% is 13, larger than ten, so **13**. 8: ten is larger than the total, so check all **8**.

**9.** 12 + 9 + 6 + 5 = 32 tickets covered; 32/48 = **{covp}**. Coverage counts tickets that have an article. It does not say whether the articles are correct, current or tested.

**10.** Total 4,950; 35% of 4,950 = **{money(wv)}**. Add the range at other probabilities, and note that the 2,500 quote is more than half of the total (50.5%), so the figure depends on one decision.

**11.** 28 x 12 = 336 minutes; 336 / 400 = **84%**. For 80%: 400 x 0.8 = 320 minutes; 320 / 12 = 26.67, so at most **26** contacts a day.

**12.** 18/24 = **75%**. Chance agreement can be high when most judgements are the same, such as "Yes". A chance-adjusted measure such as kappa (Chapter 18) is lower than the percent agreement.

**13.** Running totals 30, 75, 100, 135. The budget runs out with the **fourth gesture**, which exceeds it by **15**. That gesture needs the owner's approval.

**14.** Twice the median is 24 days. "More than" means 25 and 40 are reviewed. The item at exactly 24 days is not flagged: **25 and 40 days**.

**15.** Enquiry 1: Need 2 ("want signs for two new windows"); Fit 2 (a sign for windows, which the shop makes); Timing 2 ("open on 14 March and need them by 1 March"); Access 2 ("I handle all the signage decisions"). Total **8**: pursue. Enquiry 2: no words that describe a need, scope, timing or decision maker, so each scores 0 with "no evidence", total **0**. The lesson: 0 means no evidence yet, which is not the same as a poor lead. Decide in writing whether an enquiry with no information receives the five qualifying questions before it is scored. Chapter 3's standard declines below 4, so state your own rule for this case.

**16.** The record supports only "in production". "Friday" is not supported: the record shows the customer asked for Friday, not that it was promised. "Free of charge as an apology" is an offer no one approved. A supportable reply: "Your order 1042 is in production. I do not have a delivery date yet. I will write to you when I have one, or by [date], whichever is first." If the customer's wish for Friday is important, a person decides whether to promise it.

**17.** Six calendar months after 31 August 2026 is 28 February 2027, because February has no 31st: use the last day of the month, **{fd(nx)}**.
"""

# ---------------------------------------------------------------- expansions
# ch1
EXP["ch01-the-sales-and-service-operating-system.md"] = [("## A hypothetical example", """## Map your current flow in one page

Before changing anything, draw what happens now. Take three real recent cases, one sale, one service request and one complaint, and trace each from first contact to the end. For each step write: who did it, which tool or inbox it was in, how long it waited, and where a record was made, if one was.

| Step | Who | Where it was recorded | Waited how long |
|---|---|---|---|
| First contact | | | |
| First reply | | | |
| Decision or answer | | | |
| Handover, if any | | | |
| Follow-up | | | |
| Close | | | |

Mark every blank in the "recorded" column. The blanks are the places where a promise can disappear. Mark every long wait; those are candidates for a routing rule or a time limit (Chapter 2). Do this before reading the rest of the book, and again at day 60 (Chapter 10).

## The shared record: fields and who updates them

A shared record is only useful if each field has a rule. A starter specification:

| Field | Format | Updated by | When |
|---|---|---|---|
| Case or lead ID | Unique number, never reused | Whoever logs it | At logging |
| Received | Date and time the customer wrote | Whoever logs it | At logging |
| Source and channel | Choose from a list | Whoever logs it | At logging |
| Owner | One name | Triage owner | At routing, and on any change |
| Status or stage | Choose from a list with exit criteria (Chapter 5) | Owner | When the exit criterion is met |
| Last contact | Date | Owner | After every contact |
| Next step and date | Text and date; never blank on an open case | Owner | After every contact |
| Promises made | Quoted words and date | Owner | Immediately |
| Closed reason | Choose from a list | Owner | At closing |

Use drop-down lists wherever the answer is one of a few choices, so the weekly review can count them. A free-text status cannot be counted.

""")]
# ch2
rules = [("A. Quote for product line A", 6, 6), ("B. Quote for product line B", 4, 3), ("C. Existing order", 4, 4), ("D. Complaint", 2, 1),
         ("E. Supplier or sales approach", 2, 2), ("F. Matches no rule: triage", 2, 1)]
assert sum(r[1] for r in rules) == 20
rt = sum(r[2] for r in rules); assert rt == 17
rows = [[n, str(e), str(c), str(e - c)] for n, e, c in rules] + [["**All**", "**20**", f"**{rt}**", f"**{20 - rt}**"]]
V["rr_table"] = table(["Rule", "Enquiries that should match", "Routed correctly", "Routed wrongly"], rows, [4, 2, 1.8, 1.8], right=(1, 2, 3))
V["rr_acc"] = pct(rt, 20); assert V["rr_acc"] == "85.0%"
# round-robin
sellers = ["Asha", "Ben", "Chen"]
leads = list(range(1, 13)); fixed = {3: "Ben", 8: "Ben"}
alloc = {}; i = 0
for l in leads:
    if l in fixed: alloc[l] = fixed[l]
    else: alloc[l] = sellers[i % 3]; i += 1
cnt = {s: sum(1 for v in alloc.values() if v == s) for s in sellers}
assert cnt == {"Asha": 4, "Ben": 5, "Chen": 3}
V["rr_list"] = "; ".join(f"lead {l}: {alloc[l]}" for l in leads)
V["rr_asha"], V["rr_ben"], V["rr_chen"] = (str(cnt[s]) for s in sellers)
EXP["ch02-lead-routing.md"] = [("## Hypothetical example", """## Test the rules on twenty enquiries before you rely on them

Before switching a routing rule on, test it. Take twenty past enquiries, and write down in advance, for each, which rule it should match. Then apply the rules as written and compare. A fictional test of six rules:

{{rr_table}}

{{rr_acc}} (17 of 20) were routed as intended. The three that were not (one each under rules B, D and F) are the useful part. In this fictional test, an enquiry that named both product lines was sent to line A; a complaint that never used the word "complaint" fell through to triage; and an enquiry that should have gone to triage matched a quote rule on a single keyword. Each wrong route points to a change: say what happens when two lines are named, add the other words people use for a complaint, and require more than one keyword. Run the twenty again after the change.

Twenty is small, so a result of 100% is not a guarantee. Use it to find faults, and keep adding real misroutes to the test list.

## Fair distribution, worked through

Chapter 2 suggests round-robin for equal-value leads and a fixed owner for an existing relationship. A fictional week of 12 leads and three sellers: leads 3 and 8 belong to existing accounts of Ben. The other ten are shared round-robin in order starting with Asha. The result: {{rr_list}}. Asha ends with {{rr_asha}} leads, Ben with {{rr_ben}} (three from the rotation and the two fixed accounts) and Chen with {{rr_chen}}. The totals are not equal, and they should not be: the fixed accounts are Ben's by relationship, and the rotation among the other ten is as even as ten leads allow among three people. If the rule were not written, Ben's extra leads would look like favouritism. Record the rule and the allocation in the shared record, as Chapter 2 says.

""")]
# ch3
def band(t): return "Pursue" if t >= 6 else "Nurture" if t >= 4 else "Decline or refer"
sl = [("L1", "Fitting out two shop windows", (2, 2, 2, 2)), ("L2", "Replace one faded fascia", (2, 2, 1, 1)),
      ("L3", "Asks for ideas, no date", (1, 2, 0, 1)), ("L4", "Wants a sign for a house name", (1, 0, 0, 2)),
      ("L5", "Quote for a market stall banner", (2, 1, 2, 0)), ("L6", "'How much for a sign?'", (0, 0, 0, 0))]
rows = []; bands = []
for i, d, sc in sl:
    t = sum(sc); bands.append(band(t)); rows.append([i, d] + [str(x) for x in sc] + [str(t), band(t)])
assert [sum(s[2]) for s in sl] == [8, 6, 4, 3, 5, 0]
assert bands == ["Pursue", "Pursue", "Nurture", "Decline or refer", "Nurture", "Decline or refer"]
V["qs_table"] = table(["Lead", "Summary", "Need", "Fit", "Timing", "Access", "Total", "Band"], rows, [1, 4, 1, 1, 1.3, 1.3, 1.1, 2.4], right=(2, 3, 4, 5, 6))
V["qs_sum"] = str(sum(sum(s[2]) for s in sl)); assert V["qs_sum"] == "26"
EXP["ch03-qualification-standard.md"] = [("## Hypothetical example", """## Scoring six leads, worked through

A fictional sign shop scored six leads with the four criteria and the thresholds above (6 or more: pursue; 4 or 5: nurture; below 4: decline or refer). Each score has quoted evidence in the record; the table shows the scores only.

{{qs_table}}

Points to notice:

- L3 and L5 both score in the nurture band, for different reasons. L3 has need and fit but no date. L5 has need and timing but no one who decides. The next step differs: ask L3 about a trigger date, and ask L5 who approves.
- L4 scores 3 with an access score of 2, but has no timing and little need. A single high score does not rescue a lead. That is why the standard sums four criteria.
- L6 scores 0 because no evidence exists, not because the lead is poor. Decide in writing what happens to an enquiry that gives no information: for example, send the five qualifying questions once and score again on the reply. Without that rule, the "decline" band punishes short messages.
- Any change to a score needs a new evidence quote. The six scores add up to {{qs_sum}} points, which is not itself a useful number; the bands are.

""")]
# ch4
EXP["ch04-discovery-and-proposals.md"] = [("## Hypothetical example", """## A discovery question bank

Prepare more questions than you will ask, grouped by the five parts of the call. Ask the ones that fit, in the order that is natural, and record the answers or "unknown".

| Part | Questions to choose from |
|---|---|
| Context | "You mentioned [item from the enquiry]. Is that still right?" "What prompted you to ask now?" |
| Need | "What would you like to change?" "What happens if nothing changes?" "How do you handle this today?" "What have you already tried?" |
| Constraints | "When do you need this in place?" "Is there a range you are working within?" "Does anyone need to approve it?" "Is there anything it must fit with?" |
| Decision | "Who else is involved?" "What will you compare us with?" "How will you decide, and by when?" |
| Next step | "Shall I send a written proposal by [date]?" "When can we speak again?" |

Do not ask a question whose answer you already hold. It shows you did not read the record. Do not ask about budget as a demand: "Is there a range you are working within?" gives the lead room to say that there is not one yet.

## A filled call note (fictional)

| Part | Notes |
|---|---|
| Context | Enquiry asked for signs for two new windows; confirmed |
| Need | "We want people to see us from the street." Currently no signs. |
| Constraints | Opening on 14 March. Range not yet fixed. Landlord must approve any fixing: unknown |
| Decision | Owner decides; partner to see the proposal. Comparing with one other supplier |
| Next step | Proposal by Friday 23 October; call booked Tuesday 27 October |
| Unknowns | Landlord approval; the other supplier's scope |

Notice the notes record the lead's words for the need and mark unknowns. A proposal written from this note has an exclusion line ("landlord approval to be provided by the client") and a "what we need from you" item, which Chapter 14 turns into the quote.

""")]
# ch8
EXP["ch08-ai-assistants-and-disclosure.md"] = [("## Hypothetical example", """## Disclosure: what to check and sample wording

**Important.** This book was written with the help of AI and has not been reviewed by a lawyer or other licensed professional. What follows is a starting point for a conversation with a qualified adviser, not legal advice.

Rules on telling people that they are dealing with an automated system, on recording and on automated contact exist in some places and not in others, and they change. As one example only, the European Union's AI Act, in its Article 50, says that providers of AI systems meant to interact directly with people must design them so that the people are informed that they are interacting with an AI system, unless that is obvious from the circumstances. (That wording is from an unofficial reproduction of the Act, read on 8 December 2026; the official text, the dates the article applies from, and the exceptions are for you and your adviser to check.) Other places have their own rules, or none. Whatever the law says where you trade, telling customers is good practice and it is cheap.

Questions to put to your adviser:

- Where are my customers, and which rules on automated chat and automated contact apply?
- Do I have to say it is automated, and how clearly, and when?
- What do I have to offer if the customer wants a person?
- What are the rules on keeping the transcript?

Sample disclosure wording, to adapt:

| Place | Wording |
|---|---|
| Start of a chat | "Hello, I am an automated assistant. I can answer questions about opening hours, delivery status and returns. For anything else I will pass you to a team member. Type 'person' at any time." |
| Hand-over | "I am passing this to [team member]. They can see our conversation, so you will not need to repeat it." |
| When it cannot help | "I do not have an approved answer to that, so I am asking a team member to reply by [time]." |

Never write that the assistant is a person, never give it a human name that suggests a real employee, and never describe it as "reviewed by experts" or similar unless that is literally true.

""")]
# ch10
EXP["ch10-the-60-day-rollout.md"] = [("## Prompt: Summarise the rollout measures", """## Where the later chapters fit

Chapters 11 to 23 give the working detail for each phase. Take them in the order your own gaps suggest, not all at once.

| Phase | Core chapters | Worked detail |
|---|---|---|
| 1 Map and agree | 1, 2, 3 | Chapter 12 (clock rules), Chapter 15 (ticket fields) |
| 2 Standards and knowledge | 6, 7 | Chapters 12, 15 and 17 (response arithmetic, triage, knowledge base) |
| 3 Assistant and handoffs | 5, 8 | Chapters 11, 14 and 21 (cadence, quotes, assistant launch); Chapter 20 (customer data) before any customer text goes into a tool |
| 4 Review | 9 | Chapters 18 and 19 (quality and pipeline measures) |

## A weekly rhythm for the 60 days

| Day of the week | Task | Time (example) |
|---|---|---|
| Monday | Pipeline review: next steps due, stale items, handoffs not accepted (Chapter 5) | 15 minutes |
| Tuesday to Thursday | Triage queue checked at the fixed times (Chapter 2); follow-up touches due (Chapter 11) | As set |
| Thursday | Sample and score conversations (Chapter 18) | 30 minutes |
| Friday | Outside-standard cases and their causes (Chapter 12); knowledge-base gaps (Chapter 17) | 20 minutes |
| Last Friday of the month | Articles due for review; retention list (Chapters 17 and 20) | 20 minutes |

The times are examples. Replace them with times recorded in your own log after the first two weeks.

""")]

# ---------------------------------------------------------------- claim edits to existing text
REP["ch01-the-sales-and-service-operating-system.md"] = [("Chapters 3, 5 and 8 set these boundaries in detail.", "Chapters 3, 5, 8 and 21 set these boundaries in detail.")]
REP["ch02-lead-routing.md"] = [("Poor routing causes the common failures:", "Poor routing can cause familiar failures:")]
REP["ch03-qualification-standard.md"] = [("Without one, sellers pursue every enquiry equally, and the time goes to leads that will never buy.", "Without one, sellers may pursue every enquiry equally, and time can go to leads that were never likely to buy.")]
REP["ch04-discovery-and-proposals.md"] = [("Most lost sales in small businesses are not lost on price. They are lost because the proposal answers a question the lead did not ask, or because the discovery did not find the real decision.", "Some sales are lost for reasons other than price: the proposal answers a question the lead did not ask, or the discovery did not find the real decision."),
    ("A common pattern is a check-in on the agreed date, then one further message at a set interval, then a close-out message.", "One pattern is a check-in on the agreed date, then one further message at a set interval, then a close-out message. Chapter 11 works one through with calculated dates.")]
REP["ch05-handoffs-and-pipeline.md"] = [("Most lost information is lost at handoffs.", "Information is often lost at handoffs.")]
REP["ch06-service-tiers-and-standards.md"] = [("Customers judge service by two things: how long they wait and whether the answer is right.", "Two things a small team can measure and promise are how long a customer waits and whether the answer is right."),
    ("Calculate the median rather than the average for response times, because a few very long cases distort an average.", "Calculate the median rather than the average for response times, because a few very long cases distort an average. Chapter 12 shows the arithmetic on a worked log.")]
REP["ch07-knowledge-base-and-escalation.md"] = [("Keep the matrix to one page. Test it once a quarter by sending a test case to each destination.", "Keep the matrix to one page. Test it once a quarter by sending a test case to each destination. Chapter 15 adds priorities, clock rules and a time-based escalation ladder, and Chapter 17 shows how to build and test the knowledge base.")]
REP["ch08-ai-assistants-and-disclosure.md"] = [("and in many markets it must tell customers that they are dealing with an automated system.", "and in some places the rules may require it to tell customers that they are dealing with an automated system."),
    ("It is not legal advice: the rules on automated contact, consent and disclosure differ by country.", "This book was written with the help of AI and has not been reviewed by a lawyer or other licensed professional. It is not legal advice: the rules on automated contact, consent and disclosure differ by country. Chapter 21 covers launching and monitoring an assistant.")]
REP["ch09-conversation-quality-control.md"] = [("The same method applies to human replies and to AI-assisted replies.", "The same method applies to human replies and to AI-assisted replies. Chapter 18 works the sampling, scoring and calibration arithmetic through.")]
REP["ch10-the-60-day-rollout.md"] = [("Tools can speed each part, but the standards and the decisions belong to the people who run the business.", "Tools can speed each part, but the standards and the decisions belong to the people who run the business.")]
REP["ap-A-tutorial.md"] = [
 ("**Tool:** Excel or Google Sheets, file templates/EB005_service_response_tracker.xlsx, sheet Response log", "**Tool:** Excel or Google Sheets, file worksheets/EB005_service_response_tracker.xlsx (in your download package), sheet Response log"),
 ("**Functions used and their verification:** IF, COUNTIF (both confirmed on Google's function list), MEDIAN (not confirmed on the Google page in this review), MEDIAN(IF(...)) array formula (Excel array entry; not tested in Google Sheets)",
  "**Functions used:** IF, COUNT, COUNTIF, MEDIAN and SUMPRODUCT, all of which appear on Google's Sheets function list (checked 8 December 2026), and a MEDIAN(IF(...)) array formula. Microsoft's guidance says that older versions of Excel need an array formula confirmed with Ctrl+Shift+Enter, while current Microsoft 365 accepts Enter (checked 8 December 2026). Check what your version needs."),
 ("2. Required tools.** The tool above, and the worksheet in the package's worksheets folder.", "2. Required tools.** The tool above, and the worksheet in the worksheets folder of your download package."),
 ("**7. Actual tested output.** Actual local test: LibreOffice headless recalculation, 29 Nov 2026. Normal case: D12 = 0.875, D11 = 21, D13 = 16 (pass). One hours value blank: F2 blank, D12 = 0.857 (6 of 7), D11 = 22 (pass). All hours blank: D12 blank, no #DIV/0! (pass). Results: ebooks/business_workbook_fixture_results_2026-11-29.md.",
  "**7. Tested output.** The worksheet was recalculated in LibreOffice with these synthetic inputs. Normal case: D12 = 0.875, D11 = 21, D13 = 16. One hours value blank: F2 blank, D12 = 0.857 (6 of 7), D11 = 22. All hours blank: D12 blank, no #DIV/0! error. Test it again in your own spreadsheet program before relying on it."),
 ("**10. Limitations and unverified points.** The array formula in D13 was not tested in Google Sheets. Google's MEDIAN and COUNT behaviour is not confirmed on the function list in this review.",
  "**10. Limitations.** The array formula in D13 was not tested in Google Sheets, so check its value by hand there. The worksheet uses hypothetical figures and is a general method, not a service standard for your business; Chapter 12 shows how to set one."),
 ("Use synthetic values first. Do not enter real personal, client or confidential data until you have checked your tool's data settings.", "Use synthetic values first. Do not enter real personal, client or confidential data until you have checked your tool's data settings (Chapter 20)."),
]
REP["references-glossary.md"] = [("Accessed 28 November 2026. This book contains no market statistics. Competitor listings are recorded in research/COMPETITOR_SCAN.md as search-snippet observations only. Automated-contact, data-protection and consumer-protection rules differ by country; check them for your market before deploying any assistant.",
  """This book contains no market statistics. All business names and figures in the examples are invented. Automated-contact, data-protection, recording and consumer-protection rules differ by country and change; check them for your market, with a qualified adviser, before deploying any assistant. The book was written with the help of AI and has not been reviewed by a lawyer or other licensed professional.

Pages consulted, with the date each was read:

- Google Docs Editors Help, "Google Sheets function list", support.google.com/docs/table/25273, read 8 December 2026. Used for the statement that IF, COUNT, COUNTIF, MEDIAN and SUMPRODUCT are listed.
- Microsoft Support, "Guidelines and examples of array formulas", support.microsoft.com/en-us/office/guidelines-and-examples-of-array-formulas-7d94a64e-3ff3-4686-9372-ecfd5caa57c7, read 8 December 2026. Used for the note on entering array formulas.
- EU Artificial Intelligence Act, Article 50, as reproduced at artificialintelligenceact.eu/article/50, read 8 December 2026. An unofficial reproduction, used only as an example in Chapter 8; check the official text.""")]
APPEND["references-glossary.md"] = """

**Backlog.** The number of cases waiting because arrivals have exceeded the team's capacity.

**Cadence.** A written plan for the follow-up touches after a quote or enquiry: when, by which channel and when to stop.

**Calibration.** A routine in which two checkers score the same conversations and discuss their differences, to keep scoring consistent.

**Cohen's kappa.** A measure of agreement between two checkers that adjusts for the agreement expected by chance.

**Gate.** A check item that fails a conversation or a launch outright, whatever the other scores, such as a wrong promise.

**Margin and markup.** Margin is profit as a share of price. Markup is profit as a share of cost. The two are not the same number.

**Nurture list.** A list of people who may need you later, contacted a fixed number of times and only where the rules allow.

**Percentile (nearest rank).** The value at the position found by multiplying the share by the number of cases and rounding up, in a sorted list.

**Priority matrix.** A grid that gives a ticket's priority from its urgency and its impact.

**Retention period.** How long a type of record is kept before it is reviewed for deletion, set with a qualified adviser.

**Suppression list.** A list of people who have asked not to be contacted, checked before any message is sent.

**Ticket.** One customer case in the shared record, with an owner, a status and a next step.

**Weighted pipeline.** Open quotes multiplied by the historic share of quotes that were won; an expectation, not a forecast of any one deal.

**Win rate.** Quotes won divided by quotes sent, shown with the counts.

**Working-hours clock.** A rule for counting response times only within opening hours, with a pause while waiting on the customer.
"""
