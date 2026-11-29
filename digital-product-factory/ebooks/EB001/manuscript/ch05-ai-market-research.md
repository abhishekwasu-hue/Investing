# Chapter 5: AI Market Research

Market research for a small business means answering three questions: who buys from you, what they are comparing you with, and what they are willing to pay. AI can help you gather and organise public information quickly. It cannot replace direct customer conversations, and it can invent facts if you let it. This chapter shows how to use AI for research while keeping every claim traceable.

## The research rule for this chapter

**No source, no claim.** Every market fact you use must have a link or document you have opened and read yourself. AI summaries are a way to find and organise sources, not a source.

## Step 1: Define the question

Write one question before you start. Examples:

- "Which three competitors appear first when a local customer searches for my service?"
- "What do customers in my category complain about most in public reviews?"
- "Is there a gap in price or delivery time I can fill?"

## Step 2: Gather public sources yourself

Use these sources, in this order:

1. **Your own records:** enquiries, reviews, returns, support emails from the last six months.
2. **Competitor websites and listings:** price, delivery terms, features, guarantees. Save a dated screenshot or PDF.
3. **Public reviews:** read at least 20 reviews of each competitor, both positive and negative. Record the recurring themes.
4. **Trade bodies, government statistics and industry reports:** check the publication date and sample.
5. **Direct customer questions:** a short survey of five to ten past customers.

Record each source in a table: source name, URL, date you accessed it, the claim, and whether you verified it.

## Step 3: Use AI to organise, not to invent

**Prompt (untested in this environment):**

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
I have pasted the text of 20 customer reviews for a competitor below.
Task: group the reviews by theme (for example: price, delivery speed, staff, product quality).
For each theme, give a count of reviews that mention it, and quote one short phrase from a review.
Do not estimate counts if you cannot count them; say "cannot count" instead.
Do not add any information that is not in the reviews.

Reviews:
[paste reviews]
```

**Hypothetical input and output:** if 9 of 20 reviews mention delivery, the output should show a count of 9 and quote a phrase from one of those reviews. You then check the count yourself.

## Step 4: Build a competitor comparison

| Competitor | Price for my product/service (with date) | Delivery or response time | Key guarantee | Recurring complaint | Recurring praise | Source and date |
|---|---|---|---|---|---|---|
| Competitor A | | | | | | |
| Competitor B | | | | | | |
| My business | | | | | | |

Fill every cell from a source you have opened. Leave blank any cell you cannot verify and mark it "unknown".

## Step 5: Identify a gap

A gap is a need that customers express and that competitors do not meet well. It is not an opinion about what you think customers want. Write the gap as a sentence:

> "Customers in [segment] repeatedly complain about [problem] when they buy from [competitors]; [my business] can address it by [specific change], which I can test by [measure]."

## Worked example (hypothetical)

*A hypothetical home-cleaning company reviewed 40 public reviews from three local competitors. Three themes appeared often: late arrivals, inconsistent staff and unclear pricing for extra rooms. The owner could only confirm the late-arrival theme in the reviews she read in full; the other two counts were checked by hand and were lower than the AI's first estimate. Her gap decision was based on the verified late-arrival theme, and she tested a 15-minute arrival window with a written extra-room price list.*

This example is hypothetical. It shows the method, not a real market finding.

## Step 6: Test before you commit

Market research ends with a small test: a price page, a new offer for five customers, or a short survey. Record the results and compare them with your baseline.

## Checklist

- [ ] My research question is written down.
- [ ] Every market fact has a source I opened, with a date.
- [ ] AI output was checked against the original text for counts and quotes.
- [ ] Unknown values are marked "unknown", not estimated.
- [ ] My gap is one sentence that can be tested.

## Common mistakes

- **Accepting AI estimates of market size.** Ask where the number came from, then check it. If it has no source, do not use it.
- **Over-reading small samples.** Twenty reviews show themes, not market share.
- **Confusing competitors' marketing with their results.** Their promises are not proof of performance.
