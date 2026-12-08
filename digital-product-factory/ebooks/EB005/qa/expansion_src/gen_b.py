"""Chapters 14-16: quotes and pricing hygiene, ticket triage and escalation, tone and de-escalation. Fictional data."""
import datetime as dt, re
from h import *

C = {}

# ============================================================ CH 14 QUOTES
lines = [("Shopfront fascia sign, printed and framed", 1, D("640.00")),
         ("Window lettering, per window", 2, D("185.50")),
         ("Pavement A-frame sign", 3, D("74.90"))]
goods = sum(q * p for _, q, p in lines); assert goods == D("1235.70")
labour_h, labour_rate = 4, D("55.00"); labour = labour_h * labour_rate; assert labour == D("220.00")
sub = goods + labour; assert sub == D("1455.70")
disc_pct = D("5"); disc = r2(sub * disc_pct / 100); assert disc == D("72.79")   # 72.785 rounds half up
net = sub - disc; assert net == D("1382.91")
delivery = D("25.00"); net2 = net + delivery; assert net2 == D("1407.91")
rate = D("12")  # invented rate used only for arithmetic
tax = r2(net2 * rate / 100); assert tax == D("168.95")
total = net2 + tax; assert total == D("1576.86")
rows = [[n, str(q), money(p), money(q * p)] for n, q, p in lines]
rows += [[f"Installation labour ({labour_h} hours at {money(labour_rate)})", "", "", money(labour)],
         ["**Subtotal**", "", "", f"**{money(sub)}**"],
         [f"Discount {disc_pct}% (within seller's limit)", "", "", f"({money(disc)})"],
         ["Delivery", "", "", money(delivery)],
         ["**Net total**", "", "", f"**{money(net2)}**"],
         [f"Tax at an invented {rate}%", "", "", money(tax)],
         ["**Total payable**", "", "", f"**{money(total)}**"]]
V["q_table"] = table(["Line", "Qty", "Unit price", "Amount"], rows, [5, 0.8, 1.4, 1.6], right=(1, 2, 3))
V["q_goods"], V["q_sub"], V["q_disc"], V["q_net"], V["q_tax"], V["q_total"] = (money(x) for x in (goods, sub, disc, net2, tax, total))
V["q_disc_exact"] = "72.785"
# deposit and balance
dep = r2(total * 30 / 100); bal = total - dep
assert dep == D("473.06") and bal == D("1103.80") and dep + bal == total
V["q_dep"], V["q_bal"] = money(dep), money(bal)
# rounding: per-line vs on total
x = [D("10.45")] * 3
per_line = sum(r2(v * 12 / 100) for v in x); on_total = r2(sum(x) * 12 / 100)
assert per_line == D("3.75") and on_total == D("3.76")
V["q_pl"], V["q_ot"] = money(per_line), money(on_total); V["q_x"] = money(sum(x))
# margin
cost_goods, cost_lab, cost_del = D("780.00"), labour_h * D("30.00"), D("25.00")
cost = cost_goods + cost_lab + cost_del; assert cost == D("925.00")
rev_nodisc = sub + delivery; assert rev_nodisc == D("1480.70")
m0 = rev_nodisc - cost; m1 = net2 - cost
assert m0 == D("555.70") and m1 == D("482.91")
mp0 = m0 * 100 / rev_nodisc; mp1 = m1 * 100 / net2
V["m_cost"] = money(cost); V["m_rev0"] = money(rev_nodisc); V["m_m0"] = money(m0); V["m_m1"] = money(m1)
V["m_p0"] = f"{mp0:.1f}%"; V["m_p1"] = f"{mp1:.1f}%"
assert (V["m_p0"], V["m_p1"]) == ("37.5%", "34.3%")
mk = m0 * 100 / cost; V["m_markup"] = f"{mk:.1f}%"; assert V["m_markup"] == "60.1%"
V["m_lost"] = money(m0 - m1); lost_share = (m0 - m1) * 100 / m0; V["m_lost_share"] = f"{lost_share:.1f}%"
assert V["m_lost_share"] == "13.1%"
more = (m0 / m1 - 1) * 100; V["m_more"] = f"{more:.1f}%"; assert V["m_more"] == "15.1%"
# approval table
V["q_appr"] = table(["Discount on the subtotal", "Who may approve", "Evidence in the record"],
                    [["Up to 5%", "Seller", "Reason written on the quote"], ["Over 5% and up to 10%", "Approver", "Reason, and the margin shown"],
                     ["Over 10%, or any change to terms", "Owner", "Written note of why"]], [3, 2, 3.5])
