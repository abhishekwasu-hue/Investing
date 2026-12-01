# Chapter 8: Spend-Capped Tests

A test is a deliberate comparison: one change, one measure, one period, one stop rule. Paid promotion can make a test faster, but it can also spend money on noise. This chapter sets out how to design a small paid test with a spend cap, how to avoid reading noise as signal, and how to stop when the rule says stop.

Platform advertising tools, their policies and their reporting definitions change often. This chapter describes the design method only. Check the current documentation of any platform before setting up a campaign, and do not run paid promotion until the offer, claims register and measurement plan are complete.

## The test card

Write one card per test:

- **Hypothesis:** "If [change], then [measure] will be higher than [baseline] over [period]."
- **Change:** the single thing that differs between versions.
- **Audience and budget:** the audience definition and the spend cap for the whole test.
- **Measure and threshold:** the measure, its definition, and the threshold that counts as a useful result.
- **Minimum volume:** the number of responses needed before reading the result.
- **Stop rule:** the condition that ends the test early, such as a compliance problem or spend beyond the cap.

## Why a minimum volume matters

A test with ten clicks cannot tell you much. Before you start, decide how many responses you need to read the result. If your budget will not reach that volume, the test is not yet worth running; choose a cheaper test, such as an email to your list.

## The spend cap

Set the total cap before the test. Divide it into fixed daily or weekly limits if the platform allows. Never raise a cap during a test to chase a result. A new test with a new cap is the honest option.

## Reading the result

- Compare the two versions over the same period and the same audience.
- Use the measure exactly as defined.
- Ask whether the difference is larger than the normal week-to-week variation in your records.
- Record the result whether it is positive, negative or unclear.

An unclear result is a result. It means the change did not matter enough to detect at that volume.

## Prompt: Design a test card

**Prompt (untested in this environment):**

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Design a test card for this idea: [describe]. Audience: [describe]. Total spend cap: [amount in your currency]. Baseline measure value: [number, from my records]. Output: hypothesis, single change, measure with definition, threshold, minimum volume (explain how you arrived at it), stop rule. Do not predict the result.
Mark any statement you cannot match to the input above as NOT IN INPUT.
```

Check the minimum volume yourself; the tool does not know your conversion rate.


## A test card, filled in

The test card below is a hypothetical example for a monthly email to a list of about 1,200 subscribers.

| Field | Entry |
|---|---|
| Question | Does a subject line that names the customer's problem get more replies than one that names the offer? |
| Version A | "Spring booking now open" |
| Version B | "Is your garden ready for spring?" |
| What changes | Subject line only; body, sender, time and list are the same |
| Primary measure | Replies and bookings per 100 recipients, counted for 7 days |
| Minimum volume | Each version sent to at least 500 recipients |
| Decision rule (set in advance) | Adopt B only if its bookings per 100 recipients are at least half a booking higher than A's, and replies point the same way; otherwise record "no clear difference" |
| Spend cap | None beyond the normal send |
| Dates | Send date, and the date the result is read |

*Hypothetical test.* The decision rule is written before the test is sent, so that the result cannot be reinterpreted afterwards.

## Why the decision rule matters more than the result

Small tests often produce small differences. A difference of one or two responses can come from chance, from the day the message arrived, or from one person forwarding it. The decision rule protects you from adopting a change that is not real. If the result does not meet the rule, record "no clear difference" and keep the current version. That is a useful result: it tells you the change did not matter much, so you can stop thinking about it.

For decisions with larger stakes, such as a change in price or a large spend, a simple rule may not be enough. Run the test longer, repeat it, or take advice from someone experienced in testing before committing.

## Reading spend-capped results

For a paid test, record four numbers at the end: spend, impressions or reach as reported by the platform, clicks, and enquiries you can trace to the test (by a link or the "where did you hear about us" question). Calculate cost per enquiry = spend ÷ traced enquiries. Compare it with what an enquiry is worth to you (Chapter 13 shows how to estimate this). If the test cannot be traced to enquiries at all, record that, and do not extend the spend on the strength of clicks alone.

## Hypothetical example

*A hypothetical dog-grooming studio ("Paws & Brush", a fictional name) tested two headlines for a booking page with a fixed cap set in advance. The test ran for the planned period. Neither version reached the minimum number of bookings, so the owner recorded the result as unclear and kept the original headline, rather than declaring a winner from a small difference.*

## Checklist

- [ ] Each test has a complete test card before it starts.
- [ ] The spend cap is set in advance and not raised during the test.
- [ ] The minimum volume is written and realistic for the budget.
- [ ] Results are recorded whether positive, negative or unclear.

## Common mistakes

- **Testing several changes at once.**
- **Stopping early because one version looks ahead.**
- **Raising the budget mid-test to reach a result.**
