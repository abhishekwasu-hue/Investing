# Chapter 2: Sales Workflows

Sales work combines routine tasks (summaries, follow-ups, quotes) with judgement (which lead to pursue, what to offer). These workflows handle the routine parts and keep the judgement with the seller. None of them guarantees a result; each is measured against your own conversion and response times.

## 11. Lead scoring from a fixed rubric

**When:** enquiries arrive faster than you can qualify them.
**Steps:** 1) Write a rubric with four criteria, each scored 0–2 (for example: budget stated, deadline stated, need matches your offer, decision-maker identified). 2) Paste the enquiry text. 3) Review every lead scored 5 or more yourself before replying.
**Check:** each score cites the words in the enquiry that justify it; missing information scores 0, not an estimate.
**Measure:** share of scored leads that become quotes, compared with the previous month.
**Prompt (untested in this environment):**
```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Score this enquiry on four criteria from the rubric below (0, 1 or 2 each). For each score, quote the words from the enquiry that justify it. If there is no evidence, score 0 and write "no evidence". Rubric: [paste]. Enquiry: [paste]
```

## 12. Proposal first draft from a scope template

**When:** a quote is requested for a service you deliver regularly.
**Steps:** 1) Fill the scope template with the client's inputs. 2) Ask for a first-draft proposal using only the template and the inputs. 3) Check price, dates and exclusions against your standard terms.
**Check:** the price and dates are copied from your approved figures, not generated.
**Measure:** minutes from enquiry to sent proposal.
**Prompt (untested in this environment):**
```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Write a proposal from the scope template and client inputs below. Use only these. Keep the headings: Background, Scope, Exclusions, Timeline, Price (as given), Next step. If a field is missing, write "TO CONFIRM". Template: [paste] Inputs: [paste]
```

## 13. Objection notes from call notes

**When:** you have notes from several sales calls and want to see recurring objections.
**Steps:** 1) Paste the notes with the call date and outcome. 2) Ask for objections grouped by theme, each with the number of calls that raised it. 3) Count two calls yourself to confirm the method.
**Check:** every count matches the notes; themes raised once are not presented as patterns.
**Measure:** number of calls where the top objection was answered in the proposal.
**Prompt (untested in this environment):**
```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
From the call notes below, group objections by theme. For each theme: the number of calls that raised it, and one short verbatim phrase. Do not create themes from single mentions unless marked "single mention". Notes: [paste]
Mark any statement you cannot match to the input above as NOT IN INPUT.
Return the answer as short labelled sections, in plain text.
```

## 14. Call summary and next steps

**When:** immediately after a sales call.
**Steps:** 1) Paste your rough notes. 2) Ask for a summary with agreed next steps and dates. 3) Correct any detail before saving to the customer record.
**Check:** every next step is one that was actually agreed; dates are as spoken.
**Measure:** share of calls with a recorded next step within 24 hours.
**Prompt (untested in this environment):**
```
Summarise this call in five lines: context, customer need, agreed points, open questions, next steps with owners and dates. Only include what is in my notes. Notes: [paste]
Use synthetic or redacted data only: remove names, contact details and account numbers first.
Mark any statement you cannot match to the input above as NOT IN INPUT.
```

## 15. Quote variant comparison

**When:** you want to show two or three options at different scope levels.
**Steps:** 1) Enter each option's scope items and price in a table. 2) Ask for a comparison table in plain language. 3) Check that the differences in the table match your price list.
**Check:** prices and differences are computed from your table; the total of each option is shown with arithmetic.
**Measure:** share of quotes accepted by option.
**Prompt (untested in this environment):**
```
Compare these three quote options. Table: option name, included items, excluded items, total price (show the sum of items). Do not recommend an option. Options: [paste]
Use synthetic or redacted data only: remove names, contact details and account numbers first.
```

## 16. Win and loss reason coding

**When:** you have closed deals and want to know why you win or lose.
**Steps:** 1) Paste closing notes for each deal. 2) Ask for a single primary reason from a fixed list you define. 3) Review the coding of every lost deal yourself.
**Check:** each code is supported by a quote from the notes; "unknown" is allowed.
**Measure:** share of losses coded to your most common reason, month by month.
**Prompt (untested in this environment):**
```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Code each deal's outcome reason using only this list: price, timing, fit, competitor, no response, other, unknown. For each, quote the note text that supports the code. Deals: [paste]
```

## 17. Re-engagement message for dormant leads

**When:** leads have not replied for ninety days.
**Steps:** 1) Select leads by a fixed rule. 2) Ask for a short message that refers to their original enquiry. 3) Send only after checking that the lead has not opted out.
**Check:** no message references a detail that is not in the original enquiry; opt-outs are excluded.
**Measure:** reply rate from the re-engagement list.
**Prompt (untested in this environment):**
```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Write a re-engagement message under 70 words for this lead. Refer only to the original enquiry text below. Do not offer a discount or any term not listed. Enquiry: [paste]
Mark any statement you cannot match to the input above as NOT IN INPUT.
```

## 18. Pitch in three lengths

**When:** you need a short, medium and long version of the same offer.
**Steps:** 1) Paste your approved offer facts. 2) Ask for a 15-second, 60-second and 3-minute version. 3) Say each version aloud once and remove anything you would not say.
**Check:** every claim matches the approved facts; no unverified result appears.
**Measure:** number of follow-up questions that ask for information already in the pitch.
**Prompt (untested in this environment):**
```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Using only the approved facts below, write three pitches: 15 seconds, 60 seconds, 3 minutes. No claims beyond these facts. Facts: [paste]
Mark any statement you cannot match to the input above as NOT IN INPUT.
Return the answer as short labelled sections, in plain text.
```

## 19. Lead list tidy-up

**When:** your contact list has duplicates and mixed formats.
**Steps:** 1) Export the list. 2) Ask for duplicate pairs and a standard format for names, phones and emails. 3) Merge records yourself.
**Check:** no record is deleted by the tool; all changes are listed for review.
**Measure:** number of duplicate records per 100 contacts.
**Prompt (untested in this environment):**
```
Review this contact list (CSV). List possible duplicates as pairs of row numbers with the reason. Propose standard formats for names, phone numbers and emails. Change nothing. List: [paste]
Use synthetic or redacted data only: remove names, contact details and account numbers first.
Mark any statement you cannot match to the input above as NOT IN INPUT.
```

## 20. Case-study outline from a project record

**When:** you want to write a case study from a completed project.
**Steps:** 1) Paste the project record with the client's approval noted. 2) Ask for an outline with placeholders where results are missing. 3) Fill results only from measured data and written client approval.
**Check:** no result or quote appears without a source in the record; missing results stay as placeholders.
**Measure:** number of case studies published with client approval on file.
**Prompt (untested in this environment):**
```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Create a case-study outline from this project record: Challenge, Approach, Work done, Results, Client quote. For Results and Client quote, write "PLACEHOLDER: [what is needed]" unless the record contains the figure or quote. Record: [paste]
Return the answer as short labelled sections, in plain text.
```
