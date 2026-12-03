from h import *
import pilotdata as pdta
S = pdta.stats()
f1 = lambda x: f"{D(x).quantize(D('0.1'),rounding=ROUND_HALF_UP)}"

def ch18():
    base = ", ".join(map(str,pdta.BASE)); pil = ", ".join(map(str,pdta.PILOT)); cor = ", ".join(map(str,pdta.CORR))
    mt = tbl(["Measure","Baseline (15 quotes)","Pilot (15 quotes)","Change"],[
      ("Mean minutes per quote",f1(S['bmean']),f1(S['pmean']),f"-{f1(S['saved'])} minutes ({f1(S['pct'])}% less)"),
      ("Median minutes per quote",S['bmed'],S['pmed'],f"-{S['bmed']-S['pmed']} minutes"),
      ("Range (fastest to slowest)",f"{S['bmin']} to {S['bmax']}",f"{S['pmin']} to {S['pmax']}","Ranges overlap at 11 to 13 minutes"),
      ("Corrections made by the checker","not recorded",f"{S['corr']} in 15 quotes",f"{f1(S['corr100'])} per 100 quotes"),
      ("Errors that reached the customer","0 recorded","0","none")],["l","r","r","l"])
    assert sum(pdta.BASE)==226 and sum(pdta.PILOT)==142 and sum(pdta.CORR)==9
    assert f1(S['bmean'])=="15.1" and f1(S['pmean'])=="9.5" and f1(S['saved'])=="5.6" and f1(S['pct'])=="37.2" and f1(S['hrs'])=="22.4"
    return f"""# Chapter 18: Designing a Pilot: Baseline, Measures and Stop Rules

Chapter 10 told you to measure the pilot against a baseline. This chapter shows how, with a worked set of numbers. A pilot is a small, time-limited trial of one process with a written plan for how you will decide. The purpose is not to prove the tool works. It is to find out, with your own records, whether it works for you, at what cost and with what risk, and to give you a clear point at which to stop.

## Write the pilot plan first

Put these items on one page before the pilot begins.

{tbl(["Item","What to write"],[
 ("Process and boundary","One process, the channels and shifts it covers, and what is out of bounds"),
 ("People","Owner, user, checker (Chapter 8), and who may stop the pilot"),
 ("Check level","Level 2 at the start (Chapter 11)"),
 ("Baseline method","How the current time and errors will be measured, and over how many cases"),
 ("Measures","Time per case, corrections per 100 cases, errors that reach a customer, disputes, rupee cost per month"),
 ("Length","Dates or a number of cases; enough to see ordinary and busy days"),
 ("Stop rules","What will stop the pilot at once, and what will end it at review"),
 ("Decision","Keep, change or stop, decided by the owner on the review day, in writing")],["l","l"])}
## Measure the baseline honestly

You cannot show improvement without knowing where you started. Before the pilot, time the current method on a fixed number of ordinary cases, say 15 to 20, and write the times down. Do not time only easy cases. Note what the person counted as start and finish, for example from opening the enquiry to pressing send on the finished quote. Use the same start and finish during the pilot, or the comparison means nothing.

## Run the pilot and record each case

For each pilot case record the time (including the checker's time, because a draft that must be heavily corrected is not saved time), the number of corrections and whether any error reached the customer. A correction is any change the checker made to the tool's output other than a matter of style; define it before you start.

## Worked numbers

The data below are invented: the minutes taken for 15 quotes by the current method, then for 15 quotes in the pilot, with the checker's time included.

- Baseline minutes per quote: {base}
- Pilot minutes per quote: {pil}
- Corrections per pilot quote: {cor}

{mt}
The mean time fell from {f1(S['bmean'])} to {f1(S['pmean'])} minutes, a fall of {f1(S['saved'])} minutes per quote or {f1(S['pct'])}%. The means are computed from the totals, 226 minutes over 15 quotes for the baseline and 142 minutes over 15 for the pilot. If the business handles {pdta.VOL} quotes a month, a saving of {f1(S['saved'])} minutes is {f1(S['hrs'])} hours a month. The corrections show where the tool needs work: nine corrections across 15 quotes is {f1(S['corr100'])} per 100, and one of the nine, a wrong quantity, would have reached the customer if the checker had not caught it. That is a reason to keep Level 2 checking, not a reason to celebrate the time saved.

## What the numbers do not show

Be honest about the limits.

- **Small samples vary.** Fifteen quotes is a small sample. The baseline and pilot ranges overlap, and another fifteen quotes would give different means. Treat a gain as an indication, and repeat the measure in the next four weeks.
- **Cases may not match.** If the pilot quotes were simpler than the baseline ones, the gain may be partly the mix. Tag cases by type and compare like with like.
- **People learn.** The early pilot cases take longer as people learn, and later ones may be faster. Note which week each case came from.
- **People behave differently when measured.** Staff who know they are timed may work faster or more carefully for a while.
- **Time saved is only value if it is used.** An hour saved is worth something only if it is spent on paid work, on follow-ups, or on reducing overtime (Chapter 19).

## Stop rules

Write them before the pilot. The examples below are for you to adapt.

{tbl(["Rule","Action"],[
 ("An error reaches a customer with a wrong price, quantity or promise","Stop the pilot step that produced it, correct with the customer, find the cause, restart only after a fix is tested"),
 ("Personal or confidential data is pasted into a tool that was not approved for it (Chapter 20)","Stop, follow the incident one-pager"),
 ("The checker's time per case is not lower than the old method after the learning period you set","Change the prompt or the process, or stop"),
 ("Corrections per 100 cases are not falling after the weeks you set","Review the prompt and phrase bank; stop if no change"),
 ("Staff report the tool makes the work slower or less safe","Hear them first; change or stop")],["l","l"])}
## The review and the decision

On the review day, put the baseline and pilot numbers on one page, with the type mix, the weeks and the costs (Chapter 19). Read the stop-rule log. Then write a decision: keep, change or stop, with three reasons. If the numbers are close, extend the pilot by a stated number of cases rather than guess.

**Prompt (untested in this environment):**

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
From the two lists of minutes below (baseline, pilot) compute for each: count, total, mean (to one decimal), median, minimum and maximum. Then compute the difference in the means and as a percentage of the baseline mean. Show the arithmetic. Do not draw conclusions or recommend a decision. Baseline: [paste] Pilot: [paste]
Mark any statement you cannot match to the input above as NOT IN INPUT.
```

## Worked example: a fictional packaging shop's pilot review

*A fictional packaging shop ("Sample Packaging", an invented name) ran its quote pilot for four weeks. On the review day the owner found that the average time had fallen, but that the quotes for custom sizes took as long as before while standard-size quotes were much quicker. The owner decided to keep the pilot for standard sizes, keep custom quotes with a person, and revisit custom quotes after a better rate card for custom work was written. The decision was written on one page with the baseline sheet attached.*

The example is fictional and describes a method, not a result.

## Checklist

- [ ] The pilot plan is on one page before the pilot starts.
- [ ] The baseline is timed on ordinary cases with the same start and finish as the pilot.
- [ ] Checker time is included in pilot time.
- [ ] Stop rules are written first, and the log is read at review.
- [ ] The decision is written, with reasons, by the owner.

## Common mistakes

- **Measuring the baseline from memory.**
- **Counting time saved without counting the checker's time.**
- **Declaring success from a handful of easy cases.**
"""