# win rates
bands = [("Under 500", 12, 8), ("500 to 2,000", 15, 6), ("Over 2,000", 8, 2)]
rows = [[b, str(n), str(w), pct(w, n)] for b, n, w in bands]
tn, tw = sum(n for _, n, _ in bands), sum(w for _, _, w in bands); assert (tn, tw) == (35, 16)
rows.append(["**All quotes**", str(tn), str(tw), pct(tw, tn)])
V["q_win"] = table(["Quote value band", "Quotes sent", "Won", "Win rate"], rows, [2.5, 1.5, 1, 1.5], right=(1, 2, 3))
V["q_win_all"] = pct(tw, tn); assert V["q_win_all"] == "45.7%"
V["q_big_now"], V["q_big_plus"] = pct(2, 8), pct(3, 8); assert (V["q_big_now"], V["q_big_plus"]) == ("25.0%", "37.5%")
V["q_one"] = f"{D('37.5') - D('25.0')}"

C["ch14-quotes-and-pricing-hygiene.md"] = """# Chapter 14: Quotes, Pricing and Margin Hygiene

A quote is a promise in writing. Chapter 4 gave the six-part proposal structure and said that the approver signs off price and terms. This chapter covers the part that causes the most avoidable damage in small businesses: the arithmetic and the checks around a quote. It shows a complete quote, how rounding works, what a discount really costs, and how to keep a quote safe when AI helps with the wording.

All figures are fictional, and the tax rate is invented for the arithmetic. Use your own rates and rules, and ask your adviser which apply to you.

## Anatomy of a safe quote

Every quote should show, in this order: what is included, what is excluded, the price basis, the total, how much is due when, how long the quote is valid, and what happens if the scope changes. Ten checks before it is sent:

| Check | What to look for |
|---|---|
| Customer details | Name, address and contact details match the record |
| Scope | Every item in the discovery notes is in or explicitly out |
| Quantities | Each quantity matches the scope list |
| Unit prices | Each price comes from the current price list, with its version |
| Arithmetic | Totals are produced by the spreadsheet or quoting tool, not typed or written by AI |
| Discount | Within the seller's limit, or approved, with the reason written |
| Tax | Applied by your rules, and shown separately where you must |
| Validity | A date, not "30 days", with the calendar date written |
| Payment terms | Deposit, balance and due dates stated |
| Exclusions and assumptions | Written, for example "site access is provided on the agreed day" |

## A worked quote

Kestrel Signs, a fictional shop, quotes for a shopfront. Prices are in an unnamed currency.

{{q_table}}

How each number is built:

- Goods are 1 × 640.00 + 2 × 185.50 + 3 × 74.90 = {{q_goods}}. Adding labour of 4 × 55.00 = 220.00 gives the subtotal {{q_sub}}.
- The discount is 5% of the subtotal. Exactly, that is {{q_disc_exact}}, which rounds half up to {{q_disc}}. Rounding rules differ between businesses and tools; write down yours and apply it every time.
- The net total is the subtotal less the discount, plus delivery: {{q_net}}.
- Tax at the invented 12% is the net total times 0.12 = 168.9492, shown as {{q_tax}}. The total payable is {{q_total}}.

A 30% deposit is {{q_dep}} and the balance is {{q_bal}}. The two add up to the total exactly because the balance is calculated as total minus deposit, not as a separate percentage that could round differently.

**Check:** whenever a quote is split into parts, calculate one part and subtract it from the total, so the parts always add up.

## Rounding differences are normal and must be handled

If tax is calculated on each line and then added, the answer can differ from tax calculated once on the total. Three lines of 10.45 total {{q_x}}. Tax at the invented 12% on each line is 1.254, which rounds to 1.25, so three lines give {{q_pl}}. On the total of {{q_x}}, tax is 3.762, which rounds to {{q_ot}}. The difference is one unit of the smallest coin. Decide which method your rules and tools use, use it consistently, and do not hand-edit totals to make them match.

## What a discount really costs

A discount comes straight out of margin, and margin is small compared with price. Using the fictional costs for this job:

| Measure | Without discount | With the 5% discount |
|---|---|---|
| Price before tax (including delivery) | {{m_rev0}} | {{q_net}} |
| Cost (goods 780.00, labour at 30.00 an hour for 4 hours, delivery 25.00) | {{m_cost}} | {{m_cost}} |
| Margin (price minus cost) | {{m_m0}} | {{m_m1}} |
| Margin as a share of price | {{m_p0}} | {{m_p1}} |

The 5% discount reduced the price by {{q_disc}} but it reduced the margin by the same amount, which is {{m_lost_share}} of the margin. To earn the same margin money after giving the discount, the shop would need to do {{m_more}} more jobs like this one (555.70 divided by 482.91, less one). A small discount is a large share of the margin.

A margin of {{m_p0}} is not the same as a markup. Markup is margin divided by cost: {{m_m0}} on a cost of {{m_cost}} is {{m_markup}}. People use the two words interchangeably, and quotes go wrong when a 60% markup is entered where a 60% margin was meant. Write which one you mean.

## Discount authority

Write the limits down, set by the owner:

{{q_appr}}

The limits are examples. The point is that a seller never has to guess, and the record shows who decided.

## Win rates, with caution

Counting won quotes by size band is useful. A fictional shop's year to date:

{{q_win}}

The overall win rate is {{q_win_all}}. Treat bands with few quotes with care. In the over-2,000 band, two wins out of eight is {{q_big_now}}, and a single further win would make it {{q_big_plus}}, a change of {{q_one}} percentage points from one quote. Look at the counts, not only the percentages, and do not change prices on the strength of eight quotes.

## Using AI around quotes

AI should not do the arithmetic and should not choose prices. It can help with the wording of the scope and with a read-through that finds missing items. Keep the numbers in a spreadsheet or quoting tool, and paste only the scope text.

**Prompt (untested in this environment):**

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Compare the quote text with the scope list. List (1) scope items missing from the quote, (2) quote items not in the scope list, and (3) any sentence that promises a date, outcome or guarantee. Quote each item. Do not calculate or change any price. Scope list: [paste]. Quote text: [paste]
Mark any statement you cannot match to the input above as NOT IN INPUT.
Return the answer as three bullet lists.
```

A person then checks the total against the spreadsheet and checks every date against the record.

## When a quote needs to change

After sending, do not edit the quote. Issue a revised quote with a new number or version and the date, and mark the old one as superseded in the record. The customer should never hold two live quotes with different totals.

## Hypothetical example

*A fictional printer found that three quotes in a month had a wrong total because an assistant had typed the arithmetic by hand. The owner moved the totals to a spreadsheet with locked formulas and added the ten-point check above. In the next month's log, no quote needed a corrected total. The example is hypothetical.*

## Checklist

- [ ] Totals come from a spreadsheet or quoting tool.
- [ ] The rounding method is written down and applied consistently.
- [ ] Discount limits are written and the approver is named.
- [ ] Quotes have a calendar validity date and a version.

## Common mistakes

- **Discounting without looking at the margin.**
- **Confusing markup and margin.**
- **Editing a sent quote.**
"""

