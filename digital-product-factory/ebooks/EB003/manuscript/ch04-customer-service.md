# Chapter 4: Customer Service Workflows

Customer service workflows deal directly with people who are often waiting or unhappy. Accuracy and tone matter more here than speed alone. Each workflow uses fixed policy facts, and sends anything outside those facts to a person. The broader service model is in *Using AI in Your Small Business*, Chapter 8; the workflows here are specific tasks.

## 31. FAQ from ticket themes

**When:** a month's tickets show repeated questions.
**Steps:** 1) Paste the anonymised ticket summaries. 2) Ask for the top questions grouped by theme with counts. 3) Write approved answers yourself before publishing.
**Check:** counts are recounted by you for two themes; no answer is published without owner approval.
**Measure:** tickets per month on the top three themes after the FAQ is published.
**Prompt (untested in this environment):**
```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
From these anonymised ticket summaries, group the questions by theme and give the count for each. Count only what is listed. Do not write answers. Tickets: [paste]
Mark any statement you cannot match to the input above as NOT IN INPUT.
Return the answer as short labelled sections, in plain text.
```

## 32. Order status reply from tracking facts

**When:** a customer asks where their order is.
**Steps:** 1) Paste the order status fields (status, carrier, last update, expected date as recorded). 2) Ask for a reply that states only those fields. 3) Send.
**Check:** the expected date is quoted as recorded, not estimated; if no date is recorded, the reply says so.
**Measure:** share of status enquiries answered without a human handoff.
**Prompt (untested in this environment):**
```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Write a reply under 80 words using only these order fields: [paste]. If expected date is blank, say it is not yet confirmed. Do not estimate any date.
```

## 33. Return request triage

**When:** return requests arrive with varying detail.
**Steps:** 1) Paste the request and the return policy. 2) Ask for a category: eligible, not eligible, or needs review, with the policy line used. 3) Process "needs review" yourself.
**Check:** every category cites a policy line; no eligibility decision is made without the policy text.
**Measure:** share of requests resolved on first contact.
**Prompt (untested in this environment):**
```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Policy: [paste]. Request: [paste]. Classify as ELIGIBLE, NOT ELIGIBLE or NEEDS REVIEW. Cite the policy line you used. If the policy does not cover the case, choose NEEDS REVIEW.
Mark any statement you cannot match to the input above as NOT IN INPUT.
```

## 34. Complaint acknowledgement

**When:** a complaint arrives and you need a same-day acknowledgement.
**Steps:** 1) Paste the complaint. 2) Ask for an acknowledgement under 70 words that confirms receipt and gives a response time. 3) Send, then handle the complaint personally.
**Check:** the response time matches your published standard; no outcome is promised.
**Measure:** share of complaints acknowledged within your standard time.
**Prompt (untested in this environment):**
```
Write a complaint acknowledgement under 70 words. Confirm receipt, name our response standard of [time], and say a team member will contact them. Do not promise any outcome. Complaint: [paste]
Use synthetic or redacted data only: remove names, contact details and account numbers first.
Mark any statement you cannot match to the input above as NOT IN INPUT.
```

## 35. Chat handoff summary

**When:** a chat moves from an automated answer to a human agent.
**Steps:** 1) Paste the chat transcript. 2) Ask for a handoff note: issue, what the customer has tried, what they want, anything they were promised. 3) Agent reads the note before replying.
**Check:** the note contains no fact that is not in the transcript; quotes are used for promises.
**Measure:** number of times the customer repeats information after handoff.
**Prompt (untested in this environment):**
```
Create a handoff note from this transcript with four lines: Issue, Tried so far, Customer wants, Promises made (quote the exact words). Add nothing not in the transcript. Transcript: [paste]
Use synthetic or redacted data only: remove names, contact details and account numbers first.
```

## 36. Survey comment coding

**When:** you collect free-text feedback after service.
**Steps:** 1) Paste the comments (anonymised). 2) Ask for a code from your fixed list for each comment, with a quote. 3) Recount the top code yourself.
**Check:** each code has a supporting quote; comments with no code are marked "uncoded".
**Measure:** share of negative comments coded to the top theme, month by month.
**Prompt (untested in this environment):**
```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Code each comment with one code from this list only: delivery, product, price, staff, website, other, uncoded. Give the comment number and the phrase that supports the code. Comments: [paste]
Mark any statement you cannot match to the input above as NOT IN INPUT.
```

## 37. Refund policy explainer

**When:** customers ask how refunds work and the policy is long.
**Steps:** 1) Paste the refund policy. 2) Ask for a plain-language explanation with the conditions listed as bullets. 3) Check the explanation against the policy clause by clause.
**Check:** every condition in the explanation appears in the policy; no added exceptions.
**Measure:** refund-related contacts per month.
**Prompt (untested in this environment):**
```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Explain this refund policy in plain English in under 150 words. List each condition as a bullet. Add no conditions that are not written in the policy. Policy: [paste]
Mark any statement you cannot match to the input above as NOT IN INPUT.
```

## 38. Appointment rescheduling message

**When:** an appointment must move.
**Steps:** 1) Paste the original and proposed times from your calendar. 2) Ask for a message that gives both times and asks the customer to confirm. 3) Send and update the calendar only after confirmation.
**Check:** times and time zone are copied exactly from the calendar.
**Measure:** share of reschedules confirmed within 24 hours.
**Prompt (untested in this environment):**
```
Write a rescheduling message under 60 words. Original time: [paste exactly]. Proposed time: [paste exactly, with time zone]. Ask the customer to reply to confirm. Do not confirm the change yourself.
Use synthetic or redacted data only: remove names, contact details and account numbers first.
Mark any statement you cannot match to the input above as NOT IN INPUT.
```

## 39. Escalation summary for a manager

**When:** a case must go to a manager.
**Steps:** 1) Paste the case thread. 2) Ask for a five-line summary: what happened, what was asked, what was offered, the risk level, the next step. 3) Manager reads the thread for any quote they rely on.
**Check:** dates and amounts are copied from the thread; risk level is labelled as a suggestion.
**Measure:** time from escalation to manager response.
**Prompt (untested in this environment):**
```
Summarise this case in five lines: what happened (dates and facts only), what the customer asked for, what we offered, a suggested risk level (low, medium, high) with one reason, and the next step. Thread: [paste]
Use synthetic or redacted data only: remove names, contact details and account numbers first.
Mark any statement you cannot match to the input above as NOT IN INPUT.
```

## 40. Post-purchase guide

**When:** customers often ask how to use a product after buying.
**Steps:** 1) Paste the product manual sections you have. 2) Ask for a one-page guide with numbered steps. 3) Test each step yourself with the product.
**Check:** every step is tested with the actual product; safety warnings from the manual appear unchanged.
**Measure:** support contacts on the top three usage questions after the guide is published.
**Prompt (untested in this environment):**
```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Create a one-page setup guide with numbered steps from these manual sections only. Keep every safety warning exactly as written. Mark any step that is missing from the manual as "NOT IN MANUAL". Sections: [paste]
```
