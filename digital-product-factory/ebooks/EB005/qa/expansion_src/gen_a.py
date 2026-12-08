"""Chapters 11-13: follow-up cadence, response-time arithmetic, objection library. All business data fictional."""
import datetime as dt
from h import *

C = {}  # chapter file -> template text

# ============================================================ CH 11 FOLLOW-UP CADENCE
sent = dt.date(2026, 10, 13)
assert sent.weekday() == 1  # Tuesday
offs = [(2, "Email", "Check the quote arrived and offer to answer questions"),
        (5, "Phone call", "Ask what is still undecided; note the answer in their words"),
        (10, "Email", "Send one new piece of information the lead asked about"),
        (15, "Email", "Close-out: say the quote lapses, invite a reply, no pressure")]
rows = [[f"Touch {i+1}", f"+{o} working days", fd(add_wd(sent, o)), ch, pu] for i, (o, ch, pu) in enumerate(offs)]
V["cad_table"] = table(["Touch", "Offset", "Date", "Channel", "Purpose"], rows, [1, 1.6, 2, 1.3, 4.5])
V["cad_d1"], V["cad_d2"], V["cad_d3"], V["cad_d4"] = (fd(add_wd(sent, o)) for o, _, _ in offs)
assert V["cad_d1"] == "Thu 15 Oct 2026" and V["cad_d4"] == "Tue 03 Nov 2026"
V["cad_sent"] = fd(sent)
# weekly load
quotes, touches, span_weeks = 18, 4, 3
per_week = quotes * touches // span_weeks
assert quotes * touches % span_weeks == 0 and per_week == 24
min_manual = 4 + 2 + 1
min_ai = 2 + 2 + 1
V["cad_week"] = str(per_week)
V["cad_manual"] = str(min_manual); V["cad_ai"] = str(min_ai)
V["cad_min_manual"] = str(per_week * min_manual); V["cad_min_ai"] = str(per_week * min_ai)
V["cad_hr_manual"] = f"{D(per_week*min_manual)/60:.1f}"; V["cad_hr_ai"] = f"{D(per_week*min_ai)/60:.1f}"
assert (V["cad_min_manual"], V["cad_min_ai"]) == ("168", "120")
assert (V["cad_hr_manual"], V["cad_hr_ai"]) == ("2.8", "2.0")
# next month date
said = dt.date(2026, 10, 14)
first = dt.date(2026, 11, 1)
while not is_wd(first): first += dt.timedelta(days=1)
V["cad_nextmonth"] = fd(first)
assert V["cad_nextmonth"] == "Mon 02 Nov 2026"
# nurture cadence: three touches, 30 calendar days apart from a start date
start = dt.date(2026, 10, 5)
nur = [start + dt.timedelta(days=30 * k) for k in (1, 2, 3)]
V["cad_nur"] = ", ".join(fd(d) for d in nur)
assert nur[0] == dt.date(2026, 11, 4) and nur[2] == dt.date(2027, 1, 3)  # last falls on a Sunday
V["cad_nur_last"] = fd(nur[2]); assert not is_wd(nur[2])
V["cad_nur_fix"] = fd(next_wd(nur[2])); assert V["cad_nur_fix"] == "Mon 04 Jan 2027"