def ch19():
    tool_month = D("1445.50")
    setup_h, setup_rate = 6, D(400); train_n, train_h, train_rate = 5, 3, D(150); reader = D("1500")
    setup = setup_h*setup_rate; train = train_n*train_h*train_rate; one = setup+train+reader
    amort = q2(one/12)
    hours = S['hrs']; value_rate = D(150)
    benefit = q2(hours*value_rate)
    net = benefit - tool_month - amort
    payback = one/(benefit - tool_month)
    half_benefit = q2(hours/2*value_rate); half_net = half_benefit - tool_month - amort
    be_hours = (tool_month + amort)/value_rate
    be_min = be_hours*60/pdta.VOL
    assert (setup,train,one,amort,benefit,net)==(D(2400),D(2250),D(6150),D("512.50"),D("3360.00"),D("1402.00")), (setup,train,one,amort,benefit,net)
    assert half_net == D("-278.00") and f"{payback:.2f}"=="3.21" and f"{be_hours:.2f}"=="13.05" and f"{be_min:.2f}"=="3.26"
    t = tbl(["Line","Basis (all invented)","Rs"],[
      ("Tool, per month with tax and extra units","Worksheet result in Appendix A",inr(tool_month)),
      ("Owner set-up time","6 hours at Rs 400 an hour",inr(setup)),
      ("Staff training time","5 people, 3 hours each, at Rs 150 an hour",inr(train)),
      ("Language reader's review of the phrase bank","One-off fee, invented",inr(reader)),
      ("**One-off costs**","",f"**{inr(one)}**"),
      ("One-off costs spread over 12 months","6,150.00 divided by 12",inr(amort)),
      ("**Monthly cost**","1,445.50 plus 512.50",f"**{inr(tool_month+amort)}**")],["l","l","r"])
    t2 = tbl(["Case","Hours saved a month","Value at Rs 150 an hour","Monthly cost","Net per month"],[
      ("Base case (Chapter 18 numbers)",f1(hours),inr(benefit),inr(tool_month+amort),inr(net)),
      ("Half the volume",f1(hours/2),inr(half_benefit),inr(tool_month+amort),inr(half_net)),
      ("Break-even",f"{be_hours:.2f}",inr(tool_month+amort),inr(tool_month+amort),"0.00")],["l","r","r","r","r"])
    return f"""# Chapter 19: The Rupee Cost and Benefit Worksheet

A tool is worth buying when the benefit it brings, in rupees you can see, is more than its full cost. That sounds obvious. The difficulty is that costs are scattered (the subscription, the tax, the usage charges, your own time, training, the checking) and benefits are soft (hours saved, fewer disputes, steadier cash). This chapter gives a worksheet that puts them on one page, with worked numbers, and shows how sensitive the answer is. It does not replace the cost worksheet in your package, which handles the monthly tool cost with tax and extra units; it uses that worksheet's result as one line.

All amounts in this chapter are invented examples, including the hourly values. Use your own. Tax is shown only as the worksheet in Appendix A computes it with an example percentage; confirm the treatment of tax on your invoices with your accountant.

## Step by step

**When:** after a pilot has produced time data (Chapter 18), and again at each renewal.

**Steps:**

1. Take the monthly tool cost from the cost worksheet: subscription plus extra units, with tax as on the vendor's invoice.
2. List one-off costs: your set-up time, staff training time, any paid help (for example a language reader), and any equipment. Value time at a rate you can defend, for instance what the person costs the business per hour. Write the rate down.
3. Spread the one-off costs over twelve months, or over the period you expect to use the tool, and add the result to the monthly cost.
4. Take the benefit from your pilot: hours saved a month. Multiply by the value of an hour. Count it only if you can say what the hour is used for.
5. Subtract the monthly cost from the monthly benefit. Compute the payback: one-off costs divided by the monthly benefit less the monthly tool cost.
6. Test it: halve the volume, double the usage charges, add an hour a week of checking. See where the answer turns negative.

**Check:** every figure has a source, an author and a date, and the test in step 6 is recorded next to the answer.

## The cost side, computed

{t}
The one-off costs add to Rs {inr(one)}; spread over 12 months that is Rs {inr(amort)} a month, so the full monthly cost is Rs {inr(tool_month+amort)}.

## The benefit side and the answer

The pilot in Chapter 18 saved {f1(S['saved'])} minutes a quote on {pdta.VOL} quotes a month, which is {f1(hours)} hours a month. At the invented Rs {inr(value_rate,0)} an hour, that is Rs {inr(benefit)} a month. The net is {inr(benefit)} less {inr(tool_month+amort)}, which is Rs {inr(net)} a month. The one-off costs of Rs {inr(one)} are repaid in {payback:.2f} months out of the benefit after the tool cost, so a little over three months.

## Test the answer

{t2}
At half the volume the net turns negative: a loss of Rs {inr(-half_net)} a month, with the tool cost held at the same figure for simplicity. The break-even is {be_hours:.2f} hours a month, which at {pdta.VOL} quotes a month needs about {be_min:.2f} minutes saved on each quote. The pilot saved {f1(S['saved'])}, so there is a margin, but not a large one, and the answer depends on volume. A business with a quiet season should work out the answer for the quiet month too.

## Benefits and costs the worksheet cannot count

- Fewer disputes, steadier cash, calmer staff and faster answers to customers are real but hard to put in rupees. List them beside the numbers and do not fold them into the total.
- The cost of an error that is not caught is not in the worksheet. If a wrong quote could cost more than the monthly saving, the check step is the real cost; keep it.
- A tool that is cheap now may become dearer at renewal. Re-run the worksheet then.
- The value of an hour matters. If the person's time saved cannot be used for anything, the benefit in rupees is zero, whatever the arithmetic says. Say so in the file.

**Prompt (untested in this environment):**

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Using only the figures below, compute: one-off total, one-off cost per month over 12 months, monthly cost, monthly benefit (hours saved times value per hour), net per month, and payback months (one-off total divided by monthly benefit minus monthly tool cost). Show every step of the arithmetic and round money to two decimals. Do not add any figure I have not given. Figures: [paste]
Mark any statement you cannot match to the input above as NOT IN INPUT.
```

## Worked example: a fictional diagnostic-lab front desk

*A fictional small diagnostic lab ("Sample Diagnostics", an invented name) priced a tool for drafting appointment confirmations. The owner's worksheet gave a small positive net in the base case and a negative net when the expected number of appointments fell by a third in the monsoon months. Rather than reject the tool, the owner took a plan that could be cancelled at the end of any month, and wrote a note to re-run the worksheet each quarter with the real counts.*

The example is fictional and describes a method, not a result.

## Checklist

- [ ] The monthly tool cost comes from the worksheet, with tax as invoiced.
- [ ] One-off costs, including my own time, are listed and spread over a stated period.
- [ ] Benefits count only hours that will be used.
- [ ] The answer is tested at lower volume and higher charges.
- [ ] The worksheet is re-run at each renewal.

## Common mistakes

- **Counting saved hours that are never used.**
- **Leaving out the checking time and the set-up time.**
- **Quoting a single net figure without testing it.**
"""

