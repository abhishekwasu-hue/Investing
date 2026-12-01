# Chapter 5: Offer and Delivery Systems

A one-person business earns or loses margin in the delivery step. The offer defines what the customer buys; the delivery system defines how you produce it each time without reinventing the work. This chapter shows how to design an offer with a repeatable delivery path, and how AI tools fit into that path without taking over the decisions.

## Build the offer from the delivery

Start from the end. Write the deliverable as a list of parts, then estimate the time for each part once you have done it at least three times. Do not estimate from memory before you have a record.

| Deliverable part | Hours (from record) | Can a template handle it? | Can AI draft it? | Owner check |
|---|---|---|---|---|
| Intake questionnaire | | | | |
| Research summary | | | | |
| First draft | | | | |
| Revision round | | | | |
| Final file and handover | | | | |

Parts with high hours, high repetition and low judgement are the first candidates for a template or an AI-assisted step.

## The three offer levels

Most service owners can work with three levels of offer:

- **Entry:** a narrow, fixed deliverable with one revision round.
- **Core:** the standard offer, with defined revisions and a delivery date.
- **Extended:** a larger scope with an explicit schedule and a separate price.

Do not add levels to meet a request. Add a level only when a recurring request shows the need.

## Delivery templates

Each recurring deliverable needs a template with:

- The client intake form, with required fields marked
- The structure of the deliverable, with headings fixed
- An acceptance checklist the client signs off against
- A handover note explaining what was delivered and what is excluded

Templates let an AI tool draft inside a known structure, which makes checking faster.

## Prompt: Draft within a delivery template

**Prompt (untested in this environment):**

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Template structure (use these headings in this order): [paste headings].
Client intake answers (use only these): [paste].
Write the draft for each heading in under the word limit shown. Where an intake answer is missing for a heading, write "INPUT NEEDED: [what is missing]" instead of inventing content.
Do not add services, prices or dates that are not in the intake.
```

## Acceptance checklist

Before any delivery:

- [ ] The intake is complete and the client has confirmed it.
- [ ] Every heading in the template has content or an explicit exclusion.
- [ ] The draft contains no claim without a source or a confirmed input.
- [ ] The number of revision rounds used is recorded.
- [ ] The handover note names what is excluded.

## Hypothetical example

*A hypothetical grant-writing consultant ("Tomasz Wrona", a fictional name) found that his intake call took 90 minutes and the resulting notes were incomplete. He replaced the call with a written intake form of twelve required fields. The following month, intake time fell to 35 minutes in his record of four clients, and the number of follow-up questions after delivery dropped from an average of five to two.*

These figures are from the hypothetical example only.

## Common mistakes

- **Designing the offer before measuring delivery time.**
- **Open-ended revisions.** Set a number and write it down.
- **Templates that nobody updates.** Review each template after every five deliveries.
