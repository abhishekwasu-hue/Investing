# EB004 V2 Prompt Library (extracted from the book)

Every prompt was copied from the book. None has been run against a live AI service. Record your own test results. Before pasting any prompt, follow its input-safety line.

## Prompt 1 (source: ch02-audience-definition.md)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Below are 20 anonymised customer questions. Group them into themes. For each theme: a short name, the count of questions in that theme (count them, show the list of item numbers), and one verbatim phrase. Do not create a theme from a single question unless marked "single". Questions: [paste]
Mark any statement you cannot match to the input above as NOT IN INPUT.
```

Status: UNTESTED.

## Prompt 2 (source: ch03-offer-and-positioning.md)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Here is my offer statement in five fields (below) and my audience card. 1) Check each field for a claim that is not supported by the fields given. List those claims. 2) Rewrite the outcome field so it describes change for the audience, using only facts in the offer statement. 3) List any field that is missing. Do not add any proof. Statement: [paste] Audience: [paste]
```

Status: UNTESTED.

## Prompt 3 (source: ch04-content-engine.md)

```
Format: [name of format, e.g. checklist of six items]. Pillar: [name]. Question answered: [question]. Facts you may use (only these): [paste]. Write the draft in the format. Mark every sentence that states a fact with [FACT n] and number the facts. If a fact you need is missing, write [NEEDED: description] instead of inventing it.
Use synthetic or redacted data only: remove names, contact details and account numbers first.
```

Status: UNTESTED.

## Prompt 4 (source: ch06-claims-and-governance.md)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Here is my claims register (below) and a draft post. 1) List every factual sentence in the draft. 2) For each, state whether it appears in the register (YES, NO). 3) For each NO, write "UNREGISTERED CLAIM" and quote it. Do not rewrite the draft. Register: [paste] Draft: [paste]
```

Status: UNTESTED.

## Prompt 5 (source: ch07-measurement.md)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Here are my measures for eight weeks (table below), with each measure's definition. For each measure: the value for each week, the average over the eight weeks (show the arithmetic), and the direction of change between the first four and last four weeks. Do not state causes. Table: [paste]
```

Status: UNTESTED.

## Prompt 6 (source: ch08-spend-capped-tests.md)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Design a test card for this idea: [describe]. Audience: [describe]. Total spend cap: [amount in your currency]. Baseline measure value: [number, from my records]. Output: hypothesis, single change, measure with definition, threshold, minimum volume (explain how you arrived at it), stop rule. Do not predict the result.
Mark any statement you cannot match to the input above as NOT IN INPUT.
```

Status: UNTESTED.

## Prompt 7 (source: ch09-brand-voice-and-review.md)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Voice card (follow it): [paste]. Brief: [paste pillar, question, facts list]. Write the draft in under [word limit] words. Use only the facts listed. Avoid any word in the "words we avoid" list. After the draft, list any sentence you think may not match the voice card, and why.
Mark any statement you cannot match to the input above as NOT IN INPUT.
```

Status: UNTESTED.

## Prompt 8 (source: ch10-the-90-day-playbook.md)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Using the log below (dates, pieces, channel, measures), produce a one-page cycle summary: pieces published against the planned cadence (show the count and the plan), the two measures for each month with arithmetic, the test result with its volume, and three items the owner must decide. Do not recommend a decision. Log: [paste]
Mark any statement you cannot match to the input above as NOT IN INPUT.
Return the answer as short labelled sections, in plain text.
```

Status: UNTESTED.

## Prompt 9 (source: ch11-audience-work-that-changes-decisions.md)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Here is my audience card: [paste]. Write six interview questions that ask about the last time the person did the task, not about what they would do in future. Return a numbered list. Under each question add one line saying which field of the audience card it tests. Do not write leading questions. Check that no question suggests an answer, and mark any question that does as REVISE.
```

Status: UNTESTED.

