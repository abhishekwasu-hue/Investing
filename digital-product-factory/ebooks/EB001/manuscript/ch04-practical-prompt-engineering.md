# Chapter 4: Practical Prompt Engineering

A prompt is the instruction you give an AI tool. Good prompts are not clever; they are complete. This chapter shows a simple structure you can reuse for almost any business task, and a set of prompt patterns you can adapt (none of them has been tested in this edition). **Note on testing:** the prompts in this book were drafted for this production run and were not executed against live AI tools in this environment. Run each one on your own examples before relying on it, and record the result.

## The five-part prompt

| Part | What it contains | Example |
|---|---|---|
| **Role** | Who the tool should act as | "You are a customer service assistant for a small hardware shop." |
| **Context** | Facts the tool needs | "Store hours are 9–6, Monday to Saturday. Returns are accepted within 14 days with receipt." |
| **Task** | The exact job | "Reply to the customer message below." |
| **Constraints** | Limits and rules | "Under 120 words. Do not promise refunds. If the question is about a damaged item, say a team member will call." |
| **Format** | How the output should look | "Plain text email with greeting and sign-off." |

You do not need all five parts for every task, but context and constraints matter most. Most poor AI output comes from missing context.

## Keep a business facts sheet

Create one document with your permanent facts: business name, opening hours, services, prices (with date), delivery areas and times, returns policy, team roles and approved phrases. Paste the relevant part into each prompt. This single habit improves output quality more than any clever wording.

## Prompt pattern 1: Rewrite for a specific reader

**Prompt (untested in this environment):**

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
You are an assistant helping a small business owner write clearly.
Rewrite the text below for a customer who is not an expert. Keep every fact unchanged.
Use short sentences. Maximum 150 words. Do not add new information.
If a fact seems missing, list it under "Questions" after the rewrite.

Text:
[paste text]
```

**Input example (hypothetical):** "Our standard lead time is 5–7 working days, subject to stock availability; express options are available at checkout."

**Expected output shape:** a plain rewrite, followed by a Questions line if any fact is missing (for example, "Is the express option charged extra?").

## Prompt pattern 2: Sort and draft replies

**Prompt (untested in this environment):**

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Context: [paste business facts sheet section]
For each customer message below:
1. Label it as one of: PRICING, DELIVERY, RETURNS, COMPLAINT, OTHER.
2. Draft a reply in under 100 words using only the context above.
3. If the context does not answer the question, write "NEEDS HUMAN" and do not draft.
Output as a table with columns: Message number, Label, Draft reply, Flag.

Messages:
1. [message]
2. [message]
```

**Input example (hypothetical):** "Can I get my order delivered on Sunday?" with no Sunday delivery in the facts sheet. **Expected behaviour:** label DELIVERY, flag NEEDS HUMAN.

## Prompt pattern 3: Summarise with citations to your own text

**Prompt (untested in this environment):**

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Summarise the document below in five bullet points for a business owner.
After each bullet, quote the sentence from the document that supports it.
If you cannot find support, write "NOT IN DOCUMENT" instead of guessing.

Document:
[paste text]
```

The quote requirement is important. It lets you verify each point in seconds.

## Prompt pattern 4: Turn a list into a structured table

**Prompt (untested in this environment):**

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Convert the notes below into a table with columns: Date, Customer, Item, Amount, Status.
Do not calculate totals. If a field is missing, write "?" in that cell.

Notes:
[paste notes]
```

## Iterating: the second message matters

Treat the first answer as a draft. Useful follow-ups:

- "Shorter, and remove the apology."
- "Use the same facts, but make it friendlier for a repeat customer."
- "List the assumptions you made."

## A prompt library

Save each prompt that works in a single document with four fields: purpose, prompt text, example input, date last tested and result. Review the library every quarter, because tool behaviour changes.

## Checklist: is my prompt ready?

- [ ] It states the role or purpose.
- [ ] It includes the facts the tool needs, and nothing more sensitive than necessary.
- [ ] It states what the tool must not do.
- [ ] It defines the output format.
- [ ] It tells the tool what to do when information is missing.
- [ ] I have tested it on at least three real examples.

## Common mistakes

- **Vague tasks.** "Improve this" gives unpredictable results; "shorten to 100 words and keep the prices" does not.
- **Missing context.** The tool cannot know your return policy.
- **No "do not guess" rule.** Always tell the tool to flag gaps.
- **Pasting sensitive data casually.** See Chapter 13 before pasting customer records.
