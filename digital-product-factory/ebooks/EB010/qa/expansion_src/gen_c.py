from h import *
import statistics as st

def ch16():
    fields = [("Document type","Decides which routine and checks apply","Compare with the page header","Calling a quote an invoice"),
     ("Document number","Lets you find and de-duplicate","Check against your sequence or the supplier's","Confusing 0 and O, 1 and 7"),
     ("Date","Fixes the period and payment window","Read day, month and year separately","Day and month swapped"),
     ("Party name as printed","Identifies who issued or received it","Compare with the master list","Similar names merged or split"),
     ("Party identifiers printed on it","Needed where the document type requires them (ask your accountant which)","Copy character by character, then recheck","One wrong character"),
     ("Line items and quantities","The basis of the total","Compare each line with the source","A line dropped or doubled"),
     ("Amount before tax, tax amount, total","Must reconcile with each other","Recompute: before tax plus tax equals total","Total correct, parts wrong"),
     ("Payment reference","Needed for matching (Chapter 14)","Compare with the payment record","Reference digits transposed")]
    ftab = tbl(["Field","Why it matters","How a person checks","Typical extraction error"],fields,["l","l","l","l"])
    docs = [("Doc 1",D("10000.00"),18,D("11800.00")),("Doc 2",D("4250.50"),12,D("4760.56")),("Doc 3",D("999.99"),5,D("1049.99")),
            ("Doc 4",D("7500.00"),18,D("8580.00")),("Doc 5",D("2000.00"),12,D("2420.00"))]
    rows=[]; bad=0
    for n,net,r,shown in docs:
        exp = q2(net*(100+r)/100); d = shown-exp
        if d != 0: bad+=1
        rows.append((n,inr(net),r,inr(shown),inr(exp),("matches" if d==0 else f"differs by {inr(abs(d))}")))
    assert bad==2 and q2(D("4250.50")*D("1.12"))==D("4760.56") and q2(D("999.99")*D("1.05"))==D("1049.99")
    assert q2(D("7500")*D("1.18"))==D("8850.00") and q2(D("2000")*D("1.12"))==D("2240.00")
    dtab = tbl(["Document (invented)","Amount before tax","Tax % typed from document","Total shown","Recomputed total","Result"],rows,["l","r","r","r","r","l"])
    # sampling example
    errs = {"Document number":0,"Date":1,"Party name":0,"Line amount":2,"Total":1,"Tax amount":1,"Payment reference":0,"Party identifier":1}
    nd = 24; nf = len(errs); fields_checked = nd*nf; terr = sum(errs.values())
    docs_with_err = 5
    assert (fields_checked, terr) == (192, 6)
    ft = tbl(["Field","Errors found in 24 documents"],[(k,v) for k,v in errs.items()]+[("**All fields**",f"**{terr} of {fields_checked}**")],["l","r"])
    fr = f"{D(terr)*100/D(fields_checked):.2f}%"; dr = f"{D(docs_with_err)*100/D(nd):.1f}%"
    assert fr=="3.12%" or fr=="3.13%"
    fr = f"{(D(terr)*100/D(fields_checked)).quantize(D('0.1'),rounding=ROUND_HALF_UP)}%"
    return f"""# Chapter 16: Document Intake and the Invoice-Data Checklist

Chapter 3 described a document routine for GST-ready records, prepared with your accountant. This chapter is a quality-control layer for any routine in which an AI tool reads documents, such as supplier bills, invoices, delivery challans and payment screenshots, and turns them into fields. A tool that reads a scanned bill can be fast and still wrong in small ways that surface months later. The method here is not about tax law; it is about catching mistakes in the data you extracted. It states no tax rate, threshold or filing rule. For every question about what your documents must contain, follow your accountant.

## The field checklist

List the fields your routine extracts. The generic set below suits most small businesses. Add or remove fields as your accountant advises.

{ftab}
Two fields deserve a rule of their own. A **document number** is never reused, and a cancelled document is recorded as cancelled rather than deleted (Chapter 3). A **total** is never copied without recomputing, because a tool can read the total correctly and one of its parts wrongly, or the reverse.

## Check the arithmetic, not just the reading

For every document, recompute before tax plus tax and compare with the total shown. The tax percentage is typed from the document and confirmed with your accountant; the check below is arithmetic only. The percentages in this example are invented values typed from invented documents. They are not statements about any product or service.

{dtab}
Documents 1 to 3 agree to the paisa (document 3 shows how one paisa of rounding can arise, so decide with your accountant how rounding is handled and write the rule). Document 4 differs by Rs 270.00: the shown total 8,580.00 looks like a transposition of 8,850.00. Document 5 differs by Rs 180.00: a wrong tax figure, or a wrong total, or a different tax percentage on the page than the one typed. Neither is for the tool to settle. A person returns to the paper original and corrects the field, or queries the supplier.

## Sample, then widen

You cannot check every field of every document forever, and for a pilot you should not skip checks at the start. A practical pattern: check every document at the start (Level 2, Chapter 11). Once your log shows few errors, move to checking a fixed sample, and widen the sample or return to full checking whenever errors rise.

The example below is invented. A month's batch has 120 documents. The checker draws 24 (one in five, by picking every fifth document from the folder, not the ones that look easy) and checks all {nf} fields in each, which is {fields_checked} fields.

{ft}
{terr} errors in {fields_checked} fields is a field error rate of {fr}. Five of the 24 documents had at least one error, which is {dr}. Say what these numbers are and are not. They describe this sample. A sample of 24 documents is small, and a different draw would give a different figure, so treat the result as a warning light, not a measurement of the whole batch. Say in advance what you will do: for example, if more than one document in ten in the sample has an error, check every document in the next batch and review the prompt. The threshold is the owner's own, written before the check. In this example the document error rate of {dr} exceeds one in ten, so the rule says check everything next month.

## Fix the cause, not only the field

Each error found should be recorded with its type, the document, the corrected value and the cause: poor scan, handwriting, a crumpled page, a stamp over a number. Photograph documents flat, in daylight, with the whole page in frame. Keep a folder of the worst scans as a training set for your team. If the same error appears three times, change the process, not just the field.

**Prompt (untested in this environment):**

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
From the synthetic document text below, return a table with these fields: document type, document number, date, party name as printed, line items with quantity and amount, amount before tax, tax amount, total, payment reference. If a field is not clearly present, write NOT FOUND. Do not guess or calculate any field. Then, on a new line, write "Recomputed total:" followed by the sum of before-tax plus tax, and "Matches shown total: yes or no". Text: [paste]
Mark any statement you cannot match to the input above as NOT IN INPUT.
```

## Privacy and retention of the documents

Supplier bills and customer documents contain names, phone numbers and sometimes account details. Follow Chapter 7 and Chapter 20 before uploading real documents to any tool, and keep originals under the retention periods your accountant gives you, not under the tool's defaults.

## Worked example: a fictional hardware dealer's error log

*A fictional hardware dealer ("Sample Hardware", an invented name) started with a full check of every supplier bill. After a month the clerk's error log showed that most corrections were to the date field, usually where the supplier used a different date format. The owner changed the prompt to ask for the date in three separate parts (day, month, year) and added a check step on dates. The following month's log, for the same clerk and the same suppliers, showed fewer date corrections and the checker's time per bill had fallen. The dealer then moved to sampling, with the rule that any month with a high count of errors returns to full checking.*

The example is fictional and describes a method, not a measured result.

## Checklist

- [ ] The field list is agreed with the accountant and written down.
- [ ] Before tax plus tax equals total is recomputed for every document in the check.
- [ ] The sample is drawn by a fixed rule, not by choice, and the widening rule is written first.
- [ ] Each error is logged with type and cause.
- [ ] Documents are photographed flat and complete.

## Common mistakes

- **Treating a sample result as a measurement of the whole batch.**
- **Fixing the value and leaving the cause.**
- **Choosing which documents to check by how easy they look.**
"""

