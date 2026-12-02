# Chapter 3: Designing Your AI Team

It is tempting to describe your AI tools as "my team". That description is useful only if it is precise. A team has roles, each role has an owner, and the owner is accountable for the result. This chapter shows how to define AI-supported roles so that every task has a clear performer, a checker and a standard.

## Roles, not tools

Start with functions, not products. A one-person company usually needs these roles:

| Role | Purpose | Typical AI support | Human owner |
|---|---|---|---|
| **Researcher** | Gather and organise information | Summarising sources you supply | You |
| **Drafter** | Produce first versions | Writing, rewriting, formatting | You (approve) |
| **Checker** | Test outputs against rules | Comparing to a checklist, flagging gaps | You (decide) |
| **Administrator** | Records, reminders, filing | Templating, summarising logs | You |
| **Specialist** | Domain tasks such as tax or legal | None for final decisions | Qualified professional |

Notice that the owner is named for every role. The owner is not replaced by any tool.

## Assigning a job card to each role

For each role, write a job card:

- **Purpose:** one sentence.
- **Inputs allowed:** the documents and data the tool may see.
- **Output format:** the fields it must produce.
- **Rules:** what it must not do (for example, "do not invent figures").
- **Escalation:** what it must flag for you.

A job card becomes the prompt template for the role (see *Using AI in Your Small Business*, Chapter 4 for prompt structure). Keeping job cards in one document means you can change a rule once and every task inherits it.

## Separate the drafter from the checker

Use different prompts, and ideally different tools or sessions, for drafting and checking. A checker that receives the same context as the drafter tends to repeat its errors. Give the checker the source documents and the checklist, not the draft's reasoning.

## Logging who did what

Keep a short log for every customer-facing output: date, task, drafter tool and version (if known), checker, changes made, and final approver. You do not need a complex system; a spreadsheet with these columns is enough. The log is your evidence when a client asks what happened.


## Five job cards, filled in

The table above lists the roles. The cards below show how each role looks when written out in full. Adapt the wording to your business; keep the five fields.

**Researcher**

- *Purpose:* organise information from sources I provide, so that I can decide faster.
- *Inputs allowed:* documents, web pages and notes I paste or attach; never client data that has not been redacted.
- *Output format:* a table of findings, each with the source and the exact line it came from.
- *Rules:* do not add facts that are not in the sources; mark gaps as NOT IN SOURCES.
- *Escalation:* flag any two sources that contradict each other.

**Drafter**

- *Purpose:* produce a first version of a document within a delivery template.
- *Inputs allowed:* the template, the brief, the facts sheet.
- *Output format:* the template's own headings, filled.
- *Rules:* do not invent figures, dates, names or commitments; leave a placeholder instead.
- *Escalation:* list every placeholder left unfilled.

**Checker**

- *Purpose:* compare a draft with its sources and checklist, and report every difference.
- *Inputs allowed:* the draft, the source documents, the deliverable checklist (Chapter 6) — not the drafter's notes or reasoning.
- *Output format:* a list of issues, each with its location and the checklist item it fails.
- *Rules:* report; do not rewrite.
- *Escalation:* any issue involving money, dates, legal wording or personal data.

**Administrator**

- *Purpose:* keep records, reminders and filing up to date.
- *Inputs allowed:* the log, the invoice list, the calendar export.
- *Output format:* a weekly admin list with due dates.
- *Rules:* never send, pay or delete; list actions for me to take.
- *Escalation:* anything overdue.

**Specialist (human only)**

- *Purpose:* tax, legal, insurance and other regulated advice.
- *Inputs allowed:* what the professional asks for.
- *Output format:* their written advice.
- *Rules:* AI drafts may help me prepare questions; they never replace the advice.
- *Escalation:* not applicable; this role is the escalation point.

## How each role fails, and the counter-measure

| Role | Typical failure | Counter-measure |
|---|---|---|
| Researcher | Presents a plausible statement with no source. | Require the source line for every finding; delete anything unsourced. |
| Drafter | Fills a gap with an invented figure or promise. | Placeholders, plus the Checker's list of unfilled items. |
| Checker | Agrees with the draft because it shares its context. | Separate session; give only sources and checklist. |
| Administrator | Marks a task done that was only drafted. | Actions are listed for you; the tool never completes them. |
| Specialist | Replaced by a confident AI answer. | Written rule: regulated questions go to a qualified person. |

## A hypothetical example

*A hypothetical independent UX researcher ("Daniel Okafor", a fictional name) set up three roles. The researcher role summarised interview transcripts he supplied; the drafter role produced findings slides; the checker role compared each finding against the transcript quotes and listed any claim without a quote. In his first month, the checker flagged eleven unsupported claims in drafts, which he removed before delivery.*

The eleven figure belongs to this hypothetical example only.

## Checklist

- [ ] I have defined at least three roles with a named owner (me).
- [ ] Each role has a job card with inputs, outputs, rules and escalation.
- [ ] Drafting and checking use separate steps.
- [ ] I keep a log for customer-facing outputs.

## Common mistakes

- **One prompt that does everything.** It is hard to check and hard to fix.
- **Letting the drafter check itself.** Errors will look correct to the same model.
- **No record of approvals.** You will not remember which version went out.