def ch20():
    nopaste = tbl(["Category","Examples","Safer way"],[
     ("Passwords, PINs and one-time codes","Bank, UPI, email, tool logins, codes received by message","Never paste or share; no exception"),
     ("Account and card details","Account numbers, card numbers, UPI handles, cheque images","Remove or mask; use a placeholder such as [ACCOUNT]"),
     ("Identity documents","Scans or photos, identity numbers","Do not upload; ask your lawyer before any use"),
     ("Customer lists and phone numbers","Exports of customers, addresses, order histories","Use a few rows with invented names; keep the real list in your own system"),
     ("Staff records","Salary, attendance, medical, disciplinary matters","Keep with the owner; do not paste"),
     ("Health and similar sensitive details","Medical notes, test results","Do not paste; take advice first"),
     ("Confidential commercial terms","Supplier contracts, tenders, price agreements","Summarise without the numbers, or use invented ones"),
     ("Another person's private messages","Screenshots of a customer's family or personal chat","Do not share; quote only what the business needs")],["l","l","l"])
    scen = tbl(["What happened","First 30 minutes","Record"],[
     ("A quote with a wrong price was sent to a customer","Stop further sends from that template; message the customer to correct in writing; hold the order if needed","Incident log: what, who, when, correction sent"),
     ("A staff member pasted a customer list into a tool not approved for it","Stop use; close the session; note what was pasted and where; tell the owner; do not paste more","Incident log; ask your lawyer what the tool's terms and the law require"),
     ("A one-time code was read out to a caller","Contact the bank at once on the number printed on your card or statement; change passwords; tell the owner","Incident log; bank reference number"),
     ("A phone with the business chats was lost","Use the account's remote sign-out; change passwords; tell the owner; list which chats were on the phone","Incident log; list of contacts affected"),
     ("A customer says a message was sent to the wrong person","Check the chat; ask the sender to delete if possible; apologise in writing; find out how it happened","Incident log; the cause and the fix")],["l","l","l"])
    log = tbl(["No.","Found (date, time, by whom)","What happened, and what data was involved","Action taken, and advice taken (who)","Fix and date closed"],[("1","","","",""),("2","","","","")],["l"]*5)
    return f"""# Chapter 20: Safe-Use Rules and an Incident One-Pager

Chapter 7 explained your duties as a business that handles personal data and set out practical steps. This chapter turns them into rules a shift worker can follow at the counter, and a one-page plan for the day something goes wrong. It does not restate the Act or the Rules. It does not say what notices you owe, to whom or by when after a data breach. Those depend on your facts, and the answer is for your lawyer. What this chapter provides is the discipline: know what must never go into a tool, redact before you paste, record what happened, and tell the owner at once.

## The three-light rule

Sort what staff handle into three groups and write the groups on a card by the phone or the counter.

- **Green.** Information that is already public or about your products and prices: your rate card, product descriptions, your own opening hours. Safe to put into an approved tool.
- **Amber.** Information about customers, suppliers or staff that could identify someone: names with order details, phone numbers, delivery addresses. Allowed in an approved tool only after redaction, or when the owner has checked the tool's terms for your plan and approved it in writing.
- **Red.** Anything in the table below. Never goes into a chat tool, whatever the plan.

{nopaste}
## Redact before you paste

Redaction means replacing identifying details with placeholders before the text leaves your control, so the tool gets the structure and none of the identity. Keep a private key (a small sheet in your own system) that maps placeholders back to real values; never put that key into a tool.

**Original (invented):** "Ravi Kulkarni, phone 98xxxxxx01, wants 40 cartons delivered to 12 Market Lane by Friday; he paid Rs 5,000 advance by UPI, reference 4411."

**Redacted for the tool:** "[CUSTOMER 1], phone [PHONE 1], wants 40 cartons delivered to [ADDRESS 1] by [DATE 1]; paid Rs [ADVANCE] advance by UPI, reference [REF 1]."

Ask the tool to draft with the placeholders, and then replace them yourself. Check that you did not leave a name in a signature, a file name or an image. Photos of documents contain more than the line you meant to share.

**Prompt (untested in this environment):**

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Draft a short reply to this message in [language]. Keep every placeholder in square brackets exactly as written; do not invent names, numbers or dates to replace them. Message: [redacted text] Facts available: [redacted facts]
Mark any statement you cannot match to the input above as NOT IN INPUT.
```

## Settings and accounts

Before any real data goes into a tool, read the tool's terms and settings for your plan on that day, and record what you find, with the date: what the vendor says about keeping content, using it to improve its models and deleting it. Use a business account with a second login step, not a personal one shared with family. Give each person their own login. Remove access on the day a person leaves. Do not rely on a setting someone else says is off; check it yourself.

## The incident one-pager

An incident is anything that exposes or might expose personal or confidential data, or sends a wrong message or payment. The aim in the first hour is to stop the spread and record the facts, not to find blame.

1. **Stop.** Stop the activity that is causing it. Close the session, pause the template, remove the access.
2. **Tell.** Tell the owner at once, by phone. Do not wait for the end of the shift.
3. **Record.** Write what happened, when you found it, who was involved, what data was involved and what you did. Use the log below. Do not delete evidence.
4. **Contain.** Change passwords, sign out of sessions, ask a recipient to delete a message where that is reasonable.
5. **Advise.** The owner asks the lawyer or other professional what duties arise and what must be told to whom, and writes down the advice and the date. Do not guess a deadline from a book or a chat tool.
6. **Fix and learn.** Fix the cause, change the rule or the card, and tell the team what changed.

{log}
## Five incidents, and the first half hour

{scen}
## Practice the plan

Once a quarter, hold a ten-minute drill. Read out one scenario from the table. Ask each person what they would do first and whom they would tell. Note where the answers differ, correct the card, and record the drill. A plan that nobody has rehearsed is a plan on paper.

## Worked example: a fictional repair shop's near miss

*A fictional mobile repair shop ("Sample Repairs", an invented name) used an AI tool to tidy customer messages. One evening an assistant pasted a full chat export, with customers' phone numbers, into a free tool to summarise it. He realised his mistake at once and told the owner. The owner opened the log, noted what had been pasted and into which tool, asked the shop's lawyer what the tool's terms and the law required, and wrote the advice in the log. The shop added a rule that exports are never pasted, a redaction card by the counter, and a monthly ten-minute drill. The log recorded the cause as a rushed shift without a card, and the fix as the card.*

The example is fictional and describes a method, not a legal conclusion.

## Checklist

- [ ] The three-light card is displayed where staff work.
- [ ] Staff know the red list and where the redaction key is kept.
- [ ] Tool terms and settings for our plan are read and dated.
- [ ] Each person has their own login; leavers lose access the same day.
- [ ] The incident one-pager is printed, and the owner's phone number is on it.
- [ ] A drill is held each quarter and recorded.

## Common mistakes

- **Pasting a whole chat export "just to summarise".**
- **Waiting for the end of the shift to tell the owner.**
- **Guessing the legal deadline from a book or a chat tool.**
"""