def ch17():
    crit = ["Total cost in rupees, with tax and usage","Data terms and exit","Language fit on my samples","Ease for my staff","Support","Fit with my records and exports"]
    w = [25,20,20,15,10,10]; assert sum(w)==100
    scores = {"Tool A":[3,4,5,4,3,3],"Tool B":[5,2,3,5,2,3],"Tool C":[4,4,4,3,4,4]}
    def total(s,wt): return sum(a*b for a,b in zip(s,wt))
    tot = {k:total(v,w) for k,v in scores.items()}
    pct = {k:D(v)*100/D(500) for k,v in tot.items()}
    assert tot == {"Tool A":375,"Tool B":350,"Tool C":385}, tot
    w2 = [40,5,20,15,10,10]; assert sum(w2)==100
    tot2 = {k:total(v,w2) for k,v in scores.items()}
    assert tot2 == {"Tool A":360,"Tool B":395,"Tool C":385}, tot2
    t1 = tbl(["Criterion","Weight"]+list(scores),[(c,w[i],*[v[i] for v in scores.values()]) for i,c in enumerate(crit)],["l","r","c","c","c"])
    t2 = tbl(["Result","Tool A","Tool B","Tool C"],[
        ("Weighted total (out of 500)",*[tot[k] for k in scores]),
        ("As a percentage",*[f"{pct[k]:.1f}%" for k in scores]),
        ("Data score below 3?",*["yes" if v[1]<3 else "no" for v in scores.values()]),
        ("Weighted total if cost weight is 40 and data weight is 5",*[tot2[k] for k in scores])],["l","r","r","r"])
    qs = {
     "Price and billing":["What is the price in rupees, and does it include tax? On which page and date did I read it?","What charges apply beyond the plan (per message, per document, per user, extra storage)?","In which currency am I billed, and is there a card conversion charge?","How do I cancel, and is there any charge or lock-in period?"],
     "Data":["Where is my data stored, and does the vendor say so in its terms?","Is my content used to improve the vendor's models by default, and can I switch that off?","How long is my content kept, and how do I delete it?","Can I export all my records in a standard file before I leave?","Who at the vendor can see my content, and under what conditions?"],
     "Security and access":["Does the tool support a second login step and separate user accounts?","Can I remove a staff member's access the same day they leave?","Is there a log of who did what?"],
     "Language and fit":["Which of my languages does it handle on my own samples (not the vendor's demo)?","Does it handle Indian number grouping and rupee amounts correctly in my test messages?","Can it work with my existing files and the formats my accountant uses?"],
     "Support and continuity":["When is support available, in which languages, and how fast is a reply promised in writing?","What happens to my records if the vendor changes terms or shuts down?","Who do I contact about a data problem, and is that person named?"]}
    qtxt = "\n\n".join(f"**{g}**\n\n" + "\n".join(f"- {q}" for q in v) for g,v in qs.items())
    nq = sum(len(v) for v in qs.values())
    return f"""# Chapter 17: A Tool Scorecard and Vendor Due Diligence

Chapter 6 gave a comparison sheet in rupees. This chapter adds two things an owner needs to choose well: a weighted scorecard that turns a messy comparison into a number you can defend, and a list of questions to put to any vendor before you pay or paste any real data. The tools in the example are invented and unnamed. No claim is made about any real product. Read the vendor's own pages and terms on the day you decide, and note the page and the date.

## Build the scorecard

**When:** after the five-task trial of each shortlisted tool (Chapter 6).

**Steps:**

1. Pick six or fewer criteria that matter for your business. A longer list spreads the weight too thin.
2. Give each criterion a weight so that the weights add to 100. Write the weights down before you score the tools, so the numbers do not follow a favourite.
3. Score each tool 1 to 5 on each criterion, using the trial record and the vendor pages, with a one-line reason for each score.
4. Multiply each score by its weight, add up, and compare. The most any tool can reach is 500, which is a score of 5 on everything.
5. Apply any gating rule you wrote first. A common one: a score below 3 on data terms removes a tool whatever its total.

**Check:** the weights add to 100, every score has a written reason, and the gating rule was written before the scoring.

## A scorecard, computed

The scores below are invented for three invented tools. Weights reflect an invented business that cares most about cost, then data and language.

{t1}
{t2}
Tool C leads with {tot['Tool C']} against Tool A at {tot['Tool A']} and Tool B at {tot['Tool B']}. Tool B scores 5 on cost and on ease, and yet it ranks last at {tot['Tool B']}, and its data score of 2 would remove it under the gating rule even if it ranked first. That is the point of a gate: a cheap, easy tool that handles your data badly should not win on the total.

## Test the weights

A scorecard is only as honest as its weights, and weights are a judgement. Test them. In the last row of the table, the owner moves 15 points of weight from data terms to cost, giving cost 40 and data 5. Now Tool B totals {tot2['Tool B']} and tops the ranking, ahead of Tool C at {tot2['Tool C']} and Tool A at {tot2['Tool A']}. The ranking changed because a cost-heavy view favours the cheapest tool. If a small change in weights flips the winner, say so in your decision note and decide on the gate and on the criteria you trust most, rather than on a total that is fragile. Here, the gate on data terms keeps Tool B out under either set of weights.

## Vendor due diligence: {nq} questions

Put these questions in writing to each vendor you are seriously considering, and keep the answers with the date. Where a vendor answers in sales language, ask again for the page of the terms that says it. Do not accept a verbal assurance about data.

{qtxt}

## Red flags

- No named place where the terms and privacy information can be read.
- Reluctance to say in writing whether your content is used to train models, or how to turn that off.
- No way to export your records.
- Price that cannot be stated in rupees, or that changes by usage in a way you cannot estimate.
- Pressure to decide quickly or to enter real customer data before the trial.

## The decision note

Write a half-page note for the file: the tools compared, the scorecard, the gate result, the questions asked and their dates, and the decision with the reason. Review it at each renewal. Prices and terms change, and a note that is a year old describes a different product.

**Prompt (untested in this environment):**

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Below are my criteria with weights (summing to 100) and my scores for each tool (1 to 5). Compute each tool's weighted total out of 500 and its percentage, showing the arithmetic. Then apply this gate: any tool with a data-terms score below 3 is marked EXCLUDED. Do not change any score or weight, and do not recommend a tool. Criteria, weights and scores: [paste]
Mark any statement you cannot match to the input above as NOT IN INPUT.
```

## Worked example: a fictional accountant's office chooses a drafting tool

*A fictional small accounting office ("Sample Associates", an invented name) shortlisted three drafting tools. The partner wrote the weights first, with data terms and exit at 25 because the office handles client papers. After the trial, one tool scored highest on the total but its terms did not state whether content was kept for improving the vendor's models, and the vendor's reply was a general statement with no page reference. The partner scored it 2 on data and the gate removed it. The office chose the second-ranked tool, wrote the decision note and set a calendar reminder to re-read the vendor's terms before renewal.*

The example is fictional and describes a method, not a result.

## Checklist

- [ ] Weights are written before scores and add to 100.
- [ ] Every score has a written reason and a source or trial record.
- [ ] A gating rule on data terms is written and applied.
- [ ] The ranking is retested with different weights.
- [ ] A dated decision note is kept, with a renewal date to review it.

## Common mistakes

- **Setting the weights after seeing the totals.**
- **Letting a low price outweigh a weak data answer.**
- **Accepting a verbal assurance about data.**
"""
