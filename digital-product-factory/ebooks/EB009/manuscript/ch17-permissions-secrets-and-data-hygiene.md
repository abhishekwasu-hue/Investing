# Chapter 17: Permissions, Secrets and Data Hygiene

**Read this first.** This chapter is general educational guidance prepared with AI assistance. It has not been reviewed by a security specialist, a lawyer or any other licensed professional, and it is not security, legal or data-protection advice. Rules about personal and financial data differ by country and sector, and breach and notification duties can apply to you. If your automation handles personal, health or financial data, or customer logins, take advice from a qualified person before you rely on it. Chapter 8 introduced the credentials rules; this chapter adds a register, a review routine and handling rules.

## Three principles

**Least privilege.** Give each connection only the access its steps need. OWASP's Secrets Management Cheat Sheet, an industry guide for developers, states the principle as "Enforce the principle of least privilege across all secrets infrastructure." In a no-code setting that means a connection that only appends rows to one sheet, not one that can read the whole drive, and a mailbox that can send from one address, not the owner's whole inbox. Whether your tools offer such narrow access varies by product and plan, so read what each connection will be able to do on the screen where you grant it, and record it.

**One home for every secret.** A password, key or token (a **secret**) lives in the place designed to hold it, such as the automation tool's own connection store or a password manager. It does not go in a design card, a sheet, a chat message, an email, a prompt or a screenshot. The OWASP guide makes the same point for developers: secrets should not be hard-coded into files and configuration where they can leak.

**Assume it can leak, and plan the response.** The same guide says rotation "must be triggered immediately upon suspected compromise" (in its words, for automated rotation of secrets). For a small business the plain version is: if a key may have been seen by someone who should not have it, replace it first and investigate afterwards.

## A connection register

List every connection each automation uses, with its owner, what it can do, and when it was last used. Review it on a fixed date. The invented register below was reviewed on 1 December 2026, with a rule written beforehand: a connection idle for 90 days or more is reviewed for removal.

| ID | Connection | Access level | Last used | Days idle | Result |
|-------|--------------------|------------------|---------------|----------:|-----------|
| C1 | Form tool to sheet | Sheet editor | 2026-11-28 | 3 | In use |
| C2 | Sheet to email sender | Mailbox send only | 2026-11-30 | 1 | In use |
| C3 | Old CRM trial (former assistant) | Admin | 2026-06-02 | 182 | Review |
| C4 | Document store | Folder editor | 2026-11-25 | 6 | In use |
| C5 | Calendar | Read only | 2026-09-10 | 82 | In use |
| C6 | AI service key | Usage-limited key | 2026-11-29 | 2 | In use |
| C7 | Payments dashboard | Read only | 2026-08-15 | 108 | Review |

The days idle are computed from the review date: C3 last used 2 June 2026 is 182 days idle; C7, 15 August, is 108; C5, 10 September, is 82 and stays for now (it will cross 90 days on 9 December unless it is used). Two of seven connections are flagged: C3, an old trial that still holds full admin access under the name of a former assistant, and C7. The register shows the real risk: the most dangerous connection in the list is not the busy one but the forgotten one. For C3, the owner removes the connection in the issuing service, not only in the automation tool, and records the date.

## What never goes where

| Never put this | In here | Do this instead |
|---|---|---|
| Passwords, keys, tokens | Design cards, sheets, chat, prompts, screenshots, emails | Use the tool's connection store or a password manager |
| Full customer records | A prompt to an AI service | Redacted or synthetic examples; send identifiers and amounts only when the step needs them |
| Full personal data | A run log | Record identifiers; keep the data in the source |
| Live keys | A "test" copy | Use a separate test account or test data |
| Admin logins | Day-to-day connections | A named account with narrower rights |

**Screenshots and shared examples.** A screenshot of a flow, a log or an error can contain a key, a customer's name, an email address or a link that grants access. Before sharing one, enlarge it and read every line; crop it; black out the rest. Treat a screenshot posted in a group chat as published.

**Prompts.** Never tell a reader, a colleague or yourself to paste a real customer record into an AI tool to "see if it works". Test with synthetic records first. Whether and how a given AI service stores or learns from what you send depends on the provider and the plan; read that service's own current terms before sending anything real, and keep a dated note of what you read. This book does not state any provider's data practices.

## People coming and going

| Event | Actions |
|---|---|
| New helper joins | Create their own named account with the narrowest role; do not share the owner's login |
| Helper leaves | Remove their access in each service the same day; reassign ownership of each automation they owned; review the connections they created and replace any secret they could see |
| Tool or service is no longer used | Remove the connection in the issuing service; record the date in the register |
| Key may have been exposed | Replace it first; update the stored connection; check each service's own activity or usage view for use you do not recognise; record what happened |

## Prompt: review a redacted register

**Prompt (untested in this environment):**

```
Input safety: use synthetic or redacted text only. Do not include any password, key, token, link that grants access, name or contact detail. Use short labels such as C1 and C2.
Below is a connection register with columns: ID, access level, last used date, owner role. Today's date is [date]. For each row, compute the days idle and show the arithmetic. List each row idle for [number] days or more, and each row whose access level is wider than its stated use. Return a table with columns: ID, days idle, concern in one line. Mark any row with a missing date as MISSING. Do not suggest tools. Register: [paste]
```

## Hypothetical example

*A hypothetical tuition centre ("Learn Path", a fictional name) shared a screenshot of a failing flow in a parents' group to ask for help. A parent noticed that the screenshot showed a link that opened the centre's enquiry sheet without a login. The centre replaced the link, changed its sharing settings to named people, and added a rule to the design card: every screenshot is read at full size and cropped before it leaves the office.*

## Checklist

- [ ] Every connection has an owner, a stated purpose and the narrowest access that works.
- [ ] No secret appears in any card, sheet, prompt, chat or screenshot.
- [ ] The register is reviewed on a fixed date with a written idle-days rule.
- [ ] Leavers' access is removed on the day, in each service.
- [ ] Test runs use test accounts and synthetic records.
- [ ] A qualified person has been asked about any personal, health or financial data.

## Common mistakes

- **Sharing the owner's admin login "just for now".**
- **Posting a screenshot without reading it at full size.**
- **Removing a connection from the tool but not from the service that issued it.**
