# Chapter 18: Approval Workflows and Risk Tiers

Approval is the step people skip when they are busy and regret when something goes wrong. This chapter builds a workflow that is light for routine pieces and strict for risky ones, shows how to estimate the time each tier adds, explains how to audit your own register, and gives a short plan for when a wrong claim has already been published. It also sets a simple rule for what you may put into an AI tool at all. The example is Fernbank Print Studio, and all numbers are invented.

## Roles in a very small team

A business of one person still has roles. Write them down, even if one person holds all of them.

| Role | Does | Must not |
|---------------------------------|--------------------------------------------------|----------------------------------------------------|
| Brief writer | Fills the brief, lists allowed facts | Add facts the register does not hold |
| Drafter (person or AI tool) | Writes inside the format | Approve its own output |
| Checker | Traces each factual sentence to the register | Be the same sitting as the drafter if avoidable |
| Approver | Signs off the checked draft | Approve a piece that has an open [NEEDED] mark |
| Publisher | Posts and logs | Change the text after approval |

If you hold every role, separate them in time. Draft today, check and approve tomorrow with a printed copy. A fresh read finds errors a tired one misses, and the gap is cheap.

## Three tiers and what they cost in time

Chapter 17 sorted claims into tiers A, B and C. A piece takes the tier of its riskiest claim. Each tier adds steps. Fernbank wrote the steps and its own time estimates in working days.

| Tier | Steps (working days) | Lead time (working days) |
|----------------------------------------------------|----------------------------------------------------|-------------------------------------|
| A: routine, claims already in the register | Draft and edit 1; Approver check 1 | 2 |
| B: one new factual claim | Draft and edit 1; Trace the new claim to a source 1; Approver check 1; Register update 1 | 4 |
| C: testimonial, comparison, or sensitive subject | Draft and edit 1; Trace claims 1; Written permission or second reader 2; Approver check 1; Register update 1; Wait for answer from specialist if asked 3 | 9 |

Tier A takes 2 working days, tier B 4 and tier C 9. The wait for a specialist is an assumption: it is the time you allow for an answer, and you should replace it with a figure from your own experience. The reason to do the arithmetic is to schedule backwards from a date. A tier C piece for a launch on day 15 must start by day 6 of the same working-day count. A launch built on a testimonial that has not yet been permitted is a launch that slips.

## An approval log

Keep one row per piece. The log proves the steps happened and makes the next audit easy.

| Field | Entry |
|---------------------------------|---------------------------------------|
| Piece and format | Guide, email, post |
| Tier | A, B or C |
| Brief date and writer | |
| Draft date and tool used | Name the tool; say whether an AI tool drafted |
| Claims checked by | Name and date |
| Open items | Any [NEEDED] marks, with who is resolving them |
| Approved by | Name and date |
| Published | Date and URL |
| Review date | When the facts will be re-checked |

## Audit your own register

Once a month, pick a sample of published pieces and check them against the register. This is the only way to find out whether the process works in practice. Fernbank audited six pieces, counted every factual claim in each and checked whether it had a register row.

| Piece | Factual claims found | In the register | Not in the register |
|--------------------------------------------|---------------------------------|-------------------------------------|-------------------------------------|
| Guide: delivery times | 9 | 9 | 0 |
| Email: welcome 2 | 5 | 5 | 0 |
| Social: new paper stock | 4 | 3 | 1 |
| Guide: personalising | 8 | 7 | 1 |
| Email: newsletter | 6 | 6 | 0 |
| Social: customer card photo | 3 | 2 | 1 |
| Total | 35 | 32 | 3 |

Of 35 claims found, 32 had register rows: 91.4%. Three pieces had one unregistered claim each. The percentage is not the point. The point is the three specific claims: each one is either added to the register with a source or removed from the piece. Find the cause too. In this example the owner's notes showed that all three were added in the edit step after the check. The fix was a rule: no edits after the claims check, or a second check if the edit adds a fact.

The sample here is six pieces. It shows what happened in those pieces. It does not estimate the rate across all pieces.

## When a wrong claim is already live

Plan before it happens. The steps below are for your own organisation. They do not replace advice from a qualified person if a regulator, a platform or a customer has contacted you about a claim.

1. **Stop**: take the piece down or hide the claim as fast as the platform allows. Do not wait to finalise the explanation.
2. **Record**: copy the piece as published, with date and time seen, and note where it ran.
3. **Find the extent**: search the register and the log for every other place the claim was used.
4. **Decide the correction**: remove, replace or add a visible correction. Do not quietly edit a claim that people have acted on.
5. **Tell who needs to know**: customers who bought on the strength of it, a partner who repeated it, the platform if you were told.
6. **Fix the cause**: add the claim to the register with its status "withdrawn", and change the step that let it through.
7. **Take advice** if there is a complaint, a notice or a risk of a loss to someone: this is the point to speak to a qualified professional.

## What may go into an AI tool

A short written rule protects customers and the business. Classify what you hold.

| Class | Examples | In an AI tool? |
|---------------------------------|----------------------------------------------------|----------------------------------------------------|
| Public | Published pages, price lists, product specifications | Yes |
| Internal | Process notes, draft briefs, voice card, register rows without personal data | Yes, in a tool whose terms you have read and whose data settings you have checked |
| Personal | Names, emails, phone numbers, order details, conversations | Only after removing the personal parts; use synthetic stand-ins |
| Sensitive | Payment details, health information, identity documents, passwords, private keys | Never |

Before you rely on any tool, read its current terms and data settings and record the date. This book makes no claim about what any vendor does with data; check the vendor's own page.

## Prompt: Prepare a one-page approval check

**Prompt (untested in this environment):**

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Here is a draft: [paste]. Here is my register (id, claim, source, date): [paste]. For each factual sentence in the draft, return a table with columns: sentence (quoted), register id or NONE, and whether the register wording matches the sentence exactly (MATCH or DIFFERENT). Do not approve or reject the draft. Check that the table lists every factual sentence, and mark any you are unsure about as UNSURE.
```

This prompt prepares the approver's page. The approver still reads the draft and the register.

## Worked example: moving a late edit back through the check

A hypothetical garden shop's owner approved a guide, then added "free returns within thirty days" in the final edit because a competitor advertised it. No register row existed, because she had not decided the policy. The late edit was caught by her own rule that any added sentence returns to the checker. She then did the real work: decided the returns policy, wrote it down, added the register row and only then published. The claim now matched what the shop would actually do.

## Checklist

- [ ] Roles are written down and separated in time if one person holds them all.
- [ ] Every piece has a tier, and the tier sets the checks.
- [ ] An approval log is kept.
- [ ] A monthly audit samples published pieces against the register.
- [ ] A written rule says what may go into an AI tool.

## Common mistakes

- **Approving a draft that was edited after the check.**
- **Using one process for everything**, which is either too heavy to follow or too light to catch the risky pieces.
- **Fixing the piece and not the cause.**
