# Chapter 16: Search Pages, Social Posts and Content Briefs

Chapter 5 gave four short rules for search and a cadence for posts. This chapter turns them into page and post patterns you can brief, draft with AI inside a fixed structure, check and publish. It also covers what to do with AI-written web content so that it stays useful to a reader. The fictional examples are from Fernbank Print Studio.

## What the search engine's own guidance says

Rely on the search engine's published guidance, not on a tool's claims about ranking. Google's SEO Starter Guide (read on 8 December 2026) says that a good title is "unique to the page, clear and concise, and accurately describes the contents of the page", that a good meta description is "short, unique to one particular page, and includes the most relevant points of the page", that Google does not use the keywords meta tag, that there are "no secrets here that'll automatically rank your site first in Google", and that changes "might take effect in a few hours, others could take several months". Read the current text before you act on any detail here, because guidance changes.

Two practical consequences follow. First, write titles and descriptions for the person who will read them, and make them true to the page. Second, plan for slow results: a search page is a long-term asset and should not be judged after two weeks.

## People-first content and AI drafts

Google's "creating helpful content" guidance (read on 8 December 2026) describes content created "primarily for people, and not to manipulate search engine rankings". It also says that using generative AI "to produce large amounts of text without manual oversight or curation represents little to no effort", and its spam policies cover using automation to produce content mainly to manipulate rankings. The page also suggests telling readers when automation or AI use is not self-evident and they might wonder how the content was made.

For this playbook the lesson is a working rule: **one checked page is worth more than ten generated ones.** Fernbank publishes a small number of pages, each with a named approver, facts from the register and a specific detail only the business could supply, such as the actual cut-off dates. Where an AI tool drafted material, the human edit and the claims check are what make the page the business's own. Decide as a policy whether and how you tell readers about AI assistance, and apply it the same way every time.

## The question page

A question page answers one question from the audience card. Use the same layout every time so that briefs and checks are quick.

| Part | Rule | Fernbank example |
|------------------------------|----------------------------------------------------|----------------------------------------------------|
| Title | Says what the page answers, accurately | "Delivery times and cut-off dates for card orders" |
| Opening answer | The answer in two sentences, before any background | The standard delivery window and how to see the cut-off for a date |
| Detail | Steps, conditions and exceptions, each traced to the register | Stock designs vs personalised; what delays printing |
| Evidence | A real example, number or image you can document | A photo of the packaging used |
| Next step | One action | "Check a date" or "Request a quote" |
| Last checked | The date the facts were last confirmed | Added at publication and updated each review |

The "last checked" line is a small control with a large effect: it tells a reader how fresh the facts are and reminds you to look again. Put the review date in the calendar.

## Brief a page in one sheet

A brief is the prompt's input, written by a person.

1. **Question answered**, in the audience's words.
2. **Reader**: the one audience from Chapter 11.
3. **Facts allowed**, each with a register ID.
4. **Facts missing**, to be gathered, not guessed.
5. **Format**: the page pattern above, with a length range.
6. **Voice**: the voice card (Chapter 9).
7. **Next step** and **approver**.
8. **Date to review**.

If a field cannot be completed, the piece is not ready to be drafted.

## Prompt: Draft a question page from a brief

**Prompt (untested in this environment):**

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Brief: [paste the brief]. Write a question page with these parts in order: Title, Opening answer (two sentences), Detail (numbered steps), Evidence (only from the brief), Next step, Last checked ([date]). Use only the facts listed in the brief. Return it with each factual sentence followed by its [FACT n] mark. If a part cannot be filled from the brief, write [NEEDED: part] and do not fill it. Under 600 words.
```

Check that no sentence in the draft is missing a [FACT n] mark that it needs, and that the title matches what the page answers.

## Titles and descriptions: a before-and-after table

| Weak | Why | Stronger |
|-----------------------------------------|-----------------------------------------------|----------------------------------------------------|
| "Welcome to our shop" | Says nothing about the page | "Personalised cards: options, proofs and delivery" |
| "Best cards, best prices" | Unsupported superlatives; no reader question | "How personalised cards are made and when they arrive" |
| "Home" repeated on several pages | Not unique to a page | A different title on each page |

A title and description do not guarantee any ranking. They are accurate labels that help a reader choose.

## A social post in six parts

Social posts are short, so the structure must be small.

1. **Hook**: the question or the specific detail, in one line.
2. **Substance**: one fact or one step from an approved piece.
3. **Proof**: an image or example you own and can show.
4. **Next step**: one action, or none if the post is for trust only.
5. **Alt text**: a plain description of any image, written for a person who cannot see it.
6. **Log line**: pillar, date, link, claims used.

Post only what you can keep up; Chapter 12 shows the hours. A post that repeats a guide's facts needs the same register rows. A post with a customer's photo needs written permission first (Chapter 17).

## A weekly routine for the small team

| Day | Task | Time budget |
|------------------------------------|----------------------------------------------------|------------------------------|
| Start of week | Check the log: what is due, what was approved | 10 minutes |
| Production day | Brief, draft, check, edit | From the capacity plan |
| Approval day | Approver checks register against the draft | 15 to 30 minutes |
| Publish day | Publish, log, schedule the review date | 15 minutes |
| End of week | Ten-minute measurement review (Chapter 7) | 10 minutes |

These times are suggestions to replace with your own records.

## Worked example: a page that lost a claim

A hypothetical plant nursery drafted a care page with AI help. The check found the sentence "this plant survives any winter". There was no source and the claim was too broad to hold. The owner replaced it with the actual hardiness information from the supplier's data sheet and added the sheet to the register with its date. The page lost a headline and gained a fact a reader could use.

## Checklist

- [ ] Every page has a brief with allowed facts and an approver.
- [ ] Titles and descriptions are accurate and different on every page.
- [ ] Each page shows when its facts were last checked.
- [ ] I decided a policy on telling readers about AI assistance.
- [ ] Social posts have alt text and a log line.

## Common mistakes

- **Publishing many thin pages generated from one prompt.**
- **Copying competitors' claims** instead of confirming your own.
- **Judging search pages after a few weeks.**
