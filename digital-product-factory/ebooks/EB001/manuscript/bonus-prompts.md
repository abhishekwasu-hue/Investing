# Bonus: Prompt Pack for EB001

Each prompt below was drafted for this edition. **Not tested against live AI tools during production.** Test each on your own examples, record the result date and tool version, and keep a human reviewer in the loop.

## P01 Rewrite for a specific reader
```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
You are an assistant helping a small business owner write clearly.
Rewrite the text below for a customer who is not an expert. Keep every fact unchanged.
Use short sentences. Maximum 150 words. Do not add new information.
If a fact seems missing, list it under "Questions" after the rewrite.
Text: [paste text]
```

## P02 Sort and draft replies
```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Context: [paste business facts sheet section]
For each customer message below:
1. Label it as one of: PRICING, DELIVERY, RETURNS, COMPLAINT, OTHER.
2. Draft a reply in under 100 words using only the context above.
3. If the context does not answer the question, write "NEEDS HUMAN" and do not draft.
Output as a table with columns: Message number, Label, Draft reply, Flag.
Messages: [paste]
```

## P03 Summary with source quotes
```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Summarise the document below in five bullet points for a business owner.
After each bullet, quote the sentence from the document that supports it.
If you cannot find support, write "NOT IN DOCUMENT" instead of guessing.
Document: [paste text]
```

## P04 Convert notes to a table
```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Convert the notes below into a table with columns: Date, Customer, Item, Amount, Status.
Do not calculate totals. If a field is missing, write "?" in that cell.
Notes: [paste notes]
```

## P05 Review customer reviews by theme
```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
I have pasted the text of reviews below.
Group the reviews by theme. For each theme, give a count of reviews that mention it and quote one short phrase.
Do not estimate counts if you cannot count them; say "cannot count" instead.
Do not add information that is not in the reviews.
Reviews: [paste]
```

## P06 Brand-safe social posts
```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Brand facts (use only these facts): [paste]
Brand voice: [three words]. Avoid: [three words]. Forbidden claims: [list].
Create: one Instagram caption under 80 words with a question at the end; one Facebook post under 120 words; one email subject line and preview text under 90 characters total.
Do not add any statistic, award or testimonial that is not in the brand facts. If a detail is missing, write "MISSING: [detail]".
```

## P07 First reply to an enquiry
```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Business facts: [paste price list, lead times and service areas].
Enquiry: [paste].
Write a reply that thanks the customer in one sentence, answers only questions covered by the facts, asks up to two qualifying questions (budget range, deadline), and states that a person will confirm the quote within [time].
Under 120 words. If the enquiry asks for something not in the facts, write "NEEDS HUMAN" and list what is missing.
```

## P08 Follow-up sequence
```
Customer first name: [name]. Quote sent on [date] for [item], value [amount in your currency].
Write three follow-ups: Day 3 check-in; Day 7 one specific benefit from the quote, no pressure; Day 14 final message offering to close the enquiry.
Use only the facts above. Under 80 words each.
```

## P09 Customer complaint summary for a manager
```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Summarise this complaint thread in five lines: 1. What happened (dates and facts only). 2. What the customer asked for. 3. What we have already offered. 4. Risk level: low, medium or high, with one reason. 5. Suggested next step for a human.
Quote the customer's exact words for any claim about what they said.
Thread: [paste]
```

## P10 Routine reply from a knowledge base
```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Knowledge base (use only this): [paste relevant section].
Customer message: [paste].
Write a reply under 100 words, friendly and professional. If the answer is not in the knowledge base, reply with exactly: "ESCALATE: [reason]".
Do not promise refunds, compensation or dates that are not in the knowledge base.
```

## P11 Categorise bank rows for review
```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Categories (use only these): Sales, Supplies, Rent, Utilities, Software, Travel, Bank charges, Owner transfer, Unknown.
For each row return: Date, Description (unchanged), Suggested category, Confidence (High/Medium/Low), Reason in 10 words.
Mark Low when the description is unclear. Do not decide tax treatment.
Rows: [paste, with personal account details removed]
```

## P12 Weekly pipeline check
```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Pipeline export (CSV below). Today is [date].
1. List leads with no contact in the last 7 days.
2. Count leads and total value by stage. Show your arithmetic.
3. Suggest one action per lead: call, send follow-up, close, or no action.
Do not invent any value not in the export. CSV: [paste]
```

## P13 SOP from rough notes
```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Rough notes on how we [describe task]: [paste].
Produce a one-page SOP with headings: Purpose, Owner, Steps (numbered), Checks, Exceptions.
Do not add steps not in my notes. Put missing information in "To confirm".
```

## P14 Meeting notes to actions
```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Meeting notes: [paste].
Produce: 1. Decisions made (quoting the note). 2. Action items table: Task, Owner ("NOT STATED" if missing), Due date ("NOT STATED" if missing). 3. Open questions.
Do not add any decision or owner that is not in the notes.
```

## P15 Find personal data before sharing
```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Scan the text below for personal data: names, phone numbers, email addresses, postal addresses, account numbers, ID numbers, dates of birth.
Return each item with its line number and a suggested placeholder. Show only the first two characters of each value followed by asterisks.
Text: [paste]
```

## P16 Log analysis for ROI
```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Weekly time log for [task], before and after AI use (CSV below).
1. Average minutes per week for each period, with arithmetic.
2. Net saving after checking time.
3. State whether the number of weeks is enough to draw a conclusion, and why.
Do not extrapolate beyond the data. CSV: [paste]
```