C["ch11-follow-up-cadence.md"] = """# Chapter 11: Designing a Follow-Up Cadence

Most quotes that go quiet are not refused. They are forgotten, on one side or both. A follow-up cadence is a written plan for what the team sends after a quote or enquiry, when, by which channel and when to stop. Chapter 4 introduced the idea in one paragraph. This chapter turns it into a design you can copy, with the dates worked out so the plan does not depend on anyone's memory.

All business names and figures in this chapter are fictional. They show the method, not what results to expect.

## What a cadence must do

A cadence is good when it meets four tests:

1. **Every touch adds something.** A message that only says "just checking in" gives the lead nothing to answer. Each touch should confirm, answer, offer information or close the matter.
2. **It has an end.** After a set number of touches the lead is either won, lost, moved to a nurture list, or closed. An open-ended chase wears out the relationship and clutters the pipeline.
3. **The dates are in the record.** Each touch is entered as a dated next step, so the weekly review (Chapter 5) can see what is due.
4. **The lead can stop it.** A request to stop contact is honoured at once and recorded. Check the rules for your market on marketing messages and consent; this book does not state them.

## A quote cadence, worked through

Kestrel Signs, a fictional two-person sign and print shop, sends a quote on {{cad_sent}}. Its written cadence is four touches, counted in working days after the quote is sent (Monday to Friday, no holidays in this example). The dates are calculated, not estimated.

{{cad_table}}

Notes on the design:

- Touch 1 is early and light: it only confirms receipt. Quotes sent to the wrong address are found here.
- Touch 2 is a call because a conversation finds the real obstacle faster than a third email.
- Touch 3 must carry something new, such as a sample, a delivery date from the record, or an answer to a question the lead asked. If there is nothing new, skip it and say so in the record rather than sending filler.
- Touch 4 closes the loop. After {{cad_d4}} the quote is marked "lapsed, no reply" and the lead leaves the active pipeline.

**Check:** if a touch falls on a weekend or a holiday you observe, move it to the next working day and write the new date, as the calendar says.

## A cadence for new enquiries

A new enquiry is a different case: the lead has just asked, so speed matters more than spacing. A simple pattern, scored by the qualification standard in Chapter 3:

| Score band | First reply | Follow-up if no answer | End |
|---|---|---|---|
| 6 to 8 (pursue) | Within the routing time limit | Day 1, day 3 and day 7 after the first reply | Close with a reason after day 7 |
| 4 to 5 (nurture) | Standard reply | One follow-up after 5 working days | Move to the nurture list |
| Below 4 (decline) | Polite decline or referral | None | Close with a reason |

The day numbers are examples. Set yours from your own record: look at when replies actually arrive, and put the touches where replies have been arriving.

## The nurture list

A nurture list holds people who may need you later. It is not a place to hide cold leads. Keep three rules:

- Only people who have not asked to stop, and for whom your market's rules on contact allow it.
- A fixed number of touches. For example three, 30 calendar days apart, starting from the day the lead entered the list ({{cad_nur}}).
- A check against the calendar: the third date above falls on {{cad_nur_last}}, which is a Sunday, so the touch moves to {{cad_nur_fix}}.

Each nurture touch should be useful to the reader, such as a seasonal reminder relevant to what they asked about, a short guide, or a change in your service. If you have nothing useful, send nothing.

## Handling the replies

| Reply | What it means | Next step in the record |
|---|---|---|
| "Yes, go ahead" | Decision | Confirm scope and price in writing, start handover (Chapter 5) |
| "Not now, try next month" | Real timing | Set the date to the first working day of next month, not "next month". From a call on 14 October 2026 that is {{cad_nextmonth}} |
| "Too expensive" | Objection | Ask what they are comparing it with; see Chapter 13 |
| "Need to ask my partner or manager" | Another decision maker | Ask for a short call with them or a one-page summary they can forward |
| "Who are you again?" | Lead lost the context | Re-send the enquiry summary in their own words |
| "Stop" or "Remove me" | Opt-out | Stop at once, mark the record, confirm once |
| No reply to Touch 4 | Silent | Close as "lapsed, no reply" |

## How much time the cadence takes

A cadence must fit in the week. Kestrel Signs has {{cad_q}} open quotes and each quote receives {{cad_t}} touches over three weeks. If touches are staggered evenly, that is {{cad_week}} touches a week. A touch costs {{cad_manual}} minutes when written by hand (4 to write, 2 to check, 1 to log). If a draft from AI shortens the writing to 2 minutes while the check and the log stay the same, a touch costs {{cad_ai}} minutes. The week then needs:

| Method | Minutes per touch | Touches a week | Minutes a week | Hours a week |
|---|---|---|---|---|
| By hand | {{cad_manual}} | {{cad_week}} | {{cad_min_manual}} | {{cad_hr_manual}} |
| AI draft, person checks | {{cad_ai}} | {{cad_week}} | {{cad_min_ai}} | {{cad_hr_ai}} |

The minutes per touch are assumptions for the example. Time a handful of your own touches before you believe any saving. The check and the log do not disappear, and they are where mistakes are caught.

**Prompt (untested in this environment):**

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Write a follow-up email of under 90 words for touch [number] of our quote cadence. Use only the facts in the record extract below. Include one new piece of information from the extract; if there is none, reply with exactly "NOTHING NEW TO SEND". Do not mention discounts, deadlines or prices that are not in the extract. Record extract: [paste]
Mark any statement you cannot match to the input above as NOT IN INPUT.
Return the answer as plain text with a subject line.
```

## Common reasons a cadence fails

- **Dates kept in heads.** The next step has no date in the record.
- **Same message, four times.** Each touch must be different from the last.
- **No stop rule.** The lead never leaves the active pipeline and the forecast is inflated.
- **Touches sent by someone who does not know the history.** The sender reads the record first.

## Hypothetical example

*Kestrel Signs, a fictional shop, had 18 open quotes and no cadence. The owner wrote the four-touch plan above, entered the dates for each quote in the shared record, and added the weekly review of touches due. After six weeks she counted how many quotes had received at least one follow-up in her own log: all of them, compared with some before. The count of won quotes was too small to say whether the cadence changed it.*

## Checklist

- [ ] The cadence has a fixed number of touches and an end.
- [ ] Touch dates are calculated from the calendar and entered in the record.
- [ ] Each touch carries something new, or is skipped with a note.
- [ ] Opt-outs are honoured at once and recorded.

## Common mistakes

- **Chasing without new information.**
- **"Next month" recorded as a month, not a date.**
- **Nurture lists with no limit on touches.**
"""
V["cad_q"], V["cad_t"] = str(quotes), str(touches)

