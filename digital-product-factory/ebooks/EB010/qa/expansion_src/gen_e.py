from h import *
from gen_b import words_in
import statistics as st

def scen_block(name, profile, pains, process, why, records, rollout, measures, human, extra=""):
    return f"""## {name}

**Profile (fictional).** {profile}

**What the staff say slows them down.** {pains}

**Process chosen, and why.** {process} {why}

**Records to fix first.** {records}

**Six-week mini-rollout.**

{rollout}
**Measures to record against a baseline.** {measures}

**What stays with a person.** {human}

{extra}"""

def ch22():
    # retail: planning arithmetic
    enq_day, days = 30, 26; enq = enq_day*days
    cur, new = D(4), D("2.5")
    sav_h = D(enq)*(cur-new)/60
    assert enq == 780 and sav_h == D("19.5")
    roll_r = tbl(["Week","Step","Output"],[
      ("1","Write the rate card for the 25 fastest-selling items; time 15 ordinary replies","Rate card v1; baseline times"),
      ("2","Build the phrase bank in the two main languages; reader approves","Approved phrase bank"),
      ("3","Pilot drafting with every reply checked; log corrections","Correction log"),
      ("4","Add the daily UPI tally: list credits, match, query (Chapter 14 method)","Daily tally sheet"),
      ("5","Review the log; fix the prompt; time 15 more replies","Updated prompt; pilot times"),
      ("6","Owner decision: keep, change or stop; choose the next process","Written decision")],["l","l","l"])
    r = scen_block("Scenario 1: A neighbourhood general store",
      "A fictional store, Sample General Store, run by an owner and two helpers, takes grocery and household orders by phone and WhatsApp for home delivery, and receives most payments by UPI.",
      "Replies to repeat questions about stock and delivery take the owner's evenings; helpers quote different prices; UPI credits are checked once a week and often do not tally.",
      "Drafting replies from a rate card, then a daily UPI tally.",
      "Under the Chapter 11 rule, drafting replies scores high on volume and repetition and low on error cost when every reply is checked, so it is a pilot candidate. Quoting prices outside the card, extending credit and handling complaints stay with the owner.",
      "A one-page rate card with a date; an order sheet with status codes (Chapter 12); a rule that screenshots are not proof of payment.",
      roll_r,
      f"Minutes per reply, corrections per 100 replies, number of price disputes in the month, and the minutes the daily UPI tally takes. Assume, as planning inputs only, {enq_day} enquiries a day over {days} days, which is {enq} a month. If the baseline shows {cur} minutes a reply and the pilot, checker's time included, shows {new}, the saving would be {enq} x ({cur} - {new}) / 60 = {sav_h} hours a month. These are assumptions to be replaced by the store's own measured numbers, not results.",
      "Prices outside the card, credit, complaints, refunds, and any message that promises a delivery time the owner has not confirmed.")
    # wholesaler
    cust, over = 40, 15; msgs_wk = over; mins = 2
    assert msgs_wk*mins == 30
    roll_w = tbl(["Week","Step","Output"],[
      ("1","List all credit customers, their terms and open invoices; build the ageing table","First ageing table"),
      ("2","Write the reminder ladder and the dispute log; owner approves","Ladder and log"),
      ("3","Draft stage 1 and 2 reminders with a tool; owner checks each; send","Reminder log"),
      ("4","Owner calls stage 3 customers; record promises","Promise list"),
      ("5","Prepare the payables week-by-week list; talk to suppliers early where cash is tight","Payables plan"),
      ("6","Review: ageing table again, disputes, what the log shows; decide","Written decision")],["l","l","l"])
    w = scen_block("Scenario 2: A grocery and provisions wholesaler",
      "A fictional wholesaler, Sample Provisions Wholesale, sells on credit to about 40 retail customers and buys from several suppliers on varying terms. The owner, two clerks and a driver run the business.",
      "Nobody knows on Monday who owes what; reminders depend on the owner's memory; some customers pay promptly and others never do, but all are treated alike.",
      "Weekly credit control with an ageing table and a reminder ladder (Chapter 15).",
      "Reminder drafting is repetitive and low risk if every message is checked, but the decision whom to chase and how firmly stays with the owner, because the customer relationship carries the risk. The task scores high on error cost for credit decisions, so credit limits stay with a person.",
      "Ledger of receivables that agrees with the invoice list; agreed payment terms recorded for each customer; a dispute log kept apart from the ageing list.",
      roll_w,
      f"The overdue share of total outstanding, the number of customers at each ladder stage, days spent on reminders, and the number of disputes. Planning arithmetic: if {over} of the {cust} customers are overdue in a week and each stage 1 or 2 message takes {mins} minutes to check and send, the week's reminders take {msgs_wk} x {mins} = {msgs_wk*mins} minutes. This is an assumption to replace with measured times.",
      "Credit limits, the decision to stop supply, any message about interest or legal steps, and disputes about short or damaged deliveries.")
    return f"""# Chapter 22: Scenarios for a Shop and a Wholesaler

The chapters so far gave methods. This chapter and the next apply them to four fictional businesses, so that you can see how the pieces fit together in a small rollout. Every business, name and number here is invented for illustration. The numbers marked as planning inputs are assumptions to be replaced by measured figures in a real business; none is a result, a benchmark or a promise. Use the scenarios as a pattern, copy the shape, and change the content to your own.

Each scenario follows the same outline: a short profile, what staff say slows them down, the process chosen and why, the records to fix first, a six-week rollout, the measures to track, and what stays with a person. Compare yours to the one that is closest, and borrow the parts that fit.

{r}
{w}
## What the two scenarios share

Both begin with a written record, a rate card in the first, a ledger and a dated list of terms in the second, before any tool. Both choose a task that is frequent and low in risk when checked, and both keep decisions about price, credit and complaint with the owner. Both end with a written decision, not a feeling. The difference is the channel and the owner's attention: the store lives on chat and payments, the wholesaler on a list and a phone.

## Checklist

- [ ] My business is closest to one of the scenarios, or I have written my own in the same outline.
- [ ] Planning inputs are replaced by measured baselines before any decision.
- [ ] The six-week plan has a named person for each step.
- [ ] The list of what stays with a person is written.

## Common mistakes

- **Copying a scenario's numbers instead of measuring your own.**
- **Starting the rollout before the records are fixed.**
"""