# ============================================================ CH 15 TICKET TRIAGE
LV = {"High": 3, "Medium": 2, "Low": 1}
def prio(u, i):
    s = LV[u] + LV[i]
    return "P1" if s == 6 else "P2" if s == 5 else "P3" if s >= 3 else "P4"
assert [prio("High", "High"), prio("High", "Medium"), prio("Medium", "Medium"), prio("Low", "Medium"), prio("Low", "Low")] == ["P1", "P2", "P3", "P3", "P4"]
grid = [[u] + [prio(u, i) for i in ("High", "Medium", "Low")] for u in ("High", "Medium", "Low")]
V["t_grid"] = table(["Urgency / Impact", "High impact", "Medium impact", "Low impact"], grid, [2, 1.5, 1.5, 1.5])
assert grid == [["High", "P1", "P2", "P3"], ["Medium", "P2", "P3", "P3"], ["Low", "P3", "P3", "P4"]]
TG = {"P1": (1, 4), "P2": (4, 8), "P3": (8, 24), "P4": (24, 40)}   # first response, resolution target (working hours)
V["t_targets"] = table(["Priority", "First response (working hours)", "Resolution target (working hours)", "Typical case"],
                       [["P1", "1", "4", "Safety, no service, wrong charge to a card, a threat"], ["P2", "4", "8", "Order at risk of missing a fixed date"],
                        ["P3", "8", "24", "Question or fault with a workaround"], ["P4", "24", "40", "Suggestion, small request, no deadline"]], [1, 2, 2.2, 4])