# ============================================================ CH 12 RESPONSE-TIME ARITHMETIC
D0 = lambda d, h, m: dt.datetime(2026, 10, d, h, m)
cases = [  # id, tier, received, acknowledged, answered
    ("S01", "Standard", D0(5, 9, 40), D0(5, 10, 15), D0(5, 15, 30)),
    ("S02", "Standard", D0(5, 14, 5), D0(5, 16, 0), D0(6, 11, 0)),
    ("S03", "Standard", D0(6, 16, 30), D0(7, 9, 20), D0(8, 14, 10)),
    ("S04", "Standard", D0(7, 11, 0), D0(7, 11, 40), D0(7, 16, 45)),
    ("S05", "Standard", D0(8, 15, 50), D0(9, 9, 10), D0(12, 10, 30)),
    ("S06", "Standard", D0(9, 10, 20), D0(9, 12, 0), D0(9, 16, 20)),
    ("S07", "Standard", D0(12, 9, 30), D0(12, 10, 0), D0(13, 9, 45)),
    ("S08", "Standard", D0(12, 13, 0), D0(12, 13, 50), D0(14, 12, 0)),
    ("S09", "Standard", D0(13, 16, 15), D0(14, 9, 30), D0(26, 11, 0)),
    ("S10", "Standard", D0(14, 10, 10), D0(14, 10, 50), D0(15, 10, 0)),
    ("P01", "Priority", D0(6, 9, 15), D0(6, 9, 45), D0(6, 13, 0)),
    ("P02", "Priority", D0(8, 12, 30), D0(8, 14, 0), D0(9, 12, 0)),
    ("P03", "Priority", D0(13, 15, 40), D0(14, 9, 20), D0(14, 15, 0)),
    ("P04", "Priority", D0(14, 11, 20), D0(14, 12, 10), D0(15, 17, 0)),
]
STD = {"Standard": (8, 24), "Priority": (4, 8)}
data = {}
for cid, tier, rc, ak, an in cases:
    data[cid] = (tier, work_hours(rc, ak), work_hours(rc, an))