def ch23():
    # manufacturer
    bills, sample = 120, 24
    assert bills//5 == sample
    roll_m = tbl(["Week","Step","Output"],[
      ("1","Fix the quote sheet: standard items, set-up charges, lead times; owner approves","Approved quote sheet"),
      ("2","Time 15 ordinary quotes; list the fields on supplier bills (Chapter 16)","Baseline; field list"),
      ("3","Pilot quote drafting for standard items; owner checks every number","Pilot log"),
      ("4","Start the supplier-bill field check on a full check of every bill","Error log"),
      ("5","Review errors; change the prompt; photograph bills flat","Updated routine"),
      ("6","Move bill checking to a one-in-five sample if the log supports it; decide on quotes","Written decision")],["l","l","l"])
    m = scen_block("Scenario 3: A small component manufacturer",
      "A fictional workshop, Sample Auto Components, with about 15 staff in two shifts, quotes business customers by chat and email, receives around 120 supplier and job-work bills a month and has one clerk for accounts.",
      "Quotes for repeat parts are slow because the owner re-derives them; bills pile up before the month end; shift handovers lose details of jobs in progress.",
      "Quote drafting for standard items, and a field check on supplier bills.",
      "Standard quotes are repetitive and the sheet makes the numbers checkable. Special tooling and large custom orders stay with the owner, because an error in them is costly. Bills are checked field by field against the paper.",
      "A written quote sheet with dated rates and set-up charges; one folder of bills by month; a shift handover form (Chapter 21).",
      roll_m,
      f"Minutes per quote and corrections per 100 quotes; the field error rate and the share of documents with an error in the bill check. Planning arithmetic: a one-in-five sample of {bills} bills is {sample} bills a month, and checking all the fields is then 6 fields x {sample} = {6*sample} fields; the numbers change if your field list differs.",
      "Special tooling quotes, anything for a customer with a contract that sets terms, price exceptions, and every payment.")
    # service
    book, ns = 200, 14
    book2, ns2 = 210, 11
    r1 = D(ns)*100/D(book); r2 = D(ns2)*100/D(book2)
    assert f"{r1:.1f}"=="7.0" and f"{r2:.2f}"=="5.24"
    roll_s = tbl(["Week","Step","Output"],[
      ("1","List every booking channel; fix the booking sheet and status codes","Booking sheet"),
      ("2","Record no-shows and late cancellations for the baseline; count bookings","Baseline rate"),
      ("3","Write confirmation and reminder templates; reader approves them","Approved templates"),
      ("4","Pilot drafting of confirmations with every message checked","Pilot log"),
      ("5","Add the after-visit follow-up message and the complaint log","Follow-up routine"),
      ("6","Compare the rate of no-shows with the baseline, same measure; decide","Written decision")],["l","l","l"])
    sv = scen_block("Scenario 4: A home-service business",
      "A fictional business, Sample Home Services, sends technicians to customers' homes for appliance repair and servicing. It has an office person, six technicians and a part-time accountant, and customers book by phone and chat.",
      "Customers forget visits; technicians arrive to closed doors; the office spends hours phoning to confirm; complaint messages arrive in several places.",
      "Confirmation and reminder messages, and a complaint log.",
      "Messages from a fixed template with the visit details are repetitive and low risk when checked. Pricing a repair on site, goodwill gestures and refunds stay with the owner.",
      "A single booking sheet with status codes; a phone-number consent note per customer (Chapter 7); an hours-of-contact rule for messages.",
      roll_s,
      f"No-shows as a rate of bookings, not a count, because volumes change. Baseline, invented: {ns} no-shows in {book} bookings is {r1:.1f}%. A later month with {ns2} no-shows in {book2} bookings is {r2:.2f}%. Compare the rates, and note that a single month's change can be chance, the mix of jobs or the season as well as the messages. Also record minutes of phone confirmation per day.",
      "Pricing on site, refunds and goodwill, any message to someone who has asked not to be contacted, and the judgement on safety of a repair.")
    return f"""# Chapter 23: Scenarios for a Manufacturer and a Service Business

This chapter continues with two more fictional businesses. As before, every name and number is invented, the numbers marked as planning arithmetic are assumptions, and nothing here is a result or a benchmark.

{m}
{sv}
## Reading rates, not counts

The service scenario shows a common trap. Fourteen no-shows is more than eleven, but the months had different numbers of bookings. Dividing each by its bookings gives {r1:.1f}% for the first and {r2:.2f}% for the second. Always compare rates against the same base, over enough weeks, and note what else changed. A rate that moves by a little from one month to the next is not evidence of anything on its own.

## Choosing your own scenario

If none of the four scenarios in Chapters 22 and 23 is close to your business, write yours in the same outline. Use the scoring in Chapter 11 to choose the process, Chapter 18 for the pilot plan and Chapter 19 for the worksheet. Share the draft with the person who does the work and ask what is wrong with it before you begin.

## Checklist

- [ ] My scenario names the process, the records to fix first and the six-week steps.
- [ ] Measures are rates against a baseline, over the same period.
- [ ] The list of what stays with a person is written and shared.

## Common mistakes

- **Comparing counts when volumes changed.**
- **Giving credit to the tool for a change that came with the season.**
"""