tickets = [("T01", "Installed sign loose and overhanging footpath", "High", "High"),
           ("T02", "Event banner needed Friday, proof not yet approved", "High", "Medium"),
           ("T03", "Invoice shows wrong total", "Medium", "Medium"),
           ("T04", "Asks for opening hours at holiday time", "Low", "Low"),
           ("T05", "Colour on printed proof looks different", "Medium", "Medium"),
           ("T06", "Complaint: installer arrived late, customer upset", "Medium", "High"),
           ("T07", "Wants to change delivery address next week", "Medium", "Low"),
           ("T08", "Asks if a past design can be reused", "Low", "Low"),
           ("T09", "Card charged twice", "High", "High"),
           ("T10", "Needs a copy of an old invoice", "Low", "Medium"),
           ("T11", "Sign delivered damaged, event tomorrow", "High", "High"),
           ("T12", "Suggests a new sign material", "Low", "Low")]
rows = [[i, d, u, im, prio(u, im)] for i, d, u, im in tickets]
V["t_log"] = table(["Ticket", "Summary", "Urgency", "Impact", "Priority"], rows, [1, 5, 1.3, 1.3, 1.2])
from collections import Counter
cnt = Counter(prio(u, im) for _, _, u, im in tickets)
assert cnt == {"P1": 3, "P2": 2, "P3": 4, "P4": 3}
V["t_cnt"] = ", ".join(f"{p}: {cnt.get(p, 0)}" for p in ("P1", "P2", "P3", "P4"))
assert sum(cnt.values()) == 12
# due times
recv = dt.datetime(2026, 10, 14, 15, 0)
due2 = add_work_hours(recv, TG["P2"][0]); assert due2 == dt.datetime(2026, 10, 15, 11, 0)
V["t_recv"] = ft(recv) + " 14 Oct"; V["t_due2"] = ft(due2) + " 15 Oct"
recv1 = dt.datetime(2026, 10, 16, 16, 30)   # Friday
due1 = add_work_hours(recv1, 1); assert due1 == dt.datetime(2026, 10, 19, 9, 30)
V["t_recv1"] = ft(recv1); V["t_due1"] = ft(due1)
esc_rows = []
for lab, p, r in (("P1 received", "P1", recv1), ("P2 received", "P2", recv)):
    fr = TG[p][0]
    l1 = add_work_hours(r, fr); l2 = add_work_hours(r, fr * 2); l3 = add_work_hours(r, fr * 3)
    esc_rows.append([lab + " " + ft(r), ft(l1), ft(l2), ft(l3)])