rows = []
for cid, tier, rc, ak, an in cases:
    ha, hn = data[cid][1], data[cid][2]
    rows.append([cid, tier, rc.strftime("%d %b %H:%M"), f"{ha:.2f}", f"{hn:.2f}", str(STD[tier][1]), "yes" if hn <= STD[tier][1] else "NO"])
V["rt_table"] = table(["Case", "Tier", "Received", "Ack. hours", "Answer hours", "Standard", "Within"], rows, [1.1, 1.4, 2, 1.6, 1.7, 1.5, 1.2], right=(3, 4, 5))
assert data["S01"][1] == 0.58 and data["S01"][2] == 5.83
assert data["S03"][2] == work_hours(D0(6, 16, 30), D0(8, 14, 10))
std_ans = [data[c][2] for c in data if c.startswith("S")]
pri_ans = [data[c][2] for c in data if c.startswith("P")]
all_ans = std_ans + pri_ans
V["rt_std_list"] = ", ".join(f"{x:.2f}" for x in sorted(std_ans))
mean_s, med_s = sum(std_ans) / len(std_ans), median(std_ans)
assert mean_s > med_s
V["rt_mean_s"], V["rt_med_s"] = f"{mean_s:.2f}", f"{med_s:.2f}"
without = [x for x in std_ans if x != max(std_ans)]
V["rt_mean_wo"] = f"{sum(without)/len(without):.2f}"; V["rt_med_wo"] = f"{median(without):.2f}"
V["rt_max"] = f"{max(std_ans):.2f}"
p80 = nearest_rank(std_ans, 80)
V["rt_p80"] = f"{p80:.2f}"
V["rt_p80_rank"] = str(__import__("math").ceil(0.8 * len(std_ans)))
std_within = sum(1 for x in std_ans if x <= 24)
pri_within = sum(1 for x in pri_ans if x <= 8)
V["rt_std_within"] = f"{std_within} of {len(std_ans)}"; V["rt_pri_within"] = f"{pri_within} of {len(pri_ans)}"
V["rt_all_within"] = f"{std_within+pri_within} of {len(all_ans)}"; V["rt_all_pct"] = pct(std_within + pri_within, len(all_ans))
V["rt_pri_med"] = f"{median(pri_ans):.2f}"
ack_all = [data[c][1] for c in data]
V["rt_ack_med"] = f"{median(ack_all):.2f}"
V["rt_ack_max"] = f"{max(ack_all):.2f}"
# which cases missed
V["rt_missed"] = ", ".join(c for c in data if data[c][2] > STD[data[c][0]][1])
# calendar-hours trap: S05 received Thu 8 Oct 15:50 answered Mon 12 Oct 10:30
cal_h = (D0(12, 10, 30) - D0(8, 15, 50)).total_seconds() / 3600
V["rt_cal_s05"] = f"{cal_h:.1f}"; V["rt_work_s05"] = f"{data['S05'][2]:.2f}"
assert round(cal_h, 1) == 90.7
# capacity
contacts, mins, prod = 32, 9, 360
need = contacts * mins; util = D(need) * 100 / prod
V["cap_need"] = str(need); V["cap_util"] = f"{util:.0f}%"
surge = D(contacts) * D("1.25"); need2 = surge * mins
assert need == 288 and need2 == 360
V["cap_surge"] = f"{surge:.0f}"; V["cap_need2"] = f"{need2:.0f}"
back = (surge - D(prod) / mins)
V["cap_slack"] = f"{(D(prod)/mins):.0f}"
c36 = 36 * mins
V["cap_36need"] = str(c36); V["cap_36over"] = str(c36 - prod); V["cap_36util"] = f"{D(c36)*100/prod:.0f}%"
assert c36 == 324
# 40 contacts a day
c40 = 40 * mins; V["cap_40need"] = str(c40); V["cap_40over"] = str(c40 - prod); V["cap_40days"] = f"{D(prod*5)/(c40-prod):.0f}" if c40 > prod else "0"
assert c40 == prod
V["cap_40util"] = f"{D(c40)*100/prod:.0f}%"
assert c40 == 360
# people needed at 80% planned utilisation
import math
V["cap_people"] = str(math.ceil(D(c40) / (D(prod) * D("0.8"))))
assert V["cap_people"] == "2"
# backlog build: 44 contacts per day, capacity 40 per day
b_in, b_cap = 44, 40
V["cap_back_week"] = str((b_in - b_cap) * 5); assert (b_in - b_cap) * 5 == 20
V["cap_back_days"] = f"{D(20) / D(b_cap):.1f}"
assert V["cap_back_days"] == "0.5"