def ch21():
    plan = tbl(["Week","Focus","What the trainee does","Who checks"],[
     ("1","Safety and one task","Learns the three-light card; does one task with the trainer beside them; practises redaction on invented text","Trainer, same day"),
     ("2","One task, own pace","Does the task alone on invented cases, then on real low-risk cases; every output is checked","Checker, every output"),
     ("3","Check step","Learns to check a draft against the source; finds planted errors in invented drafts","Trainer scores"),
     ("4","Handover and escalation","Writes a handover note; practises the escalation call; competency check","Owner signs off")],["l","l","l","l"])
    tasks = ["Redact a message","Draft a reply from the card","Check a draft against the source","Record the order","Escalate an exception"]
    results = {"Trainee 1":[3,3,3,3,2],"Trainee 2":[2,2,1,3,3],"Trainee 3":[3,3,0,3,3]}
    thresh = 12
    rows=[]
    for k,v in results.items():
        t=sum(v); ok = t>=thresh and v[2]>0
        rows.append((k,*v,t,"Pass" if ok else "Not yet"))
    assert [r[-2] for r in rows]==[14,11,12] and [r[-1] for r in rows]==["Pass","Not yet","Not yet"]
    comp = tbl(["Trainee (invented)","T1","T2","T3","T4","T5","Total (max 15)","Result"],rows,["l","c","c","c","c","c","r","l"])
    cost = 5*4*D(150)
    assert cost == D(3000)
    ho = tbl(["Handover item","Entry (invented example)"],[
     ("Date and shift","Evening shift to morning shift"),
     ("Tool-assisted work done","14 customer replies drafted and checked; 3 reminders drafted"),
     ("Pending, with owner","2 quotes drafted, not yet checked: first thing, checker"),
     ("Outputs needing a check","Reply to order ref 218: price differs from card; held"),
     ("Exceptions raised to owner","One request for a price not on the card, raised, awaiting answer"),
     ("Incidents or near misses","None"),
     ("Signed out by / signed in by","Evening lead / morning lead")],["l","l"])
    return f"""# Chapter 21: A Staff Training Plan and Shift Handover Notes

Chapter 8 argued that a tool introduced without the people who use it fails. This chapter gives a plan you can run: a four-week training schedule, a competency check with a worked scoring example, role cards, and a handover note filled in for a made-up shift. It is written for owners of small teams where one person trains the rest, and where people read different languages best.

## A four-week plan

Train for one task, not for "AI". Each person learns the same task end to end before any second task is added.

{plan}
Hold sessions in the language the trainee reads best (Chapter 13). Use the real forms and the real order sheet, with invented customers until the trainee is ready. Keep each session short, about half an hour, and finish with the trainee doing the step, not watching it.

## The competency check

At the end of week four, ask each trainee to do five tasks on invented cases while the owner watches. Score each task from 0 to 3: 0 not done or unsafe, 1 done with help on every step, 2 done with one prompt, 3 done alone and correctly. Decide the pass mark before the check. The rule here is a total of at least {thresh} out of 15 and a score above zero on the check step. Write it before you see the results.

The five tasks are T1 redact a message, T2 draft a reply from the card, T3 check a draft against the source, T4 record the order, T5 escalate an exception.

{comp}
Trainee 1 passes with 14. Trainee 2 scores 11, which is below the pass mark, and needs more practice on the check step and on reading drafts. Trainee 3 reaches 12, which meets the total, but scored 0 on checking a draft against the source, so the rule says not yet: a person who cannot check must not work unsupervised on customer messages, whatever the total. Both trainees repeat the check after more practice, and the owner notes what changed in the training for the next group.

## Role cards

Give each role a half-page card, with pictures or short phrases where that helps.

{tbl(["Role","Does","Must not"],[
 ("Owner of the process","Sets the rule and the rate card; decides exceptions; reviews the log weekly","Skip the review, or approve an exception by chat without recording it"),
 ("User","Operates the tool on approved tasks; redacts; records the order","Send anything unchecked to a customer; paste red-list data"),
 ("Checker","Compares every output with the source before it is used; logs corrections","Check from memory; approve a draft they did not read"),
 ("Shift lead","Reads the handover; assigns pending work; tells the owner of incidents","Assume a draft left by the last shift was checked")],["l","l","l"])}
## The shift handover note

When work spans shifts, the next person must not guess what happened. A handover note is a short form, filled at the end of each shift and signed by both people. An invented example for a two-shift workshop:

{ho}
A tool may help to tidy a handover into the form; the person fills facts from the order sheet, not from memory, and the incoming lead reads the note aloud against the pending list before signing.

**Prompt (untested in this environment):**

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Turn the shift notes below into a handover form with exactly these headings: tool-assisted work done; pending with owner; outputs needing a check; exceptions raised to owner; incidents or near misses. Use only the notes. If a heading has nothing under it, write NONE. Do not add items. Keep each line under 20 words, in [language].
Mark any statement you cannot match to the input above as NOT IN INPUT.
Notes: [paste]
```

## The cost of training

Training takes time, and the time has a cost, which belongs in the worksheet (Chapter 19). In this plan, five people attending four half-hour sessions is 5 x 2 = 10 hours of attendance; a trainer's time is extra. If each person's time is valued at the invented Rs 150 an hour and each person spends four hours in all, including practice, the training time is 5 x 4 x 150 = Rs {inr(cost)}. Count it, and do not hide it.

## Keep the training alive

Ask every user, every two weeks, what slowed them down or what the tool got wrong, and change the card. Rotate the checker role among trained people so that one person's absence does not stop the work. When a new person joins, use the same four weeks.

## Worked example: a fictional bakery with two languages

*A fictional bakery ("Sample Bakes", an invented name) trained its counter staff on order-taking replies in the language each person reads best. The owner found that two of the five staff were more comfortable with a card of short phrases and pictures than with prose. She redrew the cards, kept the check step in the same place on both, and had the shift lead read the handover aloud at the change of shift. At the four-week check, she recorded the scores in the table, repeated the check for the one person who scored zero on the check step, and kept the card changes in a dated list.*

The example is fictional and describes a method, not a result.

## Checklist

- [ ] One task is trained at a time, in the trainee's best language, on invented cases first.
- [ ] The competency pass mark, with a rule on the check step, is written before the check.
- [ ] Each role has a card; checkers rotate.
- [ ] Every shift change has a signed handover note, read aloud against the pending list.
- [ ] Training time is costed in the worksheet.

## Common mistakes

- **Training on several tasks at once.**
- **Passing someone on the total although they cannot check.**
- **Assuming the next shift knows what the last shift left.**
"""