assert esc_rows[0][1:] == ["Mon 09:30", "Mon 10:30", "Mon 11:30"]
assert esc_rows[1][1:] == ["Thu 11:00", "Thu 15:00", "Fri 11:00"]
V["t_esc"] = table(["Case", "Response due: triage owner alerted", "Twice the time: service lead", "Three times: owner"], esc_rows, [3, 2.2, 2.2, 2])
V["t_esc2"] = esc_rows[1][1:]
# clock pause
a = dt.datetime(2026, 10, 12, 10, 0); b = dt.datetime(2026, 10, 15, 12, 0)
p0 = dt.datetime(2026, 10, 12, 11, 30); p1 = dt.datetime(2026, 10, 14, 14, 30)
gross = work_hours(a, b); paused = work_hours(p0, p1); netw = round(gross - paused, 2)
assert (gross, paused, netw) == (26.0, 19.0, 7.0)
V["t_gross"], V["t_paused"], V["t_net"] = f"{gross:.0f}", f"{paused:.0f}", f"{netw:.0f}"
V["t_over"] = f"{netw - 8:.0f}" if netw > 8 else "0"
assert netw <= 8

C["ch15-ticket-triage-and-escalation.md"] = """# Chapter 15: Ticket Triage, Priority and Escalation

Chapter 7 gave a one-page escalation matrix. This chapter adds the part below it: how each incoming case gets a priority, how the clock runs on it, and when it climbs to a more senior person without anyone having to remember. A "ticket" here means any customer case in your shared record, whether it came by email, phone, chat or a message to a social account.

## The ticket record

Each case has these fields, in the order a person reads them:

| Field | Rule |
|---|---|
| Ticket number | Assigned when logged, never reused |
| Received | Date and time the customer wrote, not the time you saw it |
| Channel | Email, phone, chat, in person, other |
| Customer and order reference | Reference only; keep personal data to what is needed |
| Category | One from your list (for example question, fault, delivery, billing, complaint) |
| Urgency and impact | Chosen from the matrix below, with a one-line reason |
| Priority | Derived from the matrix, not chosen |
| Owner | One named person |
| Status | New, Open, Waiting on customer, Resolved, Closed |
| Next step and date | Always filled in while the case is open |

## Priority from urgency and impact

A common problem is that every case feels urgent to the person handling it. A matrix separates two questions. **Urgency:** how soon does something go wrong if nothing is done? **Impact:** how much is affected: safety, money, many people, a key customer? Score each as High, Medium or Low, and look up the priority:

{{t_grid}}

The rule behind the grid: High is 3, Medium is 2, Low is 1; a total of 6 is P1, 5 is P2, 3 or 4 is P3 and 2 is P4. A safety issue or a threat skips the grid and goes straight to the owner under Chapter 7.

Each priority has a first-response target and a resolution target, in working hours. These are examples that the owner sets from the baseline in Chapter 12:

{{t_targets}}

## Twelve tickets, triaged

The same fictional shop receives these tickets in a day. The priority comes from the grid, not from the volume of the customer's message.

{{t_log}}

Counts by priority: {{t_cnt}}. Three P1 tickets in a day would overwhelm most small teams, which is why the escalation ladder below exists, and why a business reviews whether the same cause keeps producing P1 cases.

**Check:** if two people triage the same ticket differently, the definitions of urgency and impact are unclear. Write an example for each cell of the grid.

## The escalation ladder

Escalation should be automatic and time-based. A simple three-step ladder:

1. **At the first-response time:** if the ticket has no reply, the triage owner is alerted.
2. **At twice the time:** the service lead takes it over.
3. **At three times the time:** the owner is informed.

The times follow working hours, so a case received on Friday evening is counted from Monday morning. Two examples from the fictional shop, with the due times calculated from its 09:00 to 17:00 weekday clock:

{{t_esc}}

For the P1 received {{t_recv1}}, only 30 minutes remain that day, so the first-response time of one working hour falls at {{t_due1}}, on the Monday. A real P1 needs a person the same day under the matrix in Chapter 7; the arithmetic only shows how the clock behaves. That is one reason to write an out-of-hours rule for the cases that cannot wait.

For the P2 received {{t_recv}}, two hours remain that day, so the four-hour response falls at {{t_due2}}.

## Pausing the clock

When the team is waiting for the customer, the resolution clock should not run. Write the pause rules, or the numbers punish the team for the customer's delay.

A fictional P2 case: received Monday 12 October at 10:00, first reply at 11:30 asking for a photo, the customer sends the photo on Wednesday 14 October at 14:30, and the case is resolved on Thursday 15 October at 12:00.

| Measure | Working hours |
|---|---|
| Received to resolved, clock never paused | {{t_gross}} |
| Waiting on the customer (Monday 11:30 to Wednesday 14:30) | {{t_paused}} |
| Counted against the resolution target | {{t_net}} |

The target for P2 is 8 working hours, so the case met it. Without the pause it would have shown as {{t_gross}} hours and counted as a miss. Record the pause start and end in the ticket, and re-open the clock when the customer replies. If the customer does not reply, the close rule applies: after a set number of working days with no reply, send one last message and close.

## Duplicates, reopened and linked tickets

- **Duplicates:** if the same customer sends the same problem twice, link the second to the first and answer once.
- **Reopened:** if the customer replies after closure about the same problem, reopen the original; do not create a new ticket, and flag it in the weekly review as a possible incomplete fix.
- **Linked:** if one fault affects many customers, create one parent ticket and link the others, so one fix and one message cover them.

## Using AI for triage

AI can suggest category, urgency and impact from the customer's words, as with routing (Chapter 2). The priority itself is derived from the grid, and a person confirms it. Never let AI close a ticket.

**Prompt (untested in this environment):**

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
For the customer message below, suggest a category from this list [paste list], and an urgency and impact of High, Medium or Low. For each, quote the words from the message that support it. If the message mentions injury, danger, a legal claim, a threat or a data request, reply only "ESCALATE TO OWNER" with the quoted words. Do not decide the priority. Message: [paste]
Mark any statement you cannot match to the input above as NOT IN INPUT.
Return the answer as short labelled lines.
```

Check the first twenty suggestions against your own judgement, as in Chapter 2, and re-check whenever the categories change.

## Hypothetical example

*A fictional garden-furniture seller treated every complaint as urgent, so delivery damage and general queries competed for attention. After adopting the grid, she found in her own log that most tickets were P3, and that two P1 cases a week were both from damaged deliveries. She changed the courier packaging instruction and kept the triage. The example is hypothetical.*

## Checklist

- [ ] Every ticket has urgency, impact, and a priority derived from the grid.
- [ ] Targets are in working hours and the clock rules are written.
- [ ] The escalation ladder has three steps with named people.
- [ ] Waiting on the customer pauses the clock and is recorded.

## Common mistakes

- **Letting the loudest customer set the priority.**
- **No pause rule**, so the numbers blame the team for customer delay.
- **Closing tickets without telling the customer.**
"""