C["ch12-response-time-arithmetic.md"] = """# Chapter 12: Response Times and Workload, Worked Out

Chapter 6 says: measure for two weeks, publish a standard you met at least 80% of the time, and report the median. This chapter shows how to do that arithmetic on a real log, where the traps are, and how to check that the team has the capacity to keep the standard it publishes. All case data below is invented.

## Step 1: decide what the clock counts

Before any number is calculated, write the clock rules. A standard is only meaningful if everyone counts the same way. A sample set of rules, which you should replace with your own:

- **Working hours only.** The example business is open Monday to Friday, 09:00 to 17:00. Time outside those hours does not count.
- **Start.** The clock starts when the enquiry arrives, or at opening time if it arrives outside hours.
- **Acknowledgement stops the acknowledgement clock.** The first reply that confirms receipt.
- **Answer stops the answer clock.** The first reply that substantively answers the question, as Appendix A also records.
- **Waiting on the customer pauses the clock.** Chapter 15 shows how.

Calendar hours are the trap. Case S05 below arrived on Thursday 8 October at 15:50 and was answered on Monday 12 October at 10:30. That is {{rt_cal_s05}} calendar hours, but only {{rt_work_s05}} working hours, because the weekend and the overnight closures are not counted. Reporting calendar hours would call a one-working-day case "four days late".

## Step 2: log every case with times

The log needs three timestamps per case: received, acknowledged, answered. Fourteen cases from two fictional weeks (5 to 14 October 2026):

{{rt_table}}

Standards used: Standard tier, acknowledge within 8 working hours and answer within 24 (three working days of 8 hours); Priority tier, acknowledge within 4 and answer within 8. These are examples. Chapter 6's tier criteria apply to your own business.

## Step 3: summarise with the right measure

For the ten Standard cases the hours to answer, sorted, are {{rt_std_list}}.

| Measure | Value | Comment |
|---|---|---|
| Mean (average) | {{rt_mean_s}} hours | Pulled up by one long case |
| Median | {{rt_med_s}} hours | The middle of the sorted list, here the average of the 5th and 6th values |
| Longest case | {{rt_max}} hours | Case S09 |
| Mean without the longest | {{rt_mean_wo}} hours | Shows how much one case moved it |
| Median without the longest | {{rt_med_wo}} hours | Barely moves |

The median describes a typical case. The longest case still matters: it is a customer who waited, and the weekly review (Chapter 5) should read it. Report both, but set the standard from a measure that is not driven by one case.

## Step 4: set a standard you can keep

Chapter 6 says to promise what you met at least 80% of the time. One way to find that number is the 80th percentile by nearest rank: sort the cases, find the position 0.8 times the number of cases, round up, and read the value. With ten Standard cases the position is {{rt_p80_rank}}, and the value is {{rt_p80}} hours. In the baseline, 80% of the Standard cases were answered in {{rt_p80}} hours or less.

That gives a defensible starting point, and the owner may round up to a figure customers understand. The example standard of 24 working hours is above {{rt_p80}}, so the baseline suggests it is achievable. Whether the long case S09 was an exception or a pattern is the question for the weekly review. Do not delete the long case to make the number look better.

## Step 5: measure against the standard

Using the standards above:

| Tier | Cases within the answer standard | Median hours to answer |
|---|---|---|
| Standard | {{rt_std_within}} | {{rt_med_s}} |
| Priority | {{rt_pri_within}} | {{rt_pri_med}} |
| All cases | {{rt_all_within}} ({{rt_all_pct}}) | |

Cases outside the standard: {{rt_missed}}. The median acknowledgement across all fourteen cases is {{rt_ack_med}} working hours and the longest is {{rt_ack_max}}. Fourteen cases is a very small sample, so these figures describe these two weeks and nothing wider. Keep the log running, and the numbers become more stable.

**Check:** recompute one case by hand each week, and check that the log's formulas ignore blank cells. Appendix A shows the spreadsheet method.

## Step 6: check the capacity

A standard that the team cannot staff will fail however well it is written. A simple check uses three numbers: contacts per day, minutes to handle one contact, and the productive minutes one person has in a day.

Fictional example: {{cap_contacts}} contacts a day, {{cap_mins}} minutes each, one person with {{cap_prod}} productive minutes of an 8-hour day (the rest is meetings, breaks and other work).

| Case | Contacts a day | Minutes needed | Productive minutes | Load |
|---|---|---|---|---|
| Normal day | {{cap_contacts}} | {{cap_need}} | {{cap_prod}} | {{cap_util}} |
| Busy day, 36 contacts | 36 | {{cap_36need}} | {{cap_prod}} | {{cap_36util}} |
| Busier, 40 contacts | 40 | {{cap_40need}} | {{cap_prod}} | {{cap_40util}} |

At 40 contacts a day the one person has no slack at all, and any contact that takes longer than average creates a backlog. A design rule used in this book, which you should set yourself, is to plan staffing for a load of about 80% on a normal day. At 40 contacts a day that means {{cap_people}} people.

A backlog also builds slowly. If 44 contacts arrive each day and the team can handle 40, the difference is 4 a day, which is {{cap_back_week}} contacts after a week, or {{cap_back_days}} of a day of the team's capacity, and it keeps growing while the gap lasts. The queue is invisible until customers complain, so count the open cases at the same time each day.

## Step 7: what to do when the standard is missed

Weekly, list the cases outside the standard and name the cause: arrived outside hours, wrong routing, waiting on information, no approved answer, or too few people. A cause is useful if it leads to one change. If the main cause is capacity, the standard must be relaxed or the capacity raised. Do not ask the team to work faster.

**Prompt (untested in this environment):**

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
From the case list below, produce a table with each case, the tier, and the cause category I gave. Group the cases outside the standard by cause and count them. Do not calculate response times and do not suggest causes; use the cause column as written. Cases: [paste]
Mark any statement you cannot match to the input above as NOT IN INPUT.
Return the answer as a table, then one line giving the total.
```

The prompt asks for grouping and counting only. Do the time arithmetic in the spreadsheet, where it can be checked.

## Hypothetical example

*A fictional furniture restorer set a 24-hour standard on a guess. After logging for two weeks she found her own median answer time was 5 working hours but one in five answers took over three days, always for enquiries that needed a photo from the customer. She changed the clock rules so that waiting on the customer pauses the clock, and added a request for a photo to the acknowledgement. The standard stayed at 24 hours.*

## Checklist

- [ ] The clock rules are written: working hours, start, stop and pause.
- [ ] Every case has received, acknowledged and answered timestamps.
- [ ] The standard is based on a measured baseline, and the median is reported with the longest case.
- [ ] Capacity has been checked against the number of contacts a day.

## Common mistakes

- **Counting calendar hours** for a business that is closed at night and at weekends.
- **Removing long cases** from the log.
- **Promising a standard without checking capacity.**
"""
V["cap_contacts"], V["cap_mins"], V["cap_prod"] = str(contacts), str(mins), str(prod)

