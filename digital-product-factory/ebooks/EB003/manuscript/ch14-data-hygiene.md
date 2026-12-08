# Chapter 14: Data Hygiene Across All 100 Workflows

Every workflow in this book begins with text that you paste into a tool. What you paste decides most of the risk. This chapter gives one set of habits for all 100 workflows, so you do not decide afresh each time. It is general guidance, not legal advice, and it has not been reviewed by a lawyer; the rules that apply to your data depend on where you operate and what you collect. Ask a qualified adviser about personal data duties.

## Three tiers, one label per workflow

Appendix C labels each workflow with a starting tier. You may move a workflow up if your own input is more sensitive than the label assumes.

| Tier | The input is | Before pasting |
|---------|--------------------------------|--------------------------------|
| 1 | Text you wrote or published: product notes, outlines, public wording | Read it once for anything private that slipped in |
| 2 | Internal business information with no personal identifiers: stock counts, anonymised figures, schedules | Remove names of individuals and anything a competitor should not see |
| 3 | May contain personal data, a contract, a money decision or a decision about a person | Replace every identifier with a placeholder (below); use the strongest check on the output |

## Never paste

Passwords and access codes, full card or account numbers, government identity numbers, health information about a person, other people's private messages that you have no permission to share, and anything you are bound by contract not to disclose. If a workflow seems to need these, the workflow is not suitable for a general tool; do the step by hand.

## Check your tool's data setting before the first real input

Different tools handle submitted text in different ways, and the settings change. Read the vendor's own page for your plan, record what it says with the date, and use synthetic text until you have done so. As an example of the wording to look for: on 8 December 2026 the vendor page for one business-tier chat product said "OpenAI won't train on your workspace's data". That sentence says one thing, about training. It does not say where the text is stored, for how long or who at the vendor can read it. Record exactly what your own page says and what it leaves out.

## Redaction walkthrough

Take this invented customer message. Everything in it is made up.

> Hi, this is Priya Rao. My order 48213 arrived damaged. You can reach me on priya.rao@example.com or 555-0142-7788. Please refund to account 12345678 and send the replacement to 14 Lake Road.

For the reply workflow (Chapter 4, workflow 32 or 34) the tool needs the problem, not the person. Replace each identifier with a placeholder and keep a table of what each stands for.

> Hi, this is [PERSON_1]. My order [ORDER_1] arrived damaged. You can reach me on [EMAIL_1] or [PHONE_1]. Please refund to account [ACCOUNT_1] and send the replacement to [ADDRESS_1].

| Placeholder | Real value (kept by you, never pasted) | Why it was replaced |
|----------------|------------------------|-------------------------------|
| [PERSON_1] | the customer's name | Identifies a person |
| [ORDER_1] | the order number | Links to an account; restored by you afterwards |
| [EMAIL_1] | the email address | Contact detail |
| [PHONE_1] | the phone number | Contact detail |
| [ACCOUNT_1] | the account number | Financial detail; never needed to write a reply |
| [ADDRESS_1] | the street address | Identifies a place and a person |

Keep the table in a file only you can open. After the tool drafts a reply, replace the placeholders yourself, and read the reply as the customer will.

## A small residual check

Redaction by eye misses things. After redacting, run a plain text search for patterns that should not remain. Three simple patterns were run on the two versions above.

| Pattern searched | Hits in the original | Hits after redaction |
|----------------------------|-------------------:|---------------------:|
| email | 1 | 0 |
| phone-like digit run | 2 | 0 |
| long number (8+ digits) | 1 | 0 |

A pattern search is a safety net, not a guarantee. It cannot find a name written in words ("Priya Rao"), a street, or an employer, so the read-through is still required. In the example, the names and the address were removed by reading and replacing; the search only confirmed that no email address or long digit run was left behind.

## Where outputs go

Outputs can hold sensitive text too, because the tool repeats what you give it. Save an output only where the input would be allowed to live. Delete scratch copies when the task is done. If a draft goes to a customer, the sent message is the record; keep it, not the whole conversation with the tool.

## Account hygiene

- Use a work account for work text, not a personal one.
- Switch off any sharing or history features you have not decided to use, if the tool offers them. Check on the vendor's page what each does.
- Do not paste into a free tool what you would not post publicly, until you have read its terms.
- When a person leaves, remove their access the same day.

## Prompt for checking a redaction

**Prompt (untested in this environment):**
```
Use synthetic or redacted data only. This text was meant to be redacted before pasting: [paste the redacted text]. List every item that could still identify a person, a business or an account: names, contact details, numbers, addresses, job titles, rare details. Return a table with columns: Item, Reason. If you find none, write NONE FOUND. Do not rewrite the text. If you cannot tell whether an item identifies someone, list it and write UNSURE.
```

**Check:** the tool reads only the redacted text, so it cannot see what you removed. Treat NONE FOUND as "the tool saw nothing", not as "nothing is there", and read the text yourself too.

## Checklist

- Tier label checked for each live workflow, and raised where your input is more sensitive.
- Tool data setting read, recorded with the date, and gaps noted.
- Placeholder table kept apart from the text pasted.
- Pattern search and a read-through done after redacting.
- Outputs saved only where the input could be saved.

## Common mistakes

- Redacting the name and leaving the order number, the email and the street.
- Treating one sentence on a vendor page as a full privacy statement.
- Pasting "just this once" into a personal account.
- Keeping long conversation histories as a filing system.