# ============================================================ CH 16 TONE
def stats(t):
    sents = [s for s in re.split(r"(?<=[.!?])\s+", t.strip()) if s]
    w = len(t.split())
    return w, len(sents), w / len(sents)
pairs = [
 ("Late delivery",
  "Unfortunately we are unable to confirm the delivery date at this point in time as the matter is currently being looked into by our logistics department and we will revert to you in due course.",
  "I am sorry the delivery is late. I do not have a confirmed date yet. I have asked the delivery team for one and will write to you by 4 pm tomorrow."),
 ("Refusing a refund",
  "As per our policy, refunds are not possible on custom items, so your request cannot be accepted.",
  "I cannot refund a custom item under our policy. I can offer a free reprint if the fault is ours. Please send a photo of the problem and I will check it today."),
 ("Wrong item",
  "We apologise for any inconvenience that may have been caused by the error in your order which occurred due to a mistake on our side.",
  "We sent the wrong item. That was our mistake. I will send the right one and arrange collection of the wrong one. Which day suits you?"),
 ("Needs information",
  "In order to proceed with your enquiry it will be necessary for you to provide us with the relevant documentation at your earliest convenience.",
  "To go ahead I need two things: your order number and a photo of the fault. Please send them when you can."),
]
rows = []; tw = []
for n, b, a in pairs:
    wb, sb, ab = stats(b); wa, sa, aa = stats(a)
    assert aa < ab, n   # rewrite uses shorter sentences (word count may go up when an offer is added)
    rows.append([n, f"{wb}", f"{ab:.1f}", f"{wa}", f"{aa:.1f}"]); tw.append((wb, wa))