# ============================================================ CH 13 OBJECTION LIBRARY
tally = [("Price or budget", 14), ("Timing, not now", 9), ("Comparing another supplier", 8), ("Need more proof or examples", 5),
         ("Needs approval from someone else", 4), ("Worried about disruption", 3), ("Past bad experience", 2)]
tot = sum(n for _, n in tally); assert tot == 45
cum = 0; rows = []
for name, n in sorted(tally, key=lambda t: -t[1]):
    cum += n
    rows.append([name, str(n), pct(n, tot), pct(cum, tot)])
V["obj_table"] = table(["Objection category", "Mentions", "Share of mentions", "Cumulative share"], rows, [3, 1.2, 1.6, 1.6], right=(1, 2, 3))
V["obj_tot"] = str(tot)
top3 = sum(n for _, n in sorted(tally, key=lambda t: -t[1])[:3])
V["obj_top3"] = pct(top3, tot); assert V["obj_top3"] == "68.9%" and top3 == 31
V["obj_top3n"] = str(top3)
conv, withobj = 40, 31
V["obj_conv"], V["obj_with"] = str(conv), str(withobj)
V["obj_with_pct"] = pct(withobj, conv); assert V["obj_with_pct"] == "77.5%"
V["obj_per"] = f"{D(tot)/withobj:.2f}"; assert V["obj_per"] == "1.45"