## Prompt 10 (source: ch12-the-content-calendar-and-capacity-plan.md)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Here is one approved guide: [paste]. Propose one email, two social posts and one short video script that each use a different part of the guide. Return a table with columns: format, the section of the guide it uses, the single next step it asks for, and the facts it repeats. Do not add any fact that is not in the guide. Check that every fact repeated appears in the guide; mark any that does not as NOT IN INPUT.
```

Status: UNTESTED.

## Prompt 11 (source: ch13-funnel-arithmetic-and-the-cost-of-an-enquiry.md)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Here are my weekly counts (visits, enquiries, quotes sent, accepted) for [number] weeks: [paste table]. Calculate: each step rate for each week, both averages (average of weekly rates, and total divided by total), and the change between the first and second half. Return a table and show the arithmetic for each figure. Do not explain causes. Check that the stage counts never increase from one step to the next; if they do, list the week and write DATA ERROR.
```

Status: UNTESTED.

## Prompt 12 (source: ch14-experiments-noise-and-sample-size.md)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Here is my test card: [paste]. List every place where: the change is more than one thing, the measure has no numerator and denominator, the sample size is missing or not justified, the stop rule can be changed after the test starts, or the card predicts the result. Return a numbered list with the sentence quoted and one question for me to answer. Do not recalculate my sample size; mark it CHECK BY HAND if it is present.
```

Status: UNTESTED.

## Prompt 13 (source: ch15-email-and-messaging-playbook.md)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Voice card: [paste]. Message purpose: [one sentence]. Approved facts you may use (only these): [paste]. Write one email under [word limit] words with one subject line, one next step and one line that says how to stop receiving messages. Return it as: Subject, Body, Next step. Mark each sentence that states a fact with [FACT n]. If a needed fact is missing, write [NEEDED: description] instead of inventing it.
```

Status: UNTESTED.

## Prompt 14 (source: ch16-search-pages-social-posts-and-briefs.md)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Brief: [paste the brief]. Write a question page with these parts in order: Title, Opening answer (two sentences), Detail (numbered steps), Evidence (only from the brief), Next step, Last checked ([date]). Use only the facts listed in the brief. Return it with each factual sentence followed by its [FACT n] mark. If a part cannot be filled from the brief, write [NEEDED: part] and do not fill it. Under 600 words.
```

Status: UNTESTED.

## Prompt 15 (source: ch17-testimonials-endorsements-and-disclosures.md)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Here is a draft: [paste]. Here are my tier definitions: [paste]. List every claim in the draft as a numbered table with columns: claim (quoted), tier (A, B or C), and the evidence a person would need to see. Do not decide whether a claim is true. If you cannot tell the tier, write UNSURE and treat it as C. Check that you have not combined two claims into one row.
```

Status: UNTESTED.

## Prompt 16 (source: ch18-approval-workflows-and-risk-tiers.md)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Here is a draft: [paste]. Here is my register (id, claim, source, date): [paste]. For each factual sentence in the draft, return a table with columns: sentence (quoted), register id or NONE, and whether the register wording matches the sentence exactly (MATCH or DIFFERENT). Do not approve or reject the draft. Check that the table lists every factual sentence, and mark any you are unsure about as UNSURE.
```

Status: UNTESTED.

## Prompt 17 (source: ch19-brand-voice-toolkit.md)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Voice card: [paste]. Draft: [paste]. Return a table of every sentence that breaks the voice card with columns: sentence (quoted), rule it breaks, and one question I should answer from my records to replace it. Do not rewrite any sentence and do not supply facts. Check that every phrase from the avoid list is found and quoted; if none is found, write NO AVOID-LIST PHRASES FOUND.
```

Status: UNTESTED.

## Prompt 18 (source: ch20-a-worked-90-day-cycle.md)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Here is my 12-week log: [paste table]. Here is my decision rule, written before the cycle: [paste]. Return a draft decision note as labelled sections: Decision rule, Result (with arithmetic), Cadence share, What we do not conclude, Open questions for the owner. Show every calculation. Do not recommend a decision; only report what the rule says. Check that every number in the note appears in the log, and mark any that does not as NOT IN INPUT.
```

Status: UNTESTED.