V["tone_stats"] = table(["Pair", "Words before", "Words per sentence before", "Words after", "Words per sentence after"], rows, [2.2, 1.2, 1.8, 1.2, 1.8], right=(1, 2, 3, 4))
V["tone_b_tot"], V["tone_a_tot"] = str(sum(b for b, _ in tw)), str(sum(a for _, a in tw))

V["tone_longer"] = [p[0] for p, (b, a) in zip(pairs, tw) if a > b]
for i, (n, b, a) in enumerate(pairs, 1):
    V[f"tone_b{i}"], V[f"tone_a{i}"] = b, a
# goodwill budget
budget = D("150.00"); gest = [D(x) for x in ("25", "40", "15", "30", "20", "35")]
run = D(0); rows = []; first_over = None
for i, g in enumerate(gest, 1):
    run += g
    over = run > budget
    if over and first_over is None: first_over = i
    rows.append([f"Case {i}", money(g), money(run), money(budget - run) if not over else f"over by {money(run - budget)}", "needs owner approval" if over else "within budget"])
assert run == D("165.00") and first_over == 6
V["tone_gw"] = table(["Gesture", "Amount", "Running total", "Left in the month", "Decision"], rows, [1.4, 1.2, 1.5, 1.8, 2], right=(1, 2))
V["tone_gw_tot"] = money(run); V["tone_gw_over"] = money(run - budget); V["tone_gw_b"] = money(budget)