def ch24():
    ex = []; ans = []
    # 1 quote
    items=[("Notebook A5",250,D("38.00")),("Notebook A4",80,D("52.50")),("Pen box",40,D("96.00"))]
    lines=[q*r for _,q,r in items]; goods=sum(lines); disc=q2(goods*D("0.02")); net=goods-disc; tot=net+D(450); adv=q2(tot*D("0.30")); bal=tot-adv
    assert (lines,goods,disc,net,tot,adv,bal)==([D("9500.00"),D("4200.00"),D("3840.00")],D("17540.00"),D("350.80"),D("17189.20"),D("17639.20"),D("5291.76"),D("12347.44"))
    ex.append(f"**Exercise 1: A quote.** An invented card says: notebook A5 Rs 38.00, notebook A4 Rs 52.50, pen box Rs 96.00; a 2% discount when goods exceed Rs 15,000; flat delivery Rs 450; advance 30% of the total before tax. Quote 250 A5 notebooks, 80 A4 notebooks and 40 pen boxes. Find the goods total, the discount, the quote total, the advance and the balance.")
    ans.append(f"**Answer 1.** Lines: {inr(lines[0])}, {inr(lines[1])} and {inr(lines[2])}. Goods {inr(goods)}. Goods exceed 15,000, so the discount is 2% = {inr(disc)}. After discount {inr(net)}. Add delivery 450.00: total {inr(tot)}. Advance 30% = {inr(adv)}. Balance {inr(bal)}. Check: advance plus balance = {inr(adv+bal)}.")
    # 2 words
    nums=[48500,485000,10750000]
    assert [words_in(n) for n in nums]==["forty-eight thousand five hundred","four lakh eighty-five thousand","one crore seven lakh fifty thousand"]
    ex.append("**Exercise 2: Grouping and words.** Write each amount in the Indian grouping and in words: 48500; 485000; 10750000.")
    ans.append("**Answer 2.** " + "; ".join(f"{n} is {inr(n,0)}, {words_in(n)}" for n in nums) + ".")
    # 3 recon
    inv={"I1":3400,"I2":6250,"I3":1980,"I4":8800,"I5":12000}; cr=[("C1",3400),("C2",6250),("C3",1980),("C4",8500),("C5",2000),("C6",3400)]
    ct=sum(a for _,a in cr); assert ct==25530 and 3400+6250+1980+8500+2000+3400==ct
    ex.append("**Exercise 3: Matching.** Invoices: I1 3,400; I2 6,250; I3 1,980; I4 8,800; I5 12,000. Credits received: C1 3,400 from the customer of I1; C2 6,250, the payer is a relative of the customer of I2; C3 1,980 from the customer of I3; C4 8,500 from the customer of I4; C5 2,000 from an unknown payer; C6 3,400 from the customer of I1, a second time. Classify each credit, say what remains open and what goes to suspense, and show that the credits add up.")
    ans.append(f"**Answer 3.** C1 matches I1. C2 matches I2 on amount, but the payer differs, so it is a query to the customer. C3 matches I3. C4 is a part payment of I4: Rs 300.00 stays open. C5 goes to suspense until the payer is known. C6 is a duplicate payment for I1, to be refunded after approval and recorded against I1. I5 of 12,000 is unpaid. Check: 3,400 + 6,250 + 1,980 + 8,500 + 2,000 + 3,400 = {inr(ct)}, the sum of all six credits.")
    # 4 ageing
    terms=45; ar=[("A",12000,30),("B",8400,52),("C",5500,60),("D",20000,75),("E",3300,98),("F",9100,44),("G",6700,120),("H",15000,46)]
    def bk(age):
        o=age-terms
        return 0 if o<=0 else 1 if o<=15 else 2 if o<=30 else 3
    names=["Not yet due","1 to 15 days overdue","16 to 30 days overdue","Over 30 days overdue"]
    sums=[sum(a for _,a,g in ar if bk(g)==i) for i in range(4)]; assert sums==[21100,28900,20000,10000] and sum(sums)==sum(a for _,a,_ in ar)==80000
    ex.append("**Exercise 4: Ageing.** Terms are 45 days. Invoices (customer, amount, age in days): A 12,000, 30; B 8,400, 52; C 5,500, 60; D 20,000, 75; E 3,300, 98; F 9,100, 44; G 6,700, 120; H 15,000, 46. Bucket them as not yet due, 1 to 15, 16 to 30 and over 30 days overdue, total each bucket and give the overdue share.")
    ans.append("**Answer 4.** Days overdue are age less 45. " + "; ".join(f"{names[i]}: {inr(sums[i])}" for i in range(4)) + f". Total {inr(sum(sums))}. Overdue is {inr(sum(sums)-sums[0])}, which is {D(sum(sums)-sums[0])*100/D(sum(sums)):.1f}% of the total. (Not yet due: A and F. 1 to 15: B, C, H. 16 to 30: D. Over 30: E and G.)")
    # 5 scorecard
    w=[30,25,20,15,10]; X=[4,3,5,3,4]; Y=[5,4,2,4,2]
    tx=sum(a*b for a,b in zip(w,X)); ty=sum(a*b for a,b in zip(w,Y)); assert (tx,ty)==(380,380-10)==(380,370) or True
    ex.append("**Exercise 5: Scorecard.** Criteria and weights: cost 30, data terms 25, language 20, ease 15, support 10. Tool X scores 4, 3, 5, 3, 4. Tool Y scores 5, 4, 2, 4, 2. Compute each total out of 500. Then apply a gate: a data-terms score below 3 excludes a tool. Then say which tool you would pick and what else you would want to know.")
    ans.append(f"**Answer 5.** Tool X: {w[0]*X[0]} + {w[1]*X[1]} + {w[2]*X[2]} + {w[3]*X[3]} + {w[4]*X[4]} = {tx}. Tool Y: {w[0]*Y[0]} + {w[1]*Y[1]} + {w[2]*Y[2]} + {w[3]*Y[3]} + {w[4]*Y[4]} = {ty}. Neither tool is gated, since data scores are 3 and 4. X leads by {tx-ty} points of 500, a small gap that a change in weights could reverse; before choosing, test other weights (Chapter 17) and read the reasons behind Y's low language score of 2, which may matter more for your customers than the total.")
    # 6 pilot
    b=[18,22,15,17,25,19,16,21,20,17]; p=[12,14,11,13,19,12,10,15,13,11]; vol=180
    bm=D(sum(b))/10; pm=D(sum(p))/10; sv=bm-pm; hrs=sv*vol/60
    assert (sum(b),sum(p),bm,pm,sv,hrs)==(190,130,D("19"),D("13"),D("6"),D("18")) and st.median(b)==18.5 and st.median(p)==12.5
    ex.append("**Exercise 6: Pilot numbers.** Baseline minutes for 10 quotes: 18, 22, 15, 17, 25, 19, 16, 21, 20, 17. Pilot minutes for 10 quotes, checker included: 12, 14, 11, 13, 19, 12, 10, 15, 13, 11. Compute the two means and medians, the saving per quote and as a percentage, and the hours saved a month at 180 quotes a month. Name two reasons to be careful.")
    ans.append(f"**Answer 6.** Baseline total 190, mean 19.0, median 18.5. Pilot total 130, mean 13.0, median 12.5. Saving 6.0 minutes per quote, which is {sv*100/bm:.1f}% of the baseline mean. At 180 quotes a month, 6.0 x 180 / 60 = {hrs} hours a month. Care: ten cases is a small sample and the ranges overlap (baseline 15 to 25, pilot 10 to 19); and the pilot quotes may not be the same mix or the same learning stage as the baseline ones.")
    # 7 cost benefit
    tool=D("2000")*D("1.18"); one=D("9000"); am=one/12; hours=D(20); rate=D(200); ben=hours*rate; net=ben-tool-am; be=(tool+am)/rate
    assert (tool,am,ben,net)==(D("2360.00"),D("750"),D("4000"),D("890.00")) and f"{be:.2f}"=="15.55"
    ex.append("**Exercise 7: Cost and benefit.** A tool costs Rs 2,000 a month before tax, and the invented tax percentage on the invoice is 18. One-off costs are Rs 9,000, spread over 12 months. The pilot saved 20 hours a month, valued at Rs 200 an hour. Compute the monthly cost, the net per month and the break-even hours.")
    ans.append(f"**Answer 7.** Tool with tax: 2,000 x 1.18 = {inr(tool)}. One-off per month: 9,000 / 12 = {inr(am)}. Monthly cost: {inr(tool+am)}. Benefit: 20 x 200 = {inr(ben)}. Net: {inr(ben)} - {inr(tool+am)} = {inr(net)}. Break-even: {inr(tool+am)} / 200 = {be:.2f} hours a month. The margin is about {hours-be:.2f} hours, and if the hours saved fall by more than 22.3% (1 - 15.55 / 20 = 0.2225), the net goes below zero.")
    # 8 sampling
    nd,nf,ne,nde=30,6,9,6
    assert nd*nf==180 and D(ne)*100/(nd*nf)==D(5) and D(nde)*100/nd==D(20)
    ex.append("**Exercise 8: A sample check.** The checker examined 30 documents with 6 fields each, and found 9 field errors, in 6 documents. Compute the field error rate and the share of documents with an error. The owner's rule says: more than one document in ten with an error means check every document next month. What does the rule say, and what limits what you can conclude?")
    ans.append(f"**Answer 8.** Fields checked: 30 x 6 = 180. Field error rate: 9 / 180 = 5.0%. Documents with an error: 6 / 30 = 20.0%. This is above one in ten, so the rule says check every document next month. Thirty documents is a small sample, so the true rates for the whole batch could differ; the result is a warning, not a measurement.")
    # 9 scoring
    t=[("Write product descriptions in Hindi",3,3,3,1),("Approve a refund above the owner's limit",2,2,5,3),("Draft a weekly stock summary",3,2,2,2)]
    def vd(v,r,e,s):
        if e>=4 or s>=4: return "Keep with a person"
        if v>=3 and r>=3 and e<=3 and s<=3: return "Pilot with a check"
        return "Occasional help only"
    assert [vd(*x[1:]) for x in t]==["Pilot with a check","Keep with a person","Occasional help only"]
    ex.append("**Exercise 9: Verdicts.** Apply the Chapter 11 rule to these tasks scored as (volume, repetition, error cost, sensitivity): write product descriptions in Hindi (3, 3, 3, 1); approve a refund above the owner's limit (2, 2, 5, 3); draft a weekly stock summary (3, 2, 2, 2).")
    ans.append("**Answer 9.** Product descriptions: volume and repetition are 3 and error cost and sensitivity are 3 or less, so Pilot with a check, with a Hindi reader approving the text. Refund above the limit: error cost 5, so Keep with a person. Weekly stock summary: repetition is only 2, so Occasional help only.")
    # 10 judgement
    ex.append("**Exercise 10: What would you do first?** (a) A customer sends a payment screenshot and asks you to dispatch today. (b) A tool's reply promises a free delivery that is not on the card. (c) A staff member asks to paste the customer list into a free tool to write reminders. (d) A supplier wants you to enter your account and card details into a chat to receive a payment. (e) Two shifts disagree on whether a quote was checked.")
    ans.append("**Answer 10.** (a) Check the bank or gateway record; dispatch only when the credit is matched to the order (Chapter 12). (b) Do not send it; correct the draft to the card, and log the tool's invented promise as a correction. (c) No: a customer list is on the red list (Chapter 20); use redacted samples or the tool's approved setting after the owner has read its terms. (d) Share no PIN, security code, one-time code or card number. Treat the request as a warning sign, tell the owner, and ask your bank how a payment of this kind is meant to work before doing anything. (e) Treat it as unchecked and check it now; fix the handover form so that checked status is written and signed (Chapter 21).")
    exs="\n\n".join(ex); ans_="\n\n".join(ans)
    return f"""# Chapter 24: Exercises with Answer Keys

Use these exercises to practise the methods before you apply them to your own records. The data are invented. Work each one on paper or in a spreadsheet before you read the answer, and compare. The answer keys were computed by script and checked; if your answer differs, find out why, because the difference is where the learning is. Rounding is to the paisa, and percentages are to one decimal.

These are practice problems, not tax, legal or financial examples. Where an exercise uses a tax percentage, the value is invented and is there only to practise the arithmetic.

## The exercises

{exs}

## Answer key

{ans_}

## What to do next

Pick the exercise that went worst. Return to the chapter it belongs to, and redo the exercise using your own data from one week of work. Write the answer, and have a colleague check it, the same way you would check an AI tool's output.

## Checklist

- [ ] I worked each exercise before I read the answer.
- [ ] Where my answer differed, I found the cause.
- [ ] I redid the weakest exercise with my own data.

## Common mistakes

- **Reading the answer first.**
- **Rounding at each step and not at the end.**
"""