C["ch13-the-objection-library.md"] = """# Chapter 13: Building the Objection Library

Chapter 4 says that an objection library is a list of objections, each with a response that can be checked against a source. This chapter shows how to build one from your own call notes, how to write a response that helps rather than pressures, and how to keep it honest when AI helps with drafting.

An objection is a reason a lead gives for not going ahead yet. It is information. Many are questions in disguise: "it is too expensive" may mean "I do not understand what is included". The aim is to understand which it is, and to answer with facts you can show.

## Step 1: collect before you write

Do not invent objections. Collect them from your own record for four to six weeks: after each call, write the lead's objection in their own words, with the date. Then group them. Fictional example: Kestrel Signs reviewed notes from {{obj_conv}} sales conversations. In {{obj_with}} of them ({{obj_with_pct}}) the lead raised at least one objection, and {{obj_tot}} objections were recorded in total, which is {{obj_per}} per conversation that had any.

Grouped and counted:

{{obj_table}}

The three largest groups account for {{obj_top3n}} of {{obj_tot}} mentions ({{obj_top3}}). Write those three responses first. The counts are from one fictional shop with a small sample, so they say nothing about which objections your leads raise. Count your own.

## Step 2: separate the types

Before writing a response, decide which type of objection it is, because each needs a different answer:

| Type | Example | What the lead needs |
|---|---|---|
| Information gap | "I did not realise installation was included" | A fact, with its source |
| Concern about risk | "What if it does not fit?" | The policy that covers it, quoted exactly |
| Real constraint | "Our budget is fixed until January" | A way to proceed within it, or an honest "not now" |
| Preference | "I would rather deal with someone local" | Acknowledgement; do not argue |
| A deal-breaker | "We need it by Friday" and you cannot | An honest no, and perhaps a referral |

Never turn a real constraint or a deal-breaker into an objection to be overcome. Declining politely is a valid outcome and protects your reputation.

## Step 3: a five-part response

A response that works in a conversation, and also in writing, has five parts:

1. **Acknowledge** what the lead said, in their words.
2. **Clarify** with one question to find out what lies behind it.
3. **Answer** with a fact from a source in your records.
4. **Check** that the answer addresses the concern.
5. **Next step**, with a date.

Worked through on a price objection. The lead writes: "Your quote is higher than another one I have."

- Acknowledge: "Thank you for telling me. It is useful to know you are comparing."
- Clarify: "Could you tell me what the other quote includes, such as installation and the warranty, so I can compare like with like?"
- Answer, only after they reply: "Ours includes installation and a two-year warranty, as in the quote section 3." (The warranty term is a fictional example, and the source column below says where it comes from.)
- Check: "Does that explain the difference you saw?"
- Next step: "I can send a line-by-line comparison by Thursday."

Nothing in the answer invents a reason the other supplier is worse. It uses only facts about your own offer.

## Step 4: the library format

Each entry has the same fields. A library without the source column is only a list of lines to say.

| Field | What goes in it |
|---|---|
| Objection (their words) | The wording the lead used, and the group |
| What may be behind it | One or two possibilities to clarify |
| Clarifying question | One open question |
| Response | The answer, written from the source |
| Source | The policy, price list or case record, with its date |
| Do not say | Statements that would be a promise, a comparison you cannot prove or a legal claim |
| Owner and review date | Who keeps it current |

A sample of three entries for the fictional shop:

| Objection | Clarifying question | Response from the source | Source | Do not say |
|---|---|---|---|---|
| "Too expensive" | "What are you comparing it to, and what does that include?" | Price covers design proof, printing, installation. Optional items are priced separately. | Price list v4, section 2 | "We will match any price." |
| "We need to think about it" | "Is there a part you are unsure about, or a date you need to decide by?" | The quote is valid until the date written on it. | Quote template, validity line | "The price will rise tomorrow." |
| "I had a bad experience with a sign company" | "What went wrong, so I can tell you how we handle it?" | Describe the proof approval step and the warranty terms. | Warranty policy v2; proof checklist | "That will never happen with us." |

The "Do not say" column matters most. It lists the sentences that turn a helpful answer into a promise or an unprovable claim.

## Step 5: using AI without inventing answers

AI can help with the grouping and with a first draft that you then check against the source. It must not supply the facts. Chapter 4 gave a prompt that groups objections. A second prompt can test a draft against its source:

**Prompt (untested in this environment):**

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Below are a draft objection response and the source text it should rely on. List every statement in the draft that is not supported by the source, quoting the draft. If every statement is supported, reply "ALL SUPPORTED". Do not rewrite the response. Draft: [paste]. Source: [paste]
Mark any statement you cannot match to the input above as NOT IN INPUT.
Return the answer as a bullet list.
```

An AI check can miss an unsupported statement, so a person reads the response against the source before it enters the library. Where a statement cannot be matched to a source, mark the entry "to be sourced" and keep it out of use.

## Step 6: practise and maintain

- **Role-play** the top three. One person plays the lead from a written scenario; the other answers. Compare the answer with the entry afterwards (Chapter 9 gives a practice prompt).
- **Review quarterly.** Delete entries that nobody has used and add any new objection that appears in three or more conversations.
- **Update on change.** When a price, warranty or policy changes, update every entry that cites it, in one sitting.

## When not to answer the objection

Some situations are not for the library. If the lead raises a complaint, a legal threat, a safety concern or a request for a refund, stop and use the escalation matrix (Chapter 7). If the lead says no clearly and finally, thank them, record the reason and close the case. Pressing a clear refusal costs more in reputation than it gains.

## Hypothetical example

*Kestrel Signs, a fictional shop, wrote entries for its three most common objections and put a "do not say" line on each. Two weeks later the owner found in her notes that a seller had told a lead the quote would "definitely" be honoured after its validity date, which the library's second entry says not to promise. She added the validity date to the first line of every quote and used the case in the next team meeting. The example is hypothetical and no result is claimed.*

## Checklist

- [ ] Objections were collected from the record in the leads' own words.
- [ ] The three largest groups have full entries with a source and a "do not say" line.
- [ ] A person has checked each response against its source.
- [ ] The library has an owner and a review date.

## Common mistakes

- **Treating every objection as something to overcome.**
- **Responses with no source.**
- **Writing the library from imagination.**
"""