C["ch16-tone-and-difficult-conversations.md"] = """# Chapter 16: Tone, Difficult Conversations and De-escalation

Chapter 9 checks tone with a single line on the scorecard. This chapter shows what good tone looks like when a customer is unhappy, how to write replies that calm a situation instead of inflaming it, and how far AI should go in changing the tone of a message. It is guidance on practice, not legal advice, and it does not describe what the law requires of you when you handle a complaint or a refund. Check that for your market.

## What an upset customer needs

An upset customer usually wants four things, in this order:

1. To be **heard**: a sign that someone has read the actual message.
2. To know **what happens next**, and by when.
3. To see that the business takes **ownership** of what it controls.
4. A **fair outcome** within what you can offer.

Most reply failures skip the first two: they go to a policy statement. Reversing the order improves almost any reply.

## The four-part reply

| Part | Purpose | Example |
|---|---|---|
| Acknowledge | Show you read it, and name the problem in their terms | "Your banner arrived with a torn corner and you need it for Friday." |
| Own | Take responsibility for what is yours; do not blame the customer or another team | "That should not have happened." |
| Act | Say what you will do, and what you need from them | "I am arranging a reprint. Please send a photo of the damage." |
| Date | Give a specific time for the next message | "I will write again by 11 am tomorrow." |

An apology is appropriate when something went wrong on your side. State it once, plainly. Check what your business is permitted to admit in writing, for example with an adviser, before an apology about a serious matter.

## Before and after

Four fictional replies, before and after. The rewrites use shorter sentences and put the action first.

**1. {{tone_t1}}**

- Before: "{{tone_b1}}"
- After: "{{tone_a1}}"

**2. {{tone_t2}}**

- Before: "{{tone_b2}}"
- After: "{{tone_a2}}"

**3. {{tone_t3}}**

- Before: "{{tone_b3}}"
- After: "{{tone_a3}}"

**4. {{tone_t4}}**

- Before: "{{tone_b4}}"
- After: "{{tone_a4}}"

Counted with a script:

{{tone_stats}}

The four "before" replies total {{tone_b_tot}} words and the "after" replies {{tone_a_tot}}. The point is not length: every "after" reply has shorter sentences, and the refund reply is longer because it adds an offer and a next step. Words per sentence is a rough readability indicator only: short sentences are easier to read quickly, and it says nothing about whether the reply is kind or correct. The "after" replies also make no promise the record does not support, which the scorecard checks separately.

## Phrases to retire

| Instead of | Say |
|---|---|
| "As per my last email" | Restate the point in one line |
| "Unfortunately we are unable to" | State what you can do, then what you cannot |
| "Please be advised" | Delete it |
| "You should have" | "The instructions were unclear. I will fix them." where true |
| "We apologise for any inconvenience" | "I am sorry that [specific problem] happened" |
| "In due course" | A date and time |

Do not use sarcasm, capital letters or exclamation marks in a reply to a complaint, and do not copy in senior people to put pressure on the customer.

## Handling a complaint, step by step

1. **Log it** as a ticket, with the customer's own words (Chapter 15).
2. **Acknowledge** within the acknowledgement standard (Chapter 6).
3. **Gather the facts** from the record, not from memory: order, dates, promises made.
4. **Decide** within your authority, or pass it to the approver (Chapter 7).
5. **Reply** using the four-part structure, with a date.
6. **Do what you said**, on the date you said.
7. **Close** by asking whether the matter is resolved, and log the cause.

If the customer is abusive, threatens harm or threatens legal action, do not argue. Record the exact words, stop automated replies, and send it to the owner, who decides how to respond.

## When to move to a call

Move from text to a call when a message exchange has gone three rounds without progress, when the customer asks for one, or when the issue is complicated enough that writing misleads. After the call, write a short summary and send it so that both sides hold the same record, and log any promise (Chapter 1).

## A goodwill budget

Small gestures, such as a free reprint or a discount on the next order, can turn a bad experience around. Without a limit they become a habit. The owner can set a monthly goodwill budget and a maximum per case; the numbers are the owner's own choice. A fictional month with a budget of {{tone_gw_b}}:

{{tone_gw}}

By the sixth case the total reaches {{tone_gw_tot}}, which is {{tone_gw_over}} over the budget, so that gesture needs the owner's approval. The budget does not mean that a fair outcome is refused; it means that a larger spend is a decision, recorded with its reason. If the monthly total keeps hitting the limit, the cause is usually a process fault upstream, and Chapter 9's error-cause method applies.

## Where AI helps and where it does not

**Helps:** shortening a message you wrote, checking whether the reply names a next step and a time, role-playing a difficult customer for practice, and suggesting a calmer rewording of a draft.

**Does not:** deciding the outcome, offering a remedy, apologising on the business's behalf for a serious matter, or sending anything to a customer without a person reading it.

**Prompt (untested in this environment):**

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Rewrite the draft reply below in a calm, plain tone using four parts: acknowledge, own, act, date. Keep every fact, date and offer exactly as written. Do not add any apology for a serious matter, refund, compensation or date that is not in the draft. If a part is missing in the draft, write "TO CONFIRM: [part]". Under 90 words. Draft: [paste]
Mark any statement you cannot match to the input above as NOT IN INPUT.
Return the answer as plain text.
```

A person compares the rewrite with the original and removes anything that was not in the draft.

## Hypothetical example

*A fictional bridal-accessories seller received a long, angry message about a late veil. The owner wrote the four-part reply with a specific time for the next message, and moved to a phone call when the customer replied a second time. The matter was settled with a replacement. In her own log she noted that the call took 10 minutes where the previous three rounds of email had taken two days. The example is hypothetical.*

## Checklist

- [ ] Replies to complaints use acknowledge, own, act and date.
- [ ] Stock phrases that sound like a shield have been retired.
- [ ] A goodwill budget and a per-case limit are set by the owner.
- [ ] AI rewrites are compared with the original before sending.

## Common mistakes

- **Leading with policy.**
- **Promising a date nobody owns.**
- **Letting AI apologise or compensate.**
"""
for i, (n, _, _) in enumerate(pairs, 1):
    V[f"tone_t{i}"] = n
