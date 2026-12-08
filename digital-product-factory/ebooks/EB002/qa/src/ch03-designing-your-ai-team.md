# Chapter 3: Designing Your AI Team

People who run one-person companies often describe their tools as "my team". That description is useful only if it is precise. A team has roles, each role has an owner, and the owner is accountable for the result. This chapter shows how to define AI-supported roles so that every task has a clear performer, a checker and a standard.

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

A job card becomes the prompt template for the role (Chapter 17 gives filled-in job cards and a prompt structure). Keeping job cards in one document means you can change a rule once and every task inherits it.

## Separate the drafter from the checker

Use different prompts, and ideally different tools or sessions, for drafting and checking. A checker that receives the same context as the drafter may repeat its errors. Give the checker the source documents and the checklist, not the draft's reasoning.

## Logging who did what

Keep a short log for every customer-facing output: date, task, drafter tool and version (if known), checker, changes made, and final approver. You do not need a complex system; a spreadsheet with these columns is enough. The log is your evidence when a client asks what happened.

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
