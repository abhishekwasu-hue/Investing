# Chapter 13: Data Privacy and Security

Every time you paste text into an AI tool, you are making a decision about data. This chapter gives general educational guidance on handling customer, employee and business information when using AI. It is not legal advice. Privacy law differs by country and by sector, and it changes; take advice from a qualified professional for your jurisdiction, especially for health, financial or children's data.

## Classify your data

| Class | Examples | Default rule for AI tools |
|---|---|---|
| **Public** | Published product descriptions, public opening hours | Allowed, subject to the tool's terms |
| **Internal** | Internal SOPs, price lists not yet public | Only in a business-approved tool with data-use controls checked |
| **Personal** | Customer names, phone numbers, addresses, order histories | Remove identifiers first, or do not use AI |
| **Sensitive or regulated** | Health information, payment card data, government ID numbers, bank account details, passwords | Do not paste into general AI tools |

When in doubt, treat data as the stricter class.

## Redaction before you paste

Replace identifiers with placeholders before using any tool:

- "Ms. Anita Rao, +1 555 0100, 12 Park Lane" becomes "[CUSTOMER_1], [PHONE], [ADDRESS]".
- Order numbers become "[ORDER]" unless the tool needs them to match.
- Account numbers and card numbers are removed entirely.

Redact in a copy of the file, never in the original.

## Vendor settings checklist

- [ ] I have read the vendor's data-use and retention terms on its own website, dated when I read them.
- [ ] Model training on my inputs is turned off, if the vendor offers that setting and my business requires it.
- [ ] Team accounts are used for business work, not personal accounts.
- [ ] Shared links, chat histories and exported files are reviewed for personal data before sharing.
- [ ] Former staff access is removed on leaving.

## Access and account security

- Use a password manager and unique passwords for AI accounts.
- Turn on two-factor authentication where offered.
- Do not share one login among several people.
- Store prompt libraries without credentials or customer data.

## Staff rules (one page, signed)

1. Which tools are approved for business use.
2. Which data classes may be pasted into each tool.
3. The redaction rule.
4. What to do if personal data is pasted by mistake: tell the owner the same day and note the tool and the time.
5. Who to contact with a question.

## Prompt: Find personal data before you share a file

**Prompt (untested in this environment):**

```
Scan the text below for personal data: names, phone numbers, email addresses, postal addresses, account numbers, ID numbers, dates of birth.
Return a list of each item with its line number and a suggested placeholder. Do not return the original values in full; show only the first two characters followed by asterisks.
Text (already redacted of sensitive data before pasting; this scan is a second check only): [paste]
```

Scanning with AI is a helper, not a guarantee, and it is not a reason to paste unredacted sensitive data into an unapproved tool. Redact the obvious identifiers by hand first, use only a tool whose data terms you have checked, and read the output yourself.

## Hypothetical example

*A hypothetical clinic-supplies company discovered that a staff member had pasted a list of 30 customer names and phone numbers into a personal chat account. The owner recorded the incident, removed the chat history where the tool allowed it, informed the affected customers as required by the applicable rules (checked with an adviser), and added a redaction step to the staff rules. This example is hypothetical; the response steps are general guidance, not legal advice.*

## Checklist

- [ ] Each data class is named in our staff rules.
- [ ] Redaction happens before any personal data is pasted.
- [ ] Vendor data terms were read and dated.
- [ ] An incident route is written down.

## Common mistakes

- **Using personal accounts for business data.**
- **Assuming "private" mode means no data is kept.** Read the vendor's definition.
- **Forgetting that screenshots and exported chats contain personal data.**
