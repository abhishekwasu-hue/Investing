# About this edition

This is the Version 2.1 premium edition of *Using AI in Your Small Business*. It is written for owners and managers of small businesses who want to use AI in everyday work: replies, drafts, sorting, summaries, bookkeeping support and simple automation.

Version 2.1 adds learning objectives, takeaways and assignments to every chapter; visual learning diagrams; practical tutorials for common tools (Appendix A); hypothetical case studies (Appendix B); and team adoption with AI error handling (Appendix C). The organised prompt library, the printable business workbook, the 90-day planner and the editable toolkit are companion files in the same package.

## How to read the colour system

::: {.objectives}
::: {.box-title}
Learning objectives
:::

Gold: what you will be able to do by the end of the chapter.
:::

::: {.takeaway}
::: {.box-title}
Key takeaways
:::

Green: the points to keep. Green examples show practical outcomes.
:::

::: {.prompt}
::: {.box-title}
Prompt
:::

Purple: copy-ready AI prompts. Each is marked tested or untested.
:::

::: {.tip}
::: {.box-title}
Tip
:::

Orange: implementation guidance and practical tips.
:::

::: {.warning}
::: {.box-title}
Warning
:::

Red: risks, warnings and common mistakes.
:::

## Testing status of this edition

Prompts in this edition have **not** been run against live AI services by the author. Each prompt is marked untested in the book and in the prompt library. Record your own test results with the Prompt Testing Tracker in the toolkit.

## Hypothetical examples

Names of people and businesses in examples are fictional. Figures in examples are illustrative. Real-world figures are cited only from the sources listed in the References, with their limitations.

# Copyright and disclaimer

Copyright © 2026 Sharayu Gaigole. All rights reserved. No part of this publication may be reproduced for resale. Personal use of the templates in this book is permitted.

This book provides general educational guidance. It is not legal, tax, accounting, financial or investment advice. Prices and tool features are dated snapshots that must be checked on vendor websites. Trademarks belong to their owners; mention of a tool does not imply endorsement.

*Author: Sharayu Gaigole.*


::: {.part-royal}
# Chapter 1: Understanding AI

::: {.chapter-tag}
PART I · CHAPTER 1
:::

::: {.objectives}
::: {.box-title}
Learning objectives
:::

- Explain in plain words what AI can and cannot do for a small business.
- Apply the draft, check, decide cycle to any task.
- Name the three most common AI risks in daily work.
:::


Many small business owners do not need a definition of artificial intelligence. They need to know what it can do for a Tuesday afternoon with a backlog of customer emails, a supplier invoice that does not match the purchase order, and a social media calendar that never gets filled. This chapter gives you the working model you will use for the rest of the book.

## What "AI" means in this book

In this book, AI means software that can read, write, summarise, classify, predict or generate content based on patterns learned from large amounts of data. The tools you are most likely to use are:

- **Chat assistants** (for example ChatGPT, Claude, Gemini, Microsoft Copilot), which take text or files as input and return text.
- **AI features inside tools you already use**, such as email, spreadsheet, customer relationship management (CRM), accounting and design software. Many now include summarising, drafting or suggestion features.
- **Automation tools** that connect apps and can call an AI model in the middle of a workflow (covered in Chapter 12).

AI is not a single product, and it is not a person. It does not know your business unless you give it information. It can produce confident-sounding text that is wrong. Both facts shape every good practice in this book.

## The four things AI does well for a small business

1. **Turns rough input into a first draft.** A list of product features becomes a product description. Meeting notes become an action list.
2. **Sorts and labels.** Hundreds of enquiries can be tagged as "pricing", "delivery", "complaint" or "spam" for review.
3. **Explains and summarises.** A 40-page supplier contract can be summarised so you know which clauses to read yourself.
4. **Reformats.** A spreadsheet export becomes a clean table; a long document becomes three bullet points and a one-paragraph email.

## Where AI is unreliable

- **Facts and figures.** Language models can invent dates, statistics, product specifications and legal references. Always check numbers against a source you trust.
- **Your private context.** The tool does not know last quarter's sales unless you supply them, and you must decide what data is safe to share (see Chapter 13).
- **Judgement and accountability.** Pricing, hiring, refunds, credit decisions and legal wording need a human owner.
- **Changing products.** Tool features, plans and data-use terms change. Treat any price or feature you read in a book, including this one, as a dated snapshot.

## The working rule: draft, check, decide


![Figure 1.1 — Every AI task in this book follows draft, check, decide. Conceptual diagram.](diagrams/04-draft-check-decide.svg)

Every AI task in this book follows three steps:

| Step | Who does it | Example |
|---|---|---|
| **Draft** | AI | Writes a reply to a customer complaint |
| **Check** | You or a colleague | Confirms the refund amount and the policy wording |
| **Decide** | You | Sends the reply, or changes it first |

Write the "check" step into your process. Without it, an error may first be noticed by a customer, which is the most costly place to find it.

## A hypothetical example (not a real business)

*Priya runs a three-person online shop selling handmade candles. Each week she receives around 60 customer emails. Before using AI she spent about two hours per week sorting them. She tried a chat assistant with a simple instruction: "Sort these emails into five categories and draft a reply for each." The categories were correct for about 9 in 10 emails she checked by hand. The drafted replies quoted a shipping time that was out of date, so she added the current shipping policy to every request. The result she now uses: sorting takes about 30 minutes, and every reply is checked before sending.*

This example is hypothetical. Priya's figures are illustrative; measure your own results as described in Chapter 14.

## What the research says about adoption, and what it does not say


![Figure 1.2 — Share of 2,121 small businesses using AI by function. Bookipi 2026, self-reported, collected October 2025. Verified primary source.](diagrams/11-chart-function-use.svg)

- The Federal Reserve Bank of San Francisco's 2026 brief on its 2024 Small Business Credit Survey reports that **nearly 40% of respondents** said they were using or planning to use AI. The brief describes this as a qualitative baseline from survey respondents, not a weighted estimate for all small businesses.
- A 2026 survey by Bookipi of 2,121 small businesses in 17 industries, collected in October 2025, found the highest use in marketing (36.2%) and customer service (36.1%), and lower use in finance (16.4%), inventory (10.9%) and HR (6.4%). It is a self-reported survey, and the sample is not stated to be representative of all small businesses.

Among the owners surveyed, use was concentrated in a few functions. These are self-reported survey results from respondents; they say nothing certain about your sector, and they do not show that AI will improve your profit. Chapter 14 explains how to measure that for yourself.

::: {.checklist}
::: {.box-title}
Implementation checklist
:::


- [ ] I can name the one business task I want AI to help with first.
- [ ] I know which tool I will use, and I have read its data-use terms.
- [ ] I know who in my business checks AI output before it reaches a customer, supplier or bank.
- [ ] I will not paste customer personal data, passwords or confidential contracts into a tool until I have confirmed that is allowed.
- [ ] I will record the time the task takes before and after AI use.

:::

::: {.warning}
::: {.box-title}
Warning: common mistakes
:::


- **Starting with the most ambitious task.** Begin with a repetitive, low-risk task you already understand.
- **Treating the first answer as final.** Ask for a revision, or give the tool your own examples.
- **Trusting tool claims without a test.** Run the task on five real examples before you rely on it.

:::

::: {.endmatter}
::: {.takeaway}
::: {.box-title}
Key takeaways
:::

- AI drafts quickly, but it cannot know your business or be accountable for a result.
- Every output that reaches a customer, supplier or bank needs a named human check.
- Adoption figures show where others use AI, not whether it pays off for you; Chapter 14 shows how to measure that.
:::

::: {.assignment}
::: {.box-title}
Practical assignment
:::

Pick one repetitive task you did this week. Write it as a one-line brief, run it through a chat assistant on a synthetic example, and list every statement in the output that needs a source before you could use it.
:::
:::
:::


::: {.part-royal}
# Chapter 2: Business Readiness Assessment

::: {.chapter-tag}
PART I · CHAPTER 2
:::

::: {.objectives}
::: {.box-title}
Learning objectives
:::

- Score your recurring tasks on four factors.
- Identify the data and records you need before starting.
- Set one measurable goal with a baseline.
:::


Before you buy a tool or write a prompt, you need an honest picture of how your business works today. This chapter gives you a short assessment that takes about an hour. It shows where AI could help, where it would add risk, and what must be fixed first.

## Step 1: List your recurring tasks

Write down every task that happens more than once a month. Include small ones. A typical list for a small service business might include: answering enquiries, sending quotes, chasing unpaid invoices, posting on social media, updating a stock sheet, preparing a weekly report, and writing job descriptions.

For each task, record:

- **Frequency** (daily, weekly, monthly)
- **Time taken** per occurrence (give a first estimate now; the measured baseline in Step 5 takes two weeks)
- **Who does it**
- **What goes wrong** when it is done badly
- **Whether it involves customer, staff or financial data**

## Step 2: Score each task


![Figure 2.1 — The four scoring factors and the profile of a good first task. Conceptual diagram.](diagrams/01-readiness-factors.svg)

Score each task from 1 to 5 on these four factors.

| Factor | Score 1 | Score 5 |
|---|---|---|
| Time spent | Rare, minutes | Frequent, hours per week |
| Repeatability | Different every time | Same structure each time |
| Error cost | Mistakes are harmless | Mistakes cost money, reputation or legal exposure |
| Data sensitivity | Public information only | Personal, financial or confidential data |

A useful first AI task scores **high on time and repeatability, and low on error cost and data sensitivity**. The rules in 'What the score means' define this exactly. Tasks scoring high on sensitivity and error cost are not forbidden, but they need a stricter review process and should not be your first use of AI.

## Step 3: Check your data and records

AI tools work best with clean, accessible information. Ask:

- Are customer names, product names and prices stored in one place, or spread across notebooks, chats and personal phones?
- Is your product or service information written down in a current document?
- Do you have a standard reply for common questions, such as delivery times and returns?
- Can you export your sales, inventory or booking data as a spreadsheet or CSV file?

If the answer to most of these is "no", your first project is a simple information document, not an AI tool. A one-page "business facts" sheet (see the template in Chapter 4) is often the most valuable first step.

## Step 4: Check your readiness for responsibility

Answer these questions honestly:

1. Who approves an AI-drafted message before it is sent?
2. Who is responsible if an AI-generated quote contains an error?
3. Do you know which of your tools store data outside your country, and what their terms say?
4. Do you have a backup of key business records?
5. Do your staff know what they may and may not paste into an AI tool?

If you cannot answer questions 1, 2 or 5, write those answers down before using AI for customer-facing work.

## Step 5: Set one measurable goal

A goal such as "use AI more" cannot be measured. A usable goal looks like this:

- "Reduce the time to answer routine enquiries from about 20 minutes to under 8 minutes, with no increase in complaints, within six weeks."
- "Produce a weekly sales summary in 15 minutes instead of 90 minutes, checked against the till totals."

Your goal should name the task, the current baseline, the target, the check and the deadline. Baselines come from Step 1; if you have none, measure for two weeks first.

::: {.example}
::: {.box-title}
Practical example (hypothetical)
:::


*A hypothetical bakery, "Hearth & Crumb", with four staff, scored its recurring tasks. Weekly supplier order emails scored high on time (4), high on repeatability (5), low on error cost (2) and low on sensitivity (2). The bakery's chosen first task was drafting supplier order emails from a standard template, with the owner checking quantities before sending. Monthly staff rostering scored high on sensitivity, so it was deferred.*

:::

## What the score means

Score each task on the four factors (1–5). Note the direction: for **time spent** and **repeatability**, a higher score is better. For **error cost** and **data sensitivity**, a higher score is worse. Do not add the four numbers together; they do not measure the same thing. Apply the rules below **in order**. The first rule that matches decides, and every combination of scores falls under one rule.

| Order | Rule (scores as defined above) | Decision |
|---|---|---|
| 1 | Data sensitivity is 4 or 5, **or** error cost is 4 or 5 | Not a first task. Deal with the data or the error risk first (Chapter 13), then review the task design |
| 2 | Time ≥ 4 **and** repeatability ≥ 4 **and** error cost ≤ 2 **and** sensitivity ≤ 2 | Strong first task. Start it in the 90-day plan |
| 3 | Time ≥ 3 **and** repeatability ≥ 3 **and** error cost ≤ 3 **and** sensitivity ≤ 3 | Possible first task, only with a written review step and a named checker |
| 4 | Anything else (for example, time or repeatability of 2 or less) | Weak first task. Choose one that repeats more often or takes more time |

Worked check: a task scored time 4, repeatability 4, error cost 2, sensitivity 2 matches rule 2. A task scored time 4, repeatability 4, error cost 3, sensitivity 1 fails rule 2 (error cost is above 2) and matches rule 3. A task scored time 5, repeatability 5, error cost 1, sensitivity 4 matches rule 1 before any other rule is considered.

Two readiness gaps block any task whatever its score: no written procedure, and no one named to check the output. Fix those before choosing a tool.

## Readiness checklist

- [ ] I have listed at least 10 recurring tasks.
- [ ] I have scored my top five tasks on the four factors.
- [ ] I have one task with a high score for time and repeatability, and a low score for error cost.
- [ ] My product, price and policy information is written in one current document.
- [ ] I have named a person who checks AI output before it reaches a customer.
- [ ] I have a baseline measurement for the task I chose.

::: {.warning}
::: {.box-title}
Warning: common mistakes
:::


- **Choosing by excitement.** The most exciting task is often the riskiest.
- **Skipping the baseline.** Without a starting figure you cannot tell whether AI helped (see Chapter 14).
- **Assuming clean data.** Inconsistent records produce inconsistent AI output.

:::

::: {.endmatter}
::: {.takeaway}
::: {.box-title}
Key takeaways
:::

- A good first task has high time and repeatability, and low error cost and data sensitivity.
- Your data must be findable before any tool can use it.
- A goal without a baseline cannot show whether AI helped.
:::

::: {.assignment}
::: {.box-title}
Practical assignment
:::

Score your five most frequent tasks on the four factors. Choose one for the 90-day plan and write its baseline measure, using two weeks of timing.
:::
:::
:::


::: {.part-royal}
# Chapter 3: Choosing AI Tools

::: {.chapter-tag}
PART I · CHAPTER 3
:::

::: {.objectives}
::: {.box-title}
Learning objectives
:::

- Use four questions to narrow the tool categories.
- Record price, data terms and exit options with a date.
- Run a fair five-task trial before choosing.
:::


There are hundreds of AI tools aimed at small businesses, and their names, plans and features change often. This chapter does not recommend a single product. It gives you a method for choosing, and a short list of what to verify on the vendor's own site on the day you decide.

## The four questions


![Figure 3.1 — From four questions to a tool category. Conceptual diagram.](diagrams/02-tool-selection.svg)

Before you compare products, answer these:

1. **What task is this tool for?** Write the task in one sentence from Chapter 2.
2. **What data will I put into it?** Public text only, internal documents, customer personal data, or financial records?
3. **Who will use it?** One owner, a team, or customers through a chatbot?
4. **What must it connect to?** Email, spreadsheet, accounting, shop platform or nothing?

Your answers narrow the field quickly. A tool for drafting public social posts has different requirements from one that handles customer records.

## Tool categories

| Category | Typical use | What to check |
|---|---|---|
| General chat assistant | Drafting, summarising, research questions, reformatting | Data-use and training settings, file upload limits, team admin controls |
| AI inside existing software | Summaries and suggestions inside your email, CRM or spreadsheet | Whether it is included in your current plan or costs extra |
| Customer chat or helpdesk AI | Answers customer questions from your help content | Source control, escalation to humans, data storage location |
| Automation platform | Connecting apps and calling AI in a workflow | Pricing by task or by operation, error handling, logs |
| Specialist tool | Accounting, design, scheduling, invoicing | Local tax and regional support, export options |

## Pricing: what to record and verify

Prices and plan names change. The figures below were rechecked on the vendors' official pages on 2 December 2026. They are a dated snapshot, not a current price list. Confirm them on the day you buy:

- **ChatGPT Business** (OpenAI Help Center and pricing page): Standard seat USD 25 per user per month, or USD 20 per user per month billed annually. Premium seat USD 125 monthly or USD 100 annually. The help centre says pricing "may vary depending on your country and currency type". The two official pages disagree on the minimum: the help centre says a workspace can start with one paid seat, while the pricing page says plans are available "starting at 2 users". Check this with the vendor before you plan a team.
- **Claude Team** (Anthropic): Standard seat \$25 per seat per month, or \$20 billed annually. Premium seat \$125 monthly or \$100 annually. The pricing page says "For teams of 2 to 150". The pricing page shows a bare "\$" symbol for Team and does not state a currency code; treat the currency as unconfirmed until you see it at checkout.

Record for each tool:

- The price per user, per month, in your currency, on the date you check
- Any seat minimum
- Whether the price includes tax (check the checkout page, not only the price page)
- Usage limits or credit charges, if any
- The date you checked and the URL

## Data-use checklist (verify on the vendor page)

- [ ] Does the vendor use my inputs to train its models by default? (On 2 December 2026 the ChatGPT Business pricing page listed "No training on your business data by default" and the Claude pricing page listed "No model training on your content by default" for Team. Re-check on the day you buy, and check any opt-out setting.)
- [ ] Where is data stored, and for how long?
- [ ] Can I delete my data, and how?
- [ ] Does the business plan provide an admin console, user removal and audit logs?
- [ ] Does the vendor sign a data processing agreement if I need one? (Ask a qualified adviser if you are unsure of your obligations.)

## How to run a fair trial

1. Pick one task and three to five real examples from your records. Remove or replace personal data.
2. Write the same instruction for every tool you test (use the prompt in Chapter 4).
3. Score each output for accuracy, completeness, tone and time, using a 1–5 scale.
4. Record the total time, including your checking time.
5. Choose the tool with the best accuracy-to-effort result, not the most features.

**Trial note:** the scoring above is a method, not a result. This book does not report trial scores for specific products, because the author has not run this trial on them. Your own scores, on your own examples, are the ones that count.

## Comparison worksheet

| Criterion | Tool A | Tool B | Notes |
|---|---|---|---|
| Task fit (1–5) | | | |
| Accuracy on my examples (1–5) | | | |
| Time per task incl. checking (minutes) | | | |
| Price per user per month (date checked) | | | |
| Data-use default and opt-out | | | |
| Admin controls for my team | | | |
| Export and exit (can I take my data out?) | | | |

::: {.warning}
::: {.box-title}
Warning: common mistakes
:::


- **Buying for a future task.** Start with the current one.
- **Choosing by brand alone.** A well-known tool can be the wrong fit for your data rules.
- **Signing up for several tools at once.** Test one at a time so you know what worked.
- **Ignoring exit costs.** Check how you would export your prompts, documents and history.

:::

::: {.endmatter}
::: {.takeaway}
::: {.box-title}
Key takeaways
:::

- Start from the task and the data, not from the brand.
- Read the vendor's own data terms and price page on the day you decide, and record the date.
- The trial on your own examples outranks any comparison table, including this one.
:::

::: {.assignment}
::: {.box-title}
Practical assignment
:::

Complete the comparison worksheet for two tools in the business toolkit. Include the date you read each price and data term, and the trial score for five synthetic tasks.
:::
:::
:::


::: {.part-royal}
# Chapter 4: Practical Prompt Engineering

::: {.chapter-tag}
PART I · CHAPTER 4
:::

::: {.objectives}
::: {.box-title}
Learning objectives
:::

- Build prompts from five parts: role, context, task, constraints, format.
- Write a prompt that states what to do when information is missing.
- Keep a prompt library with test records.
:::


A prompt is the instruction you give an AI tool. Good prompts are not clever; they are complete. This chapter shows a simple structure you can reuse for almost any business task, and a set of prompt patterns you can adapt (none of them has been tested in this edition). **Note on testing:** the prompts in this book were written as templates and have not been run against live AI tools by the author. Run each one on your own examples before relying on it, and record the result.

## The five-part prompt


![Figure 4.1 — The five-part prompt structure, with an example. Conceptual diagram.](diagrams/03-prompt-structure.svg)

| Part | What it contains | Example |
|---|---|---|
| **Role** | Who the tool should act as | "You are a customer service assistant for a small hardware shop." |
| **Context** | Facts the tool needs | "Store hours are 9–6, Monday to Saturday. Returns are accepted within 14 days with receipt." |
| **Task** | The exact job | "Reply to the customer message below." |
| **Constraints** | Limits and rules | "Under 120 words. Do not promise refunds. If the question is about a damaged item, say a team member will call." |
| **Format** | How the output should look | "Plain text email with greeting and sign-off." |

You do not need all five parts for every task, but context and constraints matter most. Missing context is a common cause of poor output.

## Keep a business facts sheet

Create one document with your permanent facts: business name, opening hours, services, prices (with date), delivery areas and times, returns policy, team roles and approved phrases. Paste the relevant part into each prompt. This single habit improves output quality more than any clever wording.

## Prompt pattern 1: Rewrite for a specific reader

::: {.prompt}
::: {.box-title}
Copy-ready prompt — untested in this environment
:::

```
You are an assistant helping a small business owner write clearly.
Rewrite the text below for a customer who is not an expert. Keep every fact unchanged.
Use short sentences. Maximum 150 words. Do not add new information.
If a fact seems missing, list it under "Questions" after the rewrite.

Text:
[paste text]
Use synthetic or redacted data only: remove names, contact details and account numbers first.
```
:::


**Input example (hypothetical):** "Our standard lead time is 5–7 working days, subject to stock availability; express options are available at checkout."

**Expected output shape:** a plain rewrite, followed by a Questions line if any fact is missing (for example, "Is the express option charged extra?").

## Prompt pattern 2: Sort and draft replies

::: {.prompt}
::: {.box-title}
Copy-ready prompt — untested in this environment
:::

```
Context: [paste business facts sheet section]
For each customer message below:
1. Label it as one of: PRICING, DELIVERY, RETURNS, COMPLAINT, OTHER.
2. Draft a reply in under 100 words using only the context above.
3. If the context does not answer the question, write "NEEDS HUMAN" and do not draft.
Output as a table with columns: Message number, Label, Draft reply, Flag.

Messages:
1. [message]
2. [message]
Use synthetic or redacted data only: remove names, contact details and account numbers first.
Mark any statement you cannot match to the input above as NOT IN INPUT.
```
:::


**Input example (hypothetical):** "Can I get my order delivered on Sunday?" with no Sunday delivery in the facts sheet. **Expected behaviour:** label DELIVERY, flag NEEDS HUMAN.

## Prompt pattern 3: Summarise with citations to your own text

::: {.prompt}
::: {.box-title}
Copy-ready prompt — untested in this environment
:::

```
Summarise the document below in five bullet points for a business owner.
After each bullet, quote the sentence from the document that supports it.
If you cannot find support, write "NOT IN DOCUMENT" instead of guessing.

Document:
[paste text]
```
:::


The quote requirement is important. It lets you verify each point in seconds.

## Prompt pattern 4: Turn a list into a structured table

::: {.prompt}
::: {.box-title}
Copy-ready prompt — untested in this environment
:::

```
Convert the notes below into a table with columns: Date, Customer, Item, Amount, Status.
Do not calculate totals. If a field is missing, write "?" in that cell.

Notes:
[paste notes]
Use synthetic or redacted data only: remove names, contact details and account numbers first.
```
:::


## Iterating: the second message matters

Treat the first answer as a draft. Useful follow-ups:

- "Shorter, and remove the apology."
- "Use the same facts, but make it friendlier for a repeat customer."
- "List the assumptions you made."

## A prompt library

Save each prompt that works in a single document with four fields: purpose, prompt text, example input, date last tested and result. Review the library every quarter, because tool behaviour changes.

::: {.checklist}
::: {.box-title}
Implementation checklist
:::


- [ ] It states the role or purpose.
- [ ] It includes the facts the tool needs, and nothing more sensitive than necessary.
- [ ] It states what the tool must not do.
- [ ] It defines the output format.
- [ ] It tells the tool what to do when information is missing.
- [ ] I have tested it on at least three real examples.

:::

::: {.warning}
::: {.box-title}
Warning: common mistakes
:::


- **Vague tasks.** "Improve this" gives unpredictable results; "shorten to 100 words and keep the prices" does not.
- **Missing context.** The tool cannot know your return policy.
- **No "do not guess" rule.** Always tell the tool to flag gaps.
- **Pasting sensitive data casually.** See Chapter 13 before pasting customer records.

:::

::: {.endmatter}
::: {.takeaway}
::: {.box-title}
Key takeaways
:::

- Missing context causes most poor output; the facts sheet solves it.
- Tell the tool what to do when it does not know. Ask it to flag gaps.
- A prompt is only reliable after it has been tested on several real examples and recorded.
:::

::: {.assignment}
::: {.box-title}
Practical assignment
:::

Rewrite one prompt you use. Add the five parts and a 'do not guess' rule. Run both versions on three synthetic examples and record which output needed fewer corrections.
:::
:::
:::


::: {.part-emerald}
# Chapter 5: AI Market Research

::: {.chapter-tag}
PART II · CHAPTER 5
:::

::: {.objectives}
::: {.box-title}
Learning objectives
:::

- Organise public and internal sources into one research register.
- Use AI to group evidence without inventing counts.
- Turn research into one testable gap statement.
:::


Market research for a small business means answering three questions: who buys from you, what they are comparing you with, and what they are willing to pay. AI can help you gather and organise public information quickly. It cannot replace direct customer conversations, and it can invent facts if you let it. This chapter shows how to use AI for research while keeping every claim traceable.

## The research rule for this chapter

**No source, no claim.** Every market fact you use must have a link or document you have opened and read yourself. AI summaries are a way to find and organise sources, not a source.

## Step 1: Define the question

Write one question before you start. Examples:

- "Which three competitors appear first when a local customer searches for my service?"
- "What do customers in my category complain about most in public reviews?"
- "Is there a gap in price or delivery time I can fill?"

## Step 2: Gather public sources yourself

Use these sources, in this order:

1. **Your own records:** enquiries, reviews, returns, support emails from the last six months.
2. **Competitor websites and listings:** price, delivery terms, features, guarantees. Save a dated screenshot or PDF.
3. **Public reviews:** read at least 20 reviews of each competitor, both positive and negative. Record the recurring themes.
4. **Trade bodies, government statistics and industry reports:** check the publication date and sample.
5. **Direct customer questions:** a short survey of five to ten past customers.

Record each source in a table: source name, URL, date you accessed it, the claim, and whether you verified it.

## Step 3: Use AI to organise, not to invent

::: {.prompt}
::: {.box-title}
Copy-ready prompt — untested in this environment
:::

```
I have pasted the text of 20 customer reviews for a competitor below.
Task: group the reviews by theme (for example: price, delivery speed, staff, product quality).
For each theme, give a count of reviews that mention it, and quote one short phrase from a review.
Do not estimate counts if you cannot count them; say "cannot count" instead.
Do not add any information that is not in the reviews.

Reviews:
[paste reviews]
Use synthetic or redacted data only: remove names, contact details and account numbers first.
Return the answer as short labelled sections, in plain text.
```
:::


**Hypothetical input and output:** if 9 of 20 reviews mention delivery, the output should show a count of 9 and quote a phrase from one of those reviews. You then check the count yourself.

## Step 4: Build a competitor comparison

| Competitor | Price and date read | Delivery or response | Recurring complaint (count) | Source and date |
|---|---|---|---|---|
| Competitor A | | | | |
| Competitor B | | | | |
| My business | | | | |

Fill every cell from a source you have opened. Leave blank any cell you cannot verify and mark it "unknown".

## Step 5: Identify a gap

A gap is a need that customers express and that competitors do not meet well. It is not an opinion about what you think customers want. Write the gap as a sentence:

> "Customers in [segment] repeatedly complain about [problem] when they buy from [competitors]; [my business] can address it by [specific change], which I can test by [measure]."

::: {.example}
::: {.box-title}
Practical example (hypothetical)
:::


*A hypothetical home-cleaning company reviewed 40 public reviews from three local competitors. Three themes appeared often: late arrivals, inconsistent staff and unclear pricing for extra rooms. The owner could only confirm the late-arrival theme in the reviews she read in full; the other two counts were checked by hand and were lower than the AI's first estimate. Her gap decision was based on the verified late-arrival theme, and she tested a 15-minute arrival window with a written extra-room price list.*

This example is hypothetical. It shows the method, not a real market finding.

:::

## Step 6: Test before you commit

Market research ends with a small test: a price page, a new offer for five customers, or a short survey. Record the results and compare them with your baseline.

::: {.checklist}
::: {.box-title}
Implementation checklist
:::


- [ ] My research question is written down.
- [ ] Every market fact has a source I opened, with a date.
- [ ] AI output was checked against the original text for counts and quotes.
- [ ] Unknown values are marked "unknown", not estimated.
- [ ] My gap is one sentence that can be tested.

:::

::: {.warning}
::: {.box-title}
Warning: common mistakes
:::


- **Accepting AI estimates of market size.** Ask where the number came from, then check it. If it has no source, do not use it.
- **Over-reading small samples.** Twenty reviews show themes, not market share.
- **Confusing competitors' marketing with their results.** Their promises are not proof of performance.

:::

::: {.endmatter}
::: {.takeaway}
::: {.box-title}
Key takeaways
:::

- Every market fact needs a source you have opened, with a date.
- AI can count only what you give it; check two counts by hand.
- A gap is a testable sentence, not an opinion.
:::

::: {.assignment}
::: {.box-title}
Practical assignment
:::

Build a source register with at least eight entries for your market. Use the gap sentence format from the chapter and name the test you will run.
:::
:::
:::


::: {.part-emerald}
# Chapter 6: AI Marketing

::: {.chapter-tag}
PART II · CHAPTER 6
:::

::: {.objectives}
::: {.box-title}
Learning objectives
:::

- Plan AI-assisted content with a brief, a claims check and an approval.
- Separate facts from claims in every draft.
- Measure marketing by response and outcome, not activity.
:::


Marketing is where many small businesses first use AI, and the Bookipi survey (2,121 owners, collected October 2025) found marketing to be the most common function, at 36.2%. Most of that use is drafting content. This chapter covers how to draft marketing material faster without losing accuracy, tone or your customers' trust. Detailed marketing strategy for a specific channel is covered in the companion title *Small Business Marketing with AI*.

## Where AI saves time in marketing

- Turning one product fact sheet into posts for three channels
- Drafting email newsletters from a list of updates
- Creating variations of an ad or headline for testing
- Summarising customer reviews into themes (see Chapter 5)
- Producing a monthly content calendar from your own calendar of events

## Where AI creates risk


![Figure 6.1 — The content production check: draft, check every claim, then decide. Conceptual diagram.](diagrams/04-draft-check-decide.svg)

- **Claims.** AI writes superlatives such as "best", "guaranteed" or "clinically proven" unless told not to. Those claims may be illegal or misleading in many markets.
- **Invented facts.** Statistics, awards and testimonials can be fabricated. Never publish a number you have not verified.
- **Voice drift.** Over time, generic AI wording makes many brands sound alike.
- **Image and music rights.** Check the licence for any generated image or sound you publish.

## The brand facts sheet for marketing

Extend your business facts sheet (Chapter 4) with:

- Three to five brand voice words, and three words you never use
- Approved product claims, each with its evidence
- Forbidden claims (for example, "lowest price" unless you can verify it)
- Customer-approved testimonials, with written permission on file

## Prompt: Adapt one fact sheet into channel-specific posts

::: {.prompt}
::: {.box-title}
Copy-ready prompt — untested in this environment
:::

```
Brand facts (use only these facts): [paste]
Brand voice: [three words]. Avoid: [three words].
Forbidden claims: [list].

Create:
1. One Instagram caption under 80 words with a question at the end.
2. One Facebook post under 120 words.
3. One email subject line and preview text under 90 characters total.

Do not add any statistic, award or testimonial that is not in the brand facts.
If a requested detail is missing, write "MISSING: [detail]" instead.
```
:::


**Hypothetical input:** a new flavour of tea launched; facts list only the name, ingredients and launch date. **Expected output:** three drafts using only those facts; any "price" or "discount" would be flagged as MISSING.

## Prompt: Monthly content calendar from your own events

::: {.prompt}
::: {.box-title}
Copy-ready prompt — untested in this environment
:::

```
Our events and launches this month: [paste list with dates].
Create a four-week posting plan for one channel. Each week: 2 posts, with topic, format (photo, short video, text), and the source fact from the list above. Do not invent events.
```
:::


## Checking marketing output: a five-point review

1. **Accuracy:** every fact matches the facts sheet.
2. **Claims:** no superlative or guarantee you cannot prove.
3. **Permission:** no customer name, photo or testimonial without written consent.
4. **Rights:** any image or audio has a licence you have kept.
5. **Voice:** it sounds like you, not like a generic advert.

## Measuring marketing with AI

Track, for each piece of content: publish date, channel, reach or impressions as shown by the platform, clicks or enquiries, and the time you spent creating and checking it. Compare the time per piece before and after AI use. A faster process that produces fewer enquiries is not an improvement; measure both (see Chapter 14).

::: {.example}
::: {.box-title}
Practical example (hypothetical)
:::


*A hypothetical garden-centre owner used a prompt to draft two posts a week from a single fact sheet. Creation time fell from about 45 minutes to 15 minutes per post, including checking. After six weeks, the owner compared enquiry counts with the previous six weeks; the comparison showed no clear change in enquiries, so she reduced posting frequency and tested a seasonal offer instead. This example is hypothetical and illustrates measuring, not a result.*

:::

::: {.checklist}
::: {.box-title}
Implementation checklist
:::


- [ ] Brand facts and forbidden claims are written down.
- [ ] Every statistic or testimonial is verified and permitted.
- [ ] Each draft passed the five-point review.
- [ ] I track time and results per piece.

:::

::: {.warning}
::: {.box-title}
Warning: common mistakes
:::


- **Publishing first drafts.** Always edit for voice.
- **Letting volume replace strategy.** More posts do not fix a weak offer.
- **Using AI-generated images without checking the licence.**

:::

::: {.endmatter}
::: {.takeaway}
::: {.box-title}
Key takeaways
:::

- Claims are the highest-risk part of marketing; verify each one.
- Volume is not strategy: measure responses against your offer.
- Approval is a human step with a named owner.
:::

::: {.assignment}
::: {.box-title}
Practical assignment
:::

Write one social post and one email from a synthetic fact sheet. List every claim and mark its source. Remove any claim without one and record what changed.
:::
:::
:::


::: {.part-emerald}
# Chapter 7: AI Sales Management

::: {.chapter-tag}
PART II · CHAPTER 7
:::

::: {.objectives}
::: {.box-title}
Learning objectives
:::

- Map the sales sequence and find the slowest step.
- Qualify leads with a fixed rubric and quoted evidence.
- Run a weekly pipeline check with recalculated totals.
:::


Sales for a small business is a sequence: a lead arrives, someone responds, a quote is sent, the customer decides, and the relationship continues. AI can help at each step, but it works best on the routine parts of the sequence. This chapter covers lead handling, quotes, follow-up and a weekly pipeline review. The sales-specific playbook for a team is covered in the companion title *Sales and Customer Service with AI for Small Teams*.

## Map your sales sequence


![Figure 7.1 — A six-stage sales pipeline with a next-step rule. Conceptual diagram.](diagrams/05-sales-pipeline.svg)

Write each step in your current process with the time it takes and the typical wait:

| Step | Current owner | Typical time | Where things get stuck |
|---|---|---|---|
| Lead received | | | |
| First reply | | | |
| Qualifying questions | | | |
| Quote | | | |
| Follow-up | | | |
| Decision and payment | | | |

In many small teams the **first reply** and the **follow-up** are the slowest steps. Measure your own; they are often the easiest to speed up with a human approval step.

## Prompt: First reply to an enquiry

::: {.prompt}
::: {.box-title}
Copy-ready prompt — untested in this environment
:::

```
Business facts: [paste price list, lead times and service areas].
An enquiry has arrived: [paste enquiry].
Write a reply that:
- thanks the customer in one sentence,
- answers only the questions covered by the facts,
- asks up to two qualifying questions (budget range, deadline),
- states that a person will confirm the quote within [time].
Under 120 words. If the enquiry asks for something not in the facts, write "NEEDS HUMAN" and list what is missing.
Use synthetic or redacted data only: remove names, contact details and account numbers first.
```
:::


## Qualifying questions

Qualifying means finding out whether a lead fits what you sell. Use AI to draft questions, not to decide. Ask for the question list, then choose the ones you will use.

## Prompt: Follow-up sequence

::: {.prompt}
::: {.box-title}
Copy-ready prompt — untested in this environment
:::

```
Customer: [first name only]. Quote sent on [date] for [item], value [amount in your currency].
Write three follow-up messages:
1. Day 3: short check-in, offer to answer questions.
2. Day 7: mention one specific benefit from the quote. No pressure.
3. Day 14: final message, offer to close the enquiry if they are no longer interested.
Use only the facts above. Under 80 words each.
Use synthetic or redacted data only: remove names, contact details and account numbers first.
```
:::


Send each message yourself after review. Automated sequences are covered in Chapter 12 and carry more risk of sending to the wrong person.

## Pipeline review with AI

Once a week, export your open leads from your CRM or spreadsheet with four columns: name, stage, last contact date and value. Then:

::: {.prompt}
::: {.box-title}
Copy-ready prompt — untested in this environment
:::

```
Here is my pipeline export (CSV below). Today's date is [date].
1. List leads with no contact in the last 7 days.
2. Count leads and total value by stage. Show your arithmetic.
3. Suggest one action per lead, limited to: call, send follow-up, close, or no action.
Do not invent any value not in the export.
[paste CSV]
```
:::


**Check the output:** recompute the totals in your spreadsheet. AI can misadd numbers; the totals are only trusted after you have checked them.

## Sales metrics to track

- Time from enquiry to first reply
- Share of enquiries that receive a quote
- Share of quotes accepted
- Average value of an accepted quote (in your currency)
- Number of follow-ups before a decision

Use the same definitions each week, so trends mean something.

::: {.example}
::: {.box-title}
Practical example (hypothetical)
:::


*A hypothetical plumbing business received about 30 enquiries a week, and first replies often took a day. After using the first-reply prompt with the owner's approval step, the median first reply fell to under two hours during working hours. The owner then measured quote acceptance over the next month and found it unchanged, which meant speed alone did not change the outcome; the next test was a clearer price range on the quote itself. This example is hypothetical.*

:::

::: {.checklist}
::: {.box-title}
Implementation checklist
:::


- [ ] Every AI reply is reviewed before it is sent.
- [ ] Follow-ups are personal and reference only facts I have confirmed.
- [ ] I recompute pipeline totals myself.
- [ ] I track response time and acceptance rate weekly.

:::

::: {.warning}
::: {.box-title}
Warning: common mistakes
:::


- **Automatic follow-ups to customers who already replied.**
- **Promising availability or delivery dates the business cannot meet.**
- **Using AI pipeline summaries without checking the data.**

:::

::: {.endmatter}
::: {.takeaway}
::: {.box-title}
Key takeaways
:::

- Speed to first reply and follow-up are usually the best places to start.
- Every lead needs a next step and a date.
- Totals reported by AI must be recomputed before use.
:::

::: {.assignment}
::: {.box-title}
Practical assignment
:::

Map your sales stages with the time each one takes. Build a pipeline list of ten synthetic leads and run the weekly check, recalculating every total by hand.
:::
:::
:::


::: {.part-emerald}
# Chapter 8: AI Customer Service

::: {.chapter-tag}
PART II · CHAPTER 8
:::

::: {.objectives}
::: {.box-title}
Learning objectives
:::

- Sort enquiries into routine, judgement and escalation lanes.
- Build a knowledge base with dates and owners.
- Monitor quality with a fixed sample and a scorecard.
:::


Customer service is the second most common AI use in the Bookipi survey (36.1%), after marketing. It is also where a mistake reaches a customer directly. This chapter explains how to answer routine questions faster, how to decide what AI must never answer alone, and how to keep a human in control of complaints. Customer service for a team is covered in depth in the companion title *Sales and Customer Service with AI for Small Teams*.

## Sort enquiries into three lanes


![Figure 8.1 — Three support lanes and who answers each. Conceptual diagram.](diagrams/06-support-lanes.svg)

| Lane | Examples | Who answers |
|---|---|---|
| **Routine** | Opening hours, standard delivery time, how to reset a password | AI draft, human sends (or auto-reply with clear disclosure) |
| **Judgement** | Refund requests within policy, changed orders, product fit | AI drafts, human decides |
| **Escalate** | Injury, legal threat, fraud, data request, anger | Human only, same day |

Write your lane rules in one page. The AI tool should never decide the lane; it may suggest one, but a person owns the rule list.

## Build a knowledge base

Your AI replies are only as good as your facts. Create a document with:

- Opening hours and holiday closures (with dates)
- Delivery areas and times
- Returns and refund conditions, in full
- Warranty terms
- Contact details for escalation
- Ten most frequent questions, with approved answers

Update the document when a policy changes, and date every change.

## Prompt: Draft a routine reply

::: {.prompt}
::: {.box-title}
Copy-ready prompt — untested in this environment
:::

```
Knowledge base (use only this): [paste relevant section].
Customer message: [paste].
Write a reply under 100 words. Use a friendly, professional tone with no slang.
If the answer is not in the knowledge base, reply with exactly: "ESCALATE: [reason]".
Do not promise refunds, compensation or dates that are not in the knowledge base.
Use synthetic or redacted data only: remove names, contact details and account numbers first.
Mark any statement you cannot match to the input above as NOT IN INPUT.
```
:::


## Prompt: Summarise a long complaint for a human

::: {.prompt}
::: {.box-title}
Copy-ready prompt — untested in this environment
:::

```
Summarise this complaint thread for the manager in five lines:
1. What happened (dates and facts only)
2. What the customer asked for
3. What we have already offered
4. Risk level: low, medium, high, with one reason
5. Suggested next step for a human
Quote the customer's exact words for any claim about what they said.
Thread: [paste]
Use synthetic or redacted data only: remove names, contact details and account numbers first.
```
:::


This prompt helps a manager read faster. The manager still writes the reply.

## Tone guidance for complaints

- Acknowledge the problem in one sentence without arguing.
- State the next step and when the customer will hear back.
- Do not use words such as "unfortunately" as a shield, or blame the customer.
- Never send an AI-generated apology that admits legal liability; escalate instead.

## Measuring customer service


![Figure 8.2 — Biggest barrier to AI use: cost or unclear ROI, integration, data or privacy. Bookipi 2026; asked of a subset of 280 responses only; self-reported; not representative of all businesses.](diagrams/12-chart-barriers.svg)

Track, weekly: median first response time, number of escalations, number of AI drafts sent without changes, number of complaints received, and repeat-contact rate for the same issue. The number of drafts sent without changes is a warning sign: if it is high, your review step is probably too quick.

::: {.example}
::: {.box-title}
Practical example (hypothetical)
:::


*A hypothetical online sports-shoe shop added a knowledge base and a routine-reply prompt. Staff reviewed every draft for the first two weeks, and found that about one in six drafts quoted an old returns period. After the knowledge base was corrected and dated, the error rate in the next two weeks dropped to zero in the sample of 50 reviewed drafts. This is a hypothetical account of the review process; it is not a measured result for any real shop.*

:::

## A five-step routine for a complaint reply

1. **Read the full thread yourself.** Do not work from a summary alone; summaries drop the detail that matters.
2. **Decide the lane.** Routine, judgement or escalation (see the lane table earlier in this chapter). If in doubt, choose the higher lane.
3. **Gather the facts.** Order details, dates and what was promised, each with its source in the record.
4. **Draft, then strip out anything not in the facts.** An assistant may draft; you remove any apology that admits fault where policy does not allow it, and any offer not on the approved list.
5. **Send, then log.** Record the outcome, the time taken, and whether the draft needed changes. The count of drafts sent unchanged feeds the quality review.

::: {.checklist}
::: {.box-title}
Implementation checklist
:::


- [ ] Each enquiry is assigned to a lane.
- [ ] The knowledge base is current and dated.
- [ ] Escalation contacts are named.
- [ ] A human reviews each draft until the error rate is known and acceptable.
- [ ] Complaints are never answered by AI alone.

:::

::: {.warning}
::: {.box-title}
Warning: common mistakes
:::


- **Letting a chatbot answer legal or safety questions.**
- **Hiding that a reply was AI-assisted** where local rules require disclosure. Check the rules for your market.
- **Not updating the knowledge base** after a policy change.

:::

::: {.endmatter}
::: {.takeaway}
::: {.box-title}
Key takeaways
:::

- Decide the lane before drafting; the AI suggests, the owner sets the rule.
- Use only approved facts; escalate anything without one.
- Sample replies every week, including those sent without changes.
:::

::: {.assignment}
::: {.box-title}
Practical assignment
:::

Write five knowledge-base answers for a synthetic shop with dates and owners. Test each lane with three synthetic messages and record the lane each message landed in.
:::
:::
:::


::: {.part-emerald}
# Chapter 9: AI Financial Management

::: {.chapter-tag}
PART II · CHAPTER 9
:::

::: {.objectives}
::: {.box-title}
Learning objectives
:::

- Read a cash-flow table and recalculate closing cash.
- Separate AI-assisted categorisation from tax decisions.
- Use a monthly review routine with reconciliation.
:::


Finance is a less common AI use in the Bookipi survey (16.4%, against 36.2% for marketing and 36.1% for customer service). Caution is right here. Money decisions carry legal and tax consequences. This chapter is **general educational guidance only**. It is not tax, accounting, legal or investment advice. Bookkeeping, tax and accounting automation are covered in more depth in the companion title *Small Business Bookkeeping with AI*, and you should involve a qualified accountant for filings and tax positions.

## What AI can responsibly help with

- Turning a bank export into a categorised list for a bookkeeper to review
- Explaining an unfamiliar invoice line in plain language
- Building a cash-flow forecast template and testing "what if" scenarios you define
- Drafting a payment reminder for an overdue invoice you have verified
- Summarising a monthly profit-and-loss statement for an owner's meeting

## What AI must not decide alone

- Tax treatment of any expense, or which tax rate applies
- Whether an expense is deductible
- Payroll amounts and statutory deductions
- Loan, insurance or investment decisions
- Anything that changes the books without human approval

## Step 1: Build a cash-flow view


![Figure 9.1 — Closing cash equals opening cash plus cash in minus cash out. Worked example is hypothetical.](diagrams/07-cashflow-formula.svg)

Use a simple table you can check by hand:

| Week | Opening cash | Money in (expected) | Money out (committed) | Closing cash |
|---|---|---|---|---|
| 1 | 5,000 | 2,000 | 3,200 | 3,800 |
| 2 | 3,800 | 1,500 | 2,000 | 3,300 |

*Example figures are hypothetical and in no currency. Closing cash = opening + in − out.*

The closing-cash formula is simple enough to check on a calculator. If an AI tool gives a different number, the tool is wrong, not the arithmetic.

## Prompt: Categorise a bank export for review

::: {.prompt}
::: {.box-title}
Copy-ready prompt — untested in this environment
:::

```
Categories (use only these): Sales, Supplies, Rent, Utilities, Software, Travel, Bank charges, Owner transfer, Unknown.
For each transaction row below, return: Date, Description (unchanged), Suggested category, Confidence (High/Medium/Low), Reason in 10 words.
Mark Low confidence whenever the description is unclear. Do not decide tax treatment.
Rows:
[paste rows with personal account details removed]
Use synthetic or redacted data only: remove names, contact details and account numbers first.
Mark any statement you cannot match to the input above as NOT IN INPUT.
```
:::


**Check:** a bookkeeper or you must review every Low and Medium line. Remove account numbers and personal identifiers before pasting.

## Prompt: Plain-language invoice explanation

::: {.prompt}
::: {.box-title}
Copy-ready prompt — untested in this environment
:::

```
Explain this supplier invoice line in plain language for a non-accountant. Do not state whether it is tax deductible.
Line: [paste with personal details removed]
If a term is unclear, say what you need to check with the supplier.
```
:::


## Prompt: Overdue payment reminder

::: {.prompt}
::: {.box-title}
Copy-ready prompt — untested in this environment
:::

```
Customer name: [name]. Invoice number: [number]. Amount due: [amount, currency]. Due date: [date]. Days overdue: [number].
Write a polite reminder under 90 words. Do not add late fees or interest unless the terms below state them: [paste payment terms or write NONE].
Include the payment method from: [paste].
Use synthetic or redacted data only: remove names, contact details and account numbers first.
```
:::


## Monthly review routine

1. Export the month's bank transactions.
2. Use the categorisation prompt and review all Low and Medium lines.
3. Reconcile the total with the bank statement (must match to the cent).
4. Record unusual items for your accountant.
5. Ask the summary prompt for a one-page profit-and-loss read-out, and check each total against your reconciled figures.

::: {.example}
::: {.box-title}
Practical example (hypothetical)
:::


*A hypothetical café owner categorised one month of bank transactions with AI. Of 212 lines, the tool gave High confidence to 170; the owner checked all 42 Medium and Low lines, correcting 9 category errors, including a payment to a delivery app marked as Supplies. The bookkeeper reviewed the corrected list before filing. This is a hypothetical example of the review step; the counts are illustrative.*

:::

## When to bring in your accountant

Some situations should not be settled by the monthly routine. Use this table to decide when a person with professional responsibility must review.

| Situation | Action | Why |
|---|---|---|
| A transaction you cannot categorise after checking the document | Mark Unknown and ask the accountant at month-end | Wrong categories change the tax position |
| A payment to a new supplier above your agreed threshold | Owner approves and the bookkeeper checks the invoice | Protects against duplicate or fraudulent payments |
| The cash balance falls below the buffer you set | Review the next 30 days with your accountant | Early warning gives more options |
| A tax deadline or filing question | Accountant only | Rules and dates belong to a professional |
| Any loan, insurance or investment decision | Discuss before deciding | Commitments last beyond a single month |

## A worked check you can repeat each month

Suppose the bank statement shows a closing balance of 12,400, the ledger shows 12,050, deposits in transit are 800 and outstanding payments are 1,150. The adjusted bank balance is 12,400 + 800 − 1,150 = 12,050. It equals the ledger, so the difference is 0 and the month can be closed. If the figures had given 12,070, the difference of 20 would need a document before closing. This is hypothetical arithmetic, shown to make the method concrete.

::: {.checklist}
::: {.box-title}
Implementation checklist
:::


- [ ] Personal and account identifiers are removed before any upload.
- [ ] Every Low and Medium category is reviewed by a person.
- [ ] Totals reconcile to the bank statement.
- [ ] Tax and legal questions go to a qualified professional.

:::

::: {.warning}
::: {.box-title}
Warning: common mistakes
:::


- **Trusting AI totals without reconciliation.**
- **Asking AI whether an expense is deductible** and acting on the answer.
- **Pasting full bank details** into a tool.

:::

::: {.endmatter}
::: {.takeaway}
::: {.box-title}
Key takeaways
:::

- Cash is not profit: track money that actually moved.
- Every Low-confidence line is reviewed by a person.
- Tax treatment and filing belong to a qualified professional.
:::

::: {.assignment}
::: {.box-title}
Practical assignment
:::

Build a 3-month cash-flow table for a synthetic business with the worksheet, recalculate each closing balance by hand, and write three plain-language sentences about the largest movement.
:::
:::
:::


::: {.part-emerald}
# Chapter 10: AI Business Operations

::: {.chapter-tag}
PART II · CHAPTER 10
:::

::: {.objectives}
::: {.box-title}
Learning objectives
:::

- Turn a process into an SOP with checks and exceptions.
- Recalculate stock figures from supplied data.
- Build a weekly operations checklist with owners.
:::


Operations is the work that delivers the product or service: receiving stock, placing orders, scheduling jobs, tracking deliveries and keeping records accurate. AI helps most in operations where the steps are written down and the inputs are consistent. It helps least where the owner has never written the process and relies on one person's memory.

This chapter does three things. It shows how to turn a task into a written procedure that an AI tool can draft against. It gives a decision table for exceptions, so that the tool does not decide what matters. And it sets a weekly operations routine with time limits and a measure for each step.

## Step 1: Write the process by observing it

AI can draft a procedure, but it cannot discover how your work actually runs. Do this first:

1. Choose one recurring task (for example, receiving a delivery or sending a weekly supplier order).
2. Watch the person who does it, on three separate occasions, and write each action as it happens.
3. Note every point where the person checks something, asks someone, or changes course. Those are the decision points.
4. Compare your three notes. Where they disagree, the procedure has a gap; write down what the person actually does in each case.

Only then ask a tool to turn the notes into a one-page SOP. Its job is to format and to list gaps in a "To confirm" list. The person who does the task reviews the result line by line.

::: {.prompt}
::: {.box-title}
Copy-ready prompt — untested in this environment
:::

```
Here are my notes from three observations of how we [task] (below). Turn them into a one-page SOP with these headings: Purpose, Owner, Steps (numbered, one action each), Checks (what must be true before the next step), Exceptions (what to do when something is wrong). Do not add a step that is not in my notes. Put any gap or contradiction between the notes under "To confirm". Notes: [paste]
```
:::


The "To confirm" list is often the most useful part of the output. Each item there is a question for the person who does the work.

## Step 2: Decide which exceptions need a person

Most operational errors are small and recoverable. A few are costly or affect a customer. Use this table to decide who handles each exception, and write it into the SOP.

| Exception | Who decides | Time limit | Why |
|---|---|---|---|
| Quantity differs from the order by under 5% | Stock lead records and continues | Same shift | Low value, easy to correct at next order |
| Quantity differs by 5% or more, or any item is missing | Owner | Same working day | Affects a customer commitment |
| Price on the supplier invoice differs from the order | Owner | Before payment | Money leaves the business |
| Damaged goods on arrival | Stock lead photographs, owner decides on return or credit | Same day | Needs evidence and a supplier claim |
| A new supplier or a changed bank detail | Owner, with a call to a number already on file | Before any order | Common route for payment fraud |
| Any change to an order already sent | Owner | Immediately | The supplier has committed stock |

The thresholds (5% here) are examples. Set your own, write them down, and review them after a quarter. A threshold nobody uses is worse than none, so check that the people involved can apply it from the SOP alone.

## Step 3: Check a supplier order before sending it

An AI tool can draft an order email from a list. The check that follows is where errors are caught, so make it explicit:

1. Compare each line of the draft with the stock list you were given, quantity by quantity.
2. Check the unit price against the last confirmed price, and note its date.
3. Recalculate the order total yourself: quantity times unit price, summed over the lines.
4. Confirm the delivery date with the receiving person, not with the tool's assumption.
5. Send only when steps 1–4 are complete. Record who checked and when.

::: {.prompt}
::: {.box-title}
Copy-ready prompt — untested in this environment
:::

```
Supplier: [name]. Our account reference: [number]. Order lines (use exactly these quantities and unit prices, with the price date): [list]. Requested delivery date: [date]. Write an order email under 100 words. Do not change any quantity or price. List each line with its line total and the order total, with the arithmetic shown, after the email. Mark any line missing a unit price as MISSING.
Use synthetic or redacted data only: remove names, contact details and account numbers first.
```
:::


Verify the arithmetic in the output against your own calculation. A tool may state a total that does not match its own lines.

## Step 4: Run the weekly operations routine

Set a fixed routine rather than handling operations when they become urgent. A workable weekly pattern, for a business with one operations owner:

- **Monday, 30 minutes:** review open orders and deliveries due this week. Chase any supplier confirmation that is more than two working days late.
- **Wednesday, 30 minutes:** count the items that were flagged as low. Record any quantity that differs from the system, using the Step 2 exception table.
- **Friday, 45 minutes:** review exceptions opened this week, close the ones with a decision, and update the SOP for any step that caused confusion.

Keep the routine to the same times each week. If a routine task consistently overruns its time box, the procedure is too large; split it rather than extending the time.

::: {.prompt}
::: {.box-title}
Copy-ready prompt — untested in this environment
:::

```
Stock sheet (CSV): [paste columns Item, Opening, In, Out, Closing]. Recalculate Closing = Opening + In − Out for each row. List every row where the recalculated value differs from the sheet's Closing, with both values. List any row with a blank value under MISSING. Do not estimate. Sheet: [paste]
```
:::


## Step 5: Measure the operation

Choose three measures and define each one before you start:

| Measure | Definition | Source | Good direction |
|---|---|---|---|
| Orders corrected after sending | Orders with a correction within 7 days, divided by all orders sent in the period | Order log | Down |
| Exception resolution time | Median hours from opening an exception to a recorded decision | Exception log | Down |
| Routine time per week | Minutes actually spent on the three routine blocks | Timer, two weeks | Stable or down |

Record the baseline for two weeks before you change the process. Without it, any later improvement is a guess.

::: {.example}
::: {.box-title}
Practical example (hypothetical)
:::


*A hypothetical stationery distributor ("Paper Route", a fictional name) sent 40 supplier orders in a month. Six needed a correction within seven days, so its correction rate was 6 ÷ 40 = 15%. The owner introduced the order check in Step 3 and the exception table in Step 2. Over the next month the same measure was 3 ÷ 42, which is 7.1%. The example is illustrative: the sample is small, and the owner recorded it as a trend to watch, not as proof.*

:::

## Decision framework: keep, change or stop an operations change

| Result after 4–6 weeks against the baseline | Decision |
|---|---|
| The measure improved and the routine stayed within its time boxes | Keep the change |
| The measure improved but a routine overran its time box | Change: split the task, keep the measure |
| The measure did not move | Change one step, then measure again |
| The measure worsened | Stop the change and return to the previous SOP |

::: {.checklist}
::: {.box-title}
Implementation checklist
:::


- [ ] The procedure was written from three observations, not from memory.
- [ ] Every decision point has a named owner and a time limit.
- [ ] Each supplier order is checked line by line and its total recalculated.
- [ ] The weekly routine has fixed times, and an overrun is treated as a signal to change the process.
- [ ] Three measures have written definitions and a two-week baseline.

:::

::: {.warning}
::: {.box-title}
Warning: common mistakes
:::


- **Writing the SOP from imagination.** The gaps show up at the first exception.
- **Letting a tool decide exception thresholds.** Thresholds are a business decision.
- **Trusting a stated total without recalculating it.**
- **Changing the process without a baseline**, so no one can tell whether it helped.

:::

::: {.endmatter}
::: {.takeaway}
::: {.box-title}
Key takeaways
:::

- An SOP written from observation beats one written from imagination.
- Recalculate every quantity and total the AI reports.
- Exceptions need a named owner and a response time.
:::

::: {.assignment}
::: {.box-title}
Practical assignment
:::

Write an SOP for one task you run, from observation, with a 'To confirm' list. Test it with a colleague and record which step was missing.
:::
:::
:::


::: {.part-emerald}
# Chapter 11: AI Productivity

::: {.chapter-tag}
PART II · CHAPTER 11
:::

::: {.objectives}
::: {.box-title}
Learning objectives
:::

- Choose three friction points and measure them.
- Protect focus by batching AI requests.
- Measure time saved net of correction time.
:::


Productivity with AI is not about working faster on everything. It is about removing the small, repeated frictions that eat your day: writing the same email three times, rereading long documents, turning meeting notes into tasks, and preparing for the same weekly meeting from scratch. Personal productivity for entrepreneurs is covered in the companion title *The Entrepreneur's Working Day with AI*; this chapter focuses on the business tasks that many owners share.

## Choose three friction points

Pick the three tasks that cost you the most time each week and that have a clear end result. Examples: writing weekly team updates, preparing supplier comparisons, and summarising long industry news. Ignore everything else for now.

## Prompt: Meeting notes to actions

::: {.prompt}
::: {.box-title}
Copy-ready prompt — untested in this environment
:::

```
Meeting notes (raw): [paste].
Produce:
1. Decisions made (one line each, quoting the note).
2. Action items in a table: Task, Owner (as written in the notes; write "NOT STATED" if missing), Due date (write "NOT STATED" if missing).
3. Open questions.
Do not add any decision or owner that is not in the notes.
```
:::


**Check:** owners and dates must come from the notes. If the notes are unclear, the output should say so; that is a useful signal to improve how meetings are recorded.

## Prompt: Summarise a long document with page references

::: {.prompt}
::: {.box-title}
Copy-ready prompt — untested in this environment
:::

```
Summarise the document below for a decision. Give five bullet points. After each bullet, add the section heading or page number where the point appears. If a point is not supported by the text, do not include it.
Document: [paste].
Mark any statement you cannot match to the input above as NOT IN INPUT.
```
:::


## Prompt: Weekly update for the team

::: {.prompt}
::: {.box-title}
Copy-ready prompt — untested in this environment
:::

```
This week's facts (use only these): [paste bullet list of completed work, sales, issues].
Write a team update under 200 words with three headings: Done, Next week, Need help with.
Use a neutral, concise tone. Do not add thanks or praise unless it appears in the facts.
```
:::


## Build a personal AI routine

- **Daily (10 minutes):** review AI-drafted messages you flagged yesterday.
- **Weekly (30 minutes):** update your business facts sheet with any changes.
- **Monthly (60 minutes):** review your prompt library; remove prompts that did not work.

Limit the number of tools you use. Two good tools used consistently beat six used sporadically.

## Tool features to check, not assume

Many productivity tools now include summarising or task extraction inside email, documents and meeting software. Before you rely on one, check on the vendor's own help page: what data it processes, whether it stores transcripts, and whether the feature is included in your plan. This book does not list current feature availability for specific products, because it was not verified for this edition.

## Measuring productivity

Record for each friction point: time per task before the change (from a one-week timer) and after (from the same timer for one week), plus the number of corrections you had to make. Time saved minus correction time is the real gain.

::: {.example}
::: {.box-title}
Practical example (hypothetical)
:::


*A hypothetical marketing consultant used the weekly-update prompt. Writing time fell from about 40 minutes to 20 minutes, but he noticed that the tool added phrases of praise that were not in his facts. He added the rule "do not add praise unless in the facts", and the corrections fell to nearly zero in the following week. The figures are hypothetical.*

:::

## Decision framework: what to delegate to a tool

Not every task suits a tool. Score each candidate task on four questions. A task that answers "yes" to the first two and "no" to the last two is a good candidate.

| Question | Good answer for delegation |
|---|---|
| Does the task repeat at least weekly? | Yes |
| Can I write the inputs and the output format in a few lines? | Yes |
| Would a mistake be cheap to catch before it reaches anyone? | Yes |
| Does the task need judgement about a person or a relationship? | No |

Keep a task on your own list when a mistake would reach a customer uncorrected, when the inputs are confidential, or when the task is short enough that writing the prompt would take longer than doing it.

## Measuring net time saved

Time saved is not the time the tool spends. Use this calculation for each delegated task, with timings from your own log over two weeks:

**Net saving per week = (time before − time after) × tasks per week − time spent checking × tasks per week**

Example (hypothetical): a weekly update took 40 minutes before and 20 minutes after, and checking takes 5 minutes. Net saving = (40 − 20 − 5) = 15 minutes per update. For one update a week, that is 15 minutes a week. For five updates, it is 75 minutes a week. If the checking time is larger than the drafting saving, the delegation loses time, however fast the tool is.

::: {.checklist}
::: {.box-title}
Implementation checklist
:::


- [ ] Three friction points are named, with a baseline time.
- [ ] Each prompt has a rule against adding information not in the source.
- [ ] Routine reviews are in my calendar.
- [ ] Time saved is measured net of correction time.

:::

::: {.warning}
::: {.box-title}
Warning: common mistakes
:::


- **Using many tools at once**, so no habit forms.
- **Forgetting to check summaries** against the original.
- **Counting drafting time as saved** when review time has grown.

:::

::: {.endmatter}
::: {.takeaway}
::: {.box-title}
Key takeaways
:::

- Measure net time saved: time saved minus time spent correcting.
- Use two good tools consistently rather than six sometimes.
- Check every summary against its source.
:::

::: {.assignment}
::: {.box-title}
Practical assignment
:::

Time three weekly tasks for two weeks. Apply one AI prompt to one of them and record net saving after corrections.
:::
:::
:::


::: {.part-orange}
# Chapter 12: Business Automation

::: {.chapter-tag}
PART III · CHAPTER 12
:::

::: {.objectives}
::: {.box-title}
Learning objectives
:::

- Design an automation as trigger, action, check and log.
- Mark every point where a person must approve.
- Test an automation with the standard cases before going live.
:::


Automation means a process runs with less manual work: when a form is submitted, a row is added to a spreadsheet and a confirmation is sent. AI can sit inside an automation, for example to classify a message before it is routed. Automation without coding, and the testing approach needed for it, are covered in more depth in the companion title *No-Code AI Automation for Small Business*. This chapter sets the principles you need before you connect anything.

## Automate only a process you already run well by hand

If the manual version fails often, automation will fail faster and more quietly. Run the process by hand for two weeks and record errors. Automate only when the error rate is low and understood.

## The four-step automation rule

1. **Trigger:** what starts the process (a new email, a form submission, a new order).
2. **Action:** what should happen (add a row, send a reply, create a task).
3. **Check:** what must be true before the action runs (required fields present, amount under a limit).
4. **Log:** where each run is recorded, so you can find failures.

If you cannot write all four steps on one page, the process is not ready.

## Where a human must stay in the loop

- Any message sent to a customer for the first time
- Any payment, refund or change to a price
- Any change to a customer record
- Any decision about a complaint, a legal matter or a person's employment

A safe pattern: the automation drafts, a person approves with one click, and the approved draft is sent.

## Testing an automation

Before you turn on any automation, test it with at least:

- [ ] A normal case
- [ ] A missing field
- [ ] A duplicate submission
- [ ] A case that should be routed to a human
- [ ] A test that the failure log records an error

Record each test with the date, input, expected result and actual result. Keep this record with the process document.

## Prompt: Design a workflow (for planning, not execution)

::: {.prompt}
::: {.box-title}
Copy-ready prompt — untested in this environment
:::

```
Process: [describe current manual steps].
Design a simple automation plan with four labelled sections: Trigger, Action, Check, Log.
List every point where a human must approve. List any data fields that contain personal information.
Do not recommend a specific product unless I ask. Flag any step that could send money or change a customer record.
Use synthetic or redacted data only: remove names, contact details and account numbers first.
```
:::


The output is a plan for you to review. It is not a working automation.

## Cost and limits to check

Automation platforms often charge by task, run or operation. Before you build, calculate the expected monthly count: runs per day multiplied by the number of steps that count as billable operations, using the platform's current price page. Record the date you checked the price.

## Measuring automation

Track: number of runs, number of failures, time saved per run (from your baseline), and the number of manual corrections. A failure that needs a fix within a day is a process risk; track it separately.

::: {.example}
::: {.box-title}
Practical example (hypothetical)
:::


*A hypothetical dental-supplies seller planned to route website enquiries to the right person by product type. The first test sent three of ten test enquiries to the wrong person, because the product-type field was free text. The owner changed the field to a drop-down list, retested with ten enquiries, and all ten were routed correctly. The example illustrates testing; the numbers are hypothetical.*

:::

## When not to automate

Some processes should remain manual, even if they could technically be automated. Do not automate a process when:

- it happens fewer than four times a month, so the setup and testing cost exceeds the saving;
- its rules change often and no one has time to update the automation;
- a mistake would be sent to a customer or a supplier before anyone sees it;
- the decision depends on information that is not recorded in a system the automation can read.

For each case you decline, write one sentence on why. Revisit the decision after a quarter, when volumes and rules are clearer.

::: {.checklist}
::: {.box-title}
Implementation checklist
:::


- [ ] The manual process ran well for two weeks.
- [ ] Trigger, action, check and log are written.
- [ ] Human approval points are listed.
- [ ] Every test case in the list has been run and recorded.
- [ ] The monthly operation count and cost have been checked on the vendor's current price page.

:::

::: {.warning}
::: {.box-title}
Warning: common mistakes
:::


- **Automating a broken process.**
- **Sending automatic messages without a test to a real address.**
- **No log**, so failures are discovered by customers.

:::

::: {.endmatter}
::: {.takeaway}
::: {.box-title}
Key takeaways
:::

- Automate only processes you already run well by hand.
- Every automation needs a log, an owner and a tested switch-off step.
- Customer messages and money movements keep a human approval point.
:::

::: {.assignment}
::: {.box-title}
Practical assignment
:::

Design a four-part automation card for a synthetic enquiry form. List its test cases: normal, missing field, duplicate, human route. Do not build it yet.
:::
:::
:::


::: {.part-orange}
# Chapter 13: Data Privacy and Security

::: {.chapter-tag}
PART III · CHAPTER 13
:::

::: {.objectives}
::: {.box-title}
Learning objectives
:::

- Classify data into four classes and apply the default rule.
- Redact before any AI use.
- Write a one-page staff rule that someone will follow.
:::


Every time you paste text into an AI tool, you are making a decision about data. This chapter gives general educational guidance on handling customer, employee and business information when using AI. It is not legal advice. Privacy law differs by country and by sector, and it changes; take advice from a qualified professional for your jurisdiction, especially for health, financial or children's data.

## Classify your data


![Figure 13.1 — Four data classes and their default rules. Conceptual diagram.](diagrams/09-data-classes.svg)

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

::: {.prompt}
::: {.box-title}
Copy-ready prompt — untested in this environment
:::

```
Scan the text below for personal data: names, phone numbers, email addresses, postal addresses, account numbers, ID numbers, dates of birth.
Return a list of each item with its line number and a suggested placeholder. Do not return the original values in full; show only the first two characters followed by asterisks.
Text (already redacted of sensitive data before pasting; this scan is a second check only): [paste]
```
:::


Scanning with AI is a helper, not a guarantee, and it is not a reason to paste unredacted sensitive data into an unapproved tool. Redact the obvious identifiers by hand first, use only a tool whose data terms you have checked, and read the output yourself.

::: {.example}
::: {.box-title}
Practical example (hypothetical)
:::


*A hypothetical clinic-supplies company discovered that a staff member had pasted a list of 30 customer names and phone numbers into a personal chat account. The owner recorded the incident, removed the chat history where the tool allowed it, informed the affected customers as required by the applicable rules (checked with an adviser), and added a redaction step to the staff rules. This example is hypothetical; the response steps are general guidance, not legal advice.*

:::

::: {.checklist}
::: {.box-title}
Implementation checklist
:::


- [ ] Each data class is named in our staff rules.
- [ ] Redaction happens before any personal data is pasted.
- [ ] Vendor data terms were read and dated.
- [ ] An incident route is written down.

:::

::: {.warning}
::: {.box-title}
Warning: common mistakes
:::


- **Using personal accounts for business data.**
- **Assuming "private" mode means no data is kept.** Read the vendor's definition.
- **Forgetting that screenshots and exported chats contain personal data.**

:::

::: {.endmatter}
::: {.takeaway}
::: {.box-title}
Key takeaways
:::

- When in doubt, treat data as the stricter class.
- Redact in a copy of the file before pasting anything.
- Vendor data-use terms are read on the vendor's site, and dated.
:::

::: {.assignment}
::: {.box-title}
Practical assignment
:::

Classify the data your business holds into the four classes. Write the staff rule for the two classes you handle most.
:::
:::
:::


::: {.part-orange}
# Chapter 14: Measuring AI ROI

::: {.chapter-tag}
PART III · CHAPTER 14
:::

::: {.objectives}
::: {.box-title}
Learning objectives
:::

- Include checking time in the cost of AI.
- Calculate net monthly benefit with the worksheet.
- Make a continue, revise or stop decision from measured data.
:::


Return on investment (ROI) from AI means the net benefit compared with the cost, over a period you have defined. Many small businesses either assume AI pays off or stop using it after one bad week. Neither is a measurement. This chapter gives a simple method you can run with a spreadsheet and a timer.

## Step 1: Define the cost

Include all of these, in your currency:

- Subscription or seat fees (monthly equivalent)
- Usage or credit charges
- Setup time (hours × your hourly cost)
- Training time
- Checking time for AI output (this is often the largest and most forgotten cost)
- Tax on the subscription, where applicable

## Step 2: Define the benefit


![Figure 14.1 — From measured hours to monthly net benefit. Conceptual diagram; example arithmetic is hypothetical.](diagrams/08-roi-logic.svg)

Benefits must be measurable. Use one of:

- Hours saved per week (baseline minus new time, net of checking time)
- Fewer errors (count per month, before and after)
- Faster response (median minutes, before and after)
- Revenue change that you can attribute to a specific change (be cautious; many factors change at once)

## Step 3: Measure a baseline

Measure the current process for at least two weeks before you change anything. Use the same definitions afterwards. Keep a log: date, task, start time, end time, errors, who did it.

## Step 4: Run the test for a fixed period

For a process that happens weekly, this book recommends a test of at least six to eight weeks. Shorter tests can mislead, especially for sales, where a slow month is normal. Do not change the prompt, tool and process all at once; you will not know what caused the change.

## The ROI worksheet

| Item | Before | After | Notes |
|---|---|---|---|
| Hours per week on the task | | | From timed log |
| Checking time per week | 0 | | Include review time |
| Net hours saved per week | | | Before − (after + checking) |
| Value of an hour (your cost) | | | Your own figure |
| Weekly value of time saved | | | Net hours × value |
| Monthly tool cost | | | Include tax if applicable |
| Error count per month | | | Same definition both periods |
| Errors cost (your estimate, with basis) | | | Keep the basis written |

**Monthly net benefit** (in currency) = (weekly value of time saved × 4.33) − monthly tool cost − other monthly costs.

**ROI ratio** (a number without units) = net benefit over the same period ÷ total cost over that period. Report the two separately: the net benefit is money, the ROI ratio is a ratio.

*Example arithmetic (hypothetical, in no currency):* if net hours saved are 5 per week, the hour value is 20, and the tool costs 40 per month, then weekly value = 100; monthly value ≈ 100 × 4.33 = 433; net = 433 − 40 = 393. The result is only as reliable as the timed log behind the 5 hours.

## The decision rule

- **Continue** when net benefit is positive for two consecutive measurement periods and error count has not risen.
- **Revise** when time is saved but errors rose, or when the benefit depends on unpaid checking.
- **Stop** when net benefit is negative after the test period with a clean measurement.

## Prompt: Analyse your log (use with your own data)

::: {.prompt}
::: {.box-title}
Copy-ready prompt — untested in this environment
:::

```
Here is my weekly time log for [task], before and after AI use (CSV below).
1. Calculate the average minutes per week for each period. Show the arithmetic.
2. Calculate the net saving after checking time.
3. State whether the sample (number of weeks) is enough to draw a conclusion, and why.
Do not extrapolate beyond the data.
[paste CSV]
Return the answer as short labelled sections, in plain text.
```
:::


Recompute the averages yourself. Also ask whether the difference could be normal week-to-week variation.

::: {.example}
::: {.box-title}
Practical example (hypothetical)
:::


*A hypothetical printing shop logged email-quote preparation for six weeks before and six weeks after using a drafting prompt. The average fell from 210 to 130 minutes per week, but checking time was 35 minutes, so the net saving was 45 minutes a week. The shop's monthly tool cost was small compared with that saving, so it continued and measured error counts for another six weeks. All figures are hypothetical.*

:::

::: {.checklist}
::: {.box-title}
Implementation checklist
:::


- [ ] Total cost includes checking time.
- [ ] Baseline was measured before the change.
- [ ] Measurement period is fixed in advance.
- [ ] Benefits use the same definitions before and after.
- [ ] A continue, revise or stop decision is written with the date.

:::

::: {.warning}
::: {.box-title}
Warning: common mistakes
:::


- **Counting only subscription cost.**
- **Measuring for a single week.**
- **Attributing sales changes to AI** without a comparison group or other controls.

:::

::: {.endmatter}
::: {.takeaway}
::: {.box-title}
Key takeaways
:::

- Checking time is a real cost; count it.
- Net benefit is money; the ROI ratio is a separate number.
- Decide on a fixed period, not on one good or bad week.
:::

::: {.assignment}
::: {.box-title}
Practical assignment
:::

Use the ROI calculator with your own timed log for two weeks before and two weeks after. Record the net monthly benefit and the decision.
:::
:::
:::


::: {.part-navy}
# Chapter 15: Business Implementation Roadmap

::: {.chapter-tag}
PART IV · CHAPTER 15
:::

::: {.objectives}
::: {.box-title}
Learning objectives
:::

- Plan a 90-day roadmap with one process at a time.
- Write exit checks for each phase.
- Set up a governance page with named owners.
:::


This final chapter brings the book together into a 90-day plan. It assumes you have worked through the earlier chapters, or you are ready to use the tools in them. The plan is deliberately small: one process at a time, measured, then extended.

## The principle: one process, then the next


![Figure 15.1 — The 90-day roadmap with an exit check for each phase. Conceptual diagram.](diagrams/10-roadmap-90-days.svg)

Projects that try many things at once are hard to measure and hard to stop. Your roadmap should have one active process at any time, with a clear decision point before the next begins.

## Days 1–14: Assess and choose

- Complete the readiness assessment (Chapter 2).
- Choose one task and record its baseline for at least two weeks.
- Write the business facts sheet (Chapter 4) and the data classification rules (Chapter 13).
- Choose a tool using the method in Chapter 3, and record its price and data-use terms with the date.

**Exit check:** one task, one baseline, one tool, one named reviewer.

## Days 15–45: Pilot

- Run the prompt or workflow on five to ten real examples, with a person reviewing every output.
- Log time, errors and corrections.
- Update the prompt and the facts sheet after each error.

**Exit check:** the reviewed error rate is known, and the net time saving is measured, including checking time.

## Days 46–75: Operate and measure

- Use the process for all relevant cases, keeping review in place.
- Continue the measurement log.
- Write the first SOP for the process (Chapter 10).

**Exit check:** the continue, revise or stop decision (Chapter 14) is written for this process.

## Days 76–90: Extend or stop

- If the decision is "continue", choose the next process from your Chapter 2 list and repeat from Day 1 with the same method.
- If the decision is "revise", change one variable and run a second measurement period.
- If the decision is "stop", record why, and keep the facts sheet and redaction rules, which are useful regardless.

## The governance page

Keep one page with:

1. Approved tools and the data classes each may receive
2. The reviewer for each AI-assisted process
3. The measurement log location
4. The review schedule (monthly is a sensible default)
5. The name of the person who decides to continue, revise or stop

## Budget planning

Plan the budget before the pilot: subscriptions, usage charges, your time for setup and review, and professional fees for any tax, legal or privacy question. Record each figure with its date and source. Do not commit to a budget based on any single vendor's claim.

## Roadmap checklist

- [ ] One process is chosen and measured.
- [ ] Tool price and data terms are recorded with the date.
- [ ] Reviewer and escalation are named.
- [ ] Measurement log is running.
- [ ] Decision date is in the calendar.

## Final word

AI is most useful to a small business when it is treated like a capable but inexperienced assistant: quick at drafting, sorting and summarising, and always supervised. The methods in this book are designed so that you can check every result yourself, and that is the habit to keep.

*This book provides general educational guidance. It does not provide legal, tax, accounting, financial or investment advice. Consult a qualified professional for decisions in those areas.*

::: {.endmatter}
::: {.takeaway}
::: {.box-title}
Key takeaways
:::

- One process at a time; extend only after an exit check passes.
- Every phase ends with a written check.
- The governance page names who approves tools, data and decisions.
:::

::: {.assignment}
::: {.box-title}
Practical assignment
:::

Complete the 90-day planner in the toolkit for one process. Write the exit check for each phase and name the person who decides continue, revise or stop.
:::
:::
:::


# Appendix A: Practical Tool Tutorials

Each tutorial follows the same ten headings. **No screenshots are included**: interfaces change too often for a screenshot to stay accurate, and no simulated interface is presented as a screenshot. **No tutorial output is marked as tested**: the author has not run these prompts against an AI service. Use each tutorial on a synthetic example first, then record your own result.

Settings and features below were checked against the vendor's own help or privacy page on 2 December 2026, as listed in A6. Vendor pages change; check them on the day you act.

## A1. Chat assistants (ChatGPT, Claude, Gemini, Microsoft Copilot): data settings first

**1. Business objective.** Set up one chat assistant for drafting and summarising, without sending personal or confidential data by accident.

**2. Required tools.** One account for the assistant you have chosen, with the business plan where your data needs it. Your own list of synthetic test documents.

**3. Input preparation.** Create a synthetic practice file: a fake price list, a fake customer enquiry with invented names. Never use real customer data for the first test.

**4. Step-by-step instructions.**

- *ChatGPT:* OpenAI's ChatGPT Business overview (help.openai.com/en/articles/8792828-chatgpt-business-overview, read 2 Dec 2026) says: "OpenAI won't train on your workspace's data." The page names no data setting and does not say "by default". Check your workspace settings and record what you see, with the date.
- *Claude:* Anthropic's privacy help article "How do I change my model improvement privacy settings?" (privacy.claude.com/en/articles/12109829, read 2 Dec 2026) covers the consumer plans (Free, Pro and Max). It places the setting under Settings, then Privacy, as a toggle labelled "Help Improve our AI models", and says commercial products are covered in a separate article. This book does not state any retention period for it. Check the setting in your own account, and check the provider's current terms, including for Team and Enterprise plans, before using it for business data.
- *Gemini:* review **"Gemini History"**. Google's Gemini Apps privacy hub (support.google.com/gemini/answer/13594961, read 2 Dec 2026) states that, depending on your settings, Google also uses your history to train generative AI models. Google notes that if you have a work or school account, your use of Gemini may be subject to different data-handling terms.
- *Microsoft Copilot (Microsoft 365):* Microsoft's privacy page for Microsoft 365 Copilot (learn.microsoft.com, "Data, Privacy, and Security for Microsoft Copilot", read 2 Dec 2026) states that prompts, responses and data accessed through Microsoft Graph are not used to train foundation models. Confirm this applies to your licence and tenant settings with your administrator.

**5. Copy-ready prompt (untested in this environment).**
```
You are helping a small business owner. Using only the synthetic price list below, write a reply to the customer enquiry. Keep every price exactly as written. If the enquiry asks for something not in the list, write "NOT IN LIST: [item]". Price list: [paste]. Enquiry: [paste]
```

**6. Actual tested output.** None. The author has not run this prompt; record your own result.

**7. Output verification.** Check every price, date and name in the reply against the price list. Check for any promise not in the list. Confirm that the data settings above are the ones your account shows.

**8. Common errors.** Pasting real customer data before checking the setting. Assuming a business plan has the same settings as a personal account. Trusting a reply that adds a discount that was never offered.

**9. Business implementation guidance.** Choose one tool. Set the training setting and record the date you checked. Write the staff rule in Chapter 13: which data classes may be pasted, and into which account.

**10. Expected limitations.** Settings, plan names and retention periods change. The tutorial cannot tell you the setting in your own account; only your account screen can.

## A2. Google Sheets: formulas for the business worksheets

**1. Business objective.** Build a cash-flow view and a stock check that recalculate correctly.

**2. Required tools.** A Google account with Google Sheets. The worksheets in the Editable Business Toolkit.

**3. Input preparation.** Enter synthetic opening cash and monthly flows. Keep one row per month.

**4. Step-by-step instructions.**

- Put opening cash in B2 and cash in and cash out in C2 and D2.
- In E2 enter `=B2+C2-D2` for closing cash. Copy the formula down, with each opening cell linked to the previous closing cell.
- For a stock reorder check, use `=IF(Q2<=N2,"YES","NO")` to flag items at or below the reorder point (Google's function list confirms the IF syntax as `IF(logical_expression, value_if_true, value_if_false)`).
- For a count of items above a threshold, use `COUNTIF(range, criterion)`, which the function list confirms.
- Use `ROUNDUP(value, [places])` to round an order quantity up to whole units; the toolkit uses it, and Google's function list gives that syntax. With `places` left out, it rounds up to a whole number.

**5. Copy-ready prompt (untested in this environment).**
```
Here is a monthly cash table (below) with columns month, opening cash, cash in, cash out. Write the spreadsheet formula for closing cash in each row, and the formula for the next month's opening cash. Explain each formula in one sentence. Do not calculate values. Table: [paste]
```

**6. Actual tested output.** The worksheet formulas were recalculated in LibreOffice, not in Google Sheets. Recalculate one month by hand in your own copy before you rely on it (step 7).

**7. Output verification.** Recalculate one month by hand. Confirm that closing cash equals opening plus cash in minus cash out.

**8. Common errors.** Opening cash not linked to the previous closing cash. Blank cells treated as zero without a check. Ranges that do not cover the new rows.

**9. Business implementation guidance.** Keep the formulas in one sheet, lock them, and check totals against the bank statement each month.

**10. Expected limitations.** Google's function list changes. Confirm each function before using it in a business record.

## A3. Microsoft Excel: the same worksheet logic

**1. Business objective.** Run the same cash-flow and reorder checks in Excel.

**2. Required tools.** Microsoft Excel and the toolkit workbook.

**3. Input preparation.** Synthetic data only, as in A2.

**4. Step-by-step instructions.** The formulas are the same as in A2 (`=B2+C2-D2`, `=IF(...)`, `=COUNTIF(...)`, `=ROUNDUP(...)`). Use the same layout, and record the Excel version you used, since function support varies between versions. Check the function's syntax in Microsoft's own function reference for your version.

**5. Copy-ready prompt (untested in this environment).**
```
I use Microsoft Excel. For the table below, write one formula per column that calculates closing cash, and explain what each argument means. Do not assume any function is available unless I say so. Table layout: [describe columns]
```

**6. Actual tested output.** None. The author has not tested these formulas in Excel; check one row by hand (step 7).

**7. Output verification.** As in A2. Compare the result with a manual calculation for one row.

**8. Common errors.** Mixing relative and absolute references. Formulas copied into merged cells.

**9. Business implementation guidance.** Use one tool for the worksheet of record and do not keep two versions in parallel.

**10. Expected limitations.** This tutorial does not cover macros or add-ins.

## A4. Canva: visuals for marketing content

**1. Business objective.** Make a consistent social image from an approved fact sheet, with the brand colours and no unlicensed images.

**2. Required tools.** A Canva account. The brand colour list from your brand standards.

**3. Input preparation.** Write the approved text first. Choose images only from sources whose licence you have checked.

**4. Step-by-step instructions.** Create a design at the size the platform offers for your channel. Add the approved text, then set the brand colours. Check each image's licence in the platform before publishing. Keep a record of the licence for every asset.

**5. Copy-ready prompt (untested in this environment).**
```
Write the text for one square social image, under 25 words, from this approved fact sheet only: [paste]. Give a headline and one supporting line. Mark any claim that is not in the fact sheet as NOT IN SHEET.
```

**6. Actual tested output.** None.

**7. Output verification.** Check every word in the design against the approved fact sheet. Check the licence record.

**8. Common errors.** Using a template image whose licence does not cover commercial use. Text too small on a phone screen.

**9. Business implementation guidance.** Keep a brand kit: colours, fonts and approved text blocks. Check the design on a phone before posting.

**10. Expected limitations.** Platform features, licence terms and plan limits change. Read the platform's current licence page for each asset type.

## A5. No-code automation platforms (general method)

**1. Business objective.** Connect one form to one sheet with a validated AI step and a human approval point.

**2. Required tools.** Any no-code workflow platform you have chosen after reading its pricing and data terms, a test form and a test sheet.

**3. Input preparation.** Data map and design card, as in Chapters 12 and the workbook.

**4. Step-by-step instructions.** Build against the test copy only. Add the trigger, then one step at a time. After each step, run one test record. Add the log step. Run the eight standard test cases from the workbook before switching on the live form.

**5. Copy-ready prompt (untested in this environment).**
```
Here is my design card (below). List the steps in the order the platform will run them, the test case that proves each step, and every point where a person must approve. Do not add steps not on the card. Card: [paste]
```

**6. Actual tested output.** None. This is a general method; the author has not built it on a specific platform.

**7. Output verification.** Run the test matrix. Each case must pass before the live form is connected.

**8. Common errors.** Building against live data. Duplicate submissions. Missing required fields.

**9. Business implementation guidance.** Keep the design card and test log with the automation. Review them monthly.

**10. Expected limitations.** This is a method, not a specific platform. Platform features and prices must be checked on the vendor's own pages.

## A6. Sources checked for this appendix

Each vendor statement in this appendix was read on the vendor's own page on the date shown. Pages change; read them again before you act.

| Item | Source (see References) | Date | What it confirmed |
|---|---|---|---|
| ChatGPT Business data | OpenAI Help Center | 2 Dec 2026 | "OpenAI won't train on your workspace's data." |
| Claude consumer setting | Anthropic privacy help | 2 Dec 2026 | Toggle name and location for Free, Pro and Max; commercial products covered separately |
| Gemini history and training | Gemini Apps privacy hub | 2 Dec 2026 | "Gemini History"; history used for training depending on settings; work or school accounts may have different terms |
| Microsoft 365 Copilot training | Microsoft Learn privacy page | 2 Dec 2026 | Prompts, responses and Microsoft Graph data not used to train foundation models |
| Sheets IF, COUNTIF, ROUNDUP | Google Sheets function list | 2 Dec 2026 | Syntax as quoted in A2 |
| Excel functions | Not checked for this book | — | Check Microsoft's function reference for your version |


# Appendix B: Case Studies (Hypothetical)

**All six case studies are hypothetical.** The businesses, owners and numbers are invented to illustrate the method. No real business results are claimed. Use them as worked examples, then build your own case from your own records.

Each case follows the same structure: the original problem, the existing manual process, the AI-assisted process, implementation steps, required tools, cost considerations, human verification, risks and limitations, and performance measurement.

## B1. Retail: a homeware shop and reorder checks

**Original problem.** A small homeware shop ran out of its three best-selling items twice in one quarter.

**Existing manual process.** The owner counted shelves on Friday and ordered by feel.

**AI-assisted process.** A weekly sheet records the last eight weeks of sales for each item. The four-week average and the reorder point are calculated by formula. An AI chat assistant drafts the supplier order email; the owner checks quantities and approves.

**Implementation steps.** Set up the sheet with synthetic data first. Agree lead times with suppliers in writing. Run the sheet alongside the manual process for four weeks.

**Required tools.** A spreadsheet; a chat assistant with the training setting checked; the email account.

**Cost considerations.** Time to set up; the chat assistant subscription; the owner's checking time.

**Human verification.** The owner checks every quantity against the sheet before sending.

**Risks and limitations.** A promotion can distort the average; the sheet needs a promotion flag. Lead times change.

**Performance measurement.** Stock-outs per month; orders corrected before sending; time per weekly order.

## B2. E-commerce: a small online seller and returns

**Original problem.** Returns took a week to process, and customers asked the same questions about return conditions.

**Existing manual process.** Each return email was answered individually from memory.

**AI-assisted process.** A written returns policy and a short FAQ form the knowledge base. A chat assistant drafts replies that quote only the policy. Any refund decision goes to the owner.

**Implementation steps.** Write the policy and FAQ. Test ten synthetic return messages. Route refund requests to the owner.

**Required tools.** Store email; a chat assistant; the FAQ page.

**Cost considerations.** Writing time; assistant subscription; owner review time.

**Human verification.** Every refund and every reply quoting a date is checked.

**Risks and limitations.** An assistant may invent a policy term if the knowledge base is silent. The FAQ must say what to do when it is silent.

**Performance measurement.** Average days to first reply; number of replies corrected; repeat questions.

## B3. Service business: a bookkeeping practice for small clients

**Original problem.** Clients sent receipts in batches at month-end, and the practice spent days matching them.

**Existing manual process.** Receipts were typed into a ledger by hand.

**AI-assisted process.** Clients upload receipts weekly. An AI step drafts the date, supplier and amount for each receipt. A bookkeeper checks each draft against the image before posting.

**Implementation steps.** Agree a receipt routine with clients. Test the draft step with fifty synthetic receipts. Set a rule that totals are recalculated.

**Required tools.** A document intake folder; a spreadsheet; an AI tool used only on redacted images or text.

**Cost considerations.** Tool subscription; the bookkeeper's checking time; client onboarding.

**Human verification.** Every posted entry is checked by a bookkeeper. Any unclear item is queried.

**Risks and limitations.** Receipts with personal data must be redacted first. The practice must check the data terms of any tool it uses.

**Performance measurement.** Hours per client per month; query rate; entries corrected after posting.

## B4. Restaurant: a café and supplier orders

**Original problem.** Supplier orders were placed late, causing waste and shortages.

**Existing manual process.** The chef texted orders from memory.

**AI-assisted process.** A par-level sheet lists the minimum stock for each ingredient. The sheet flags items below par. An AI chat assistant drafts the order text, using only the flagged quantities. The chef approves before sending.

**Implementation steps.** Set par levels with the chef. Test the flag logic with synthetic stock counts. Start with one supplier.

**Required tools.** A spreadsheet; a messaging app; a chat assistant.

**Cost considerations.** Time to set par levels; subscription; the chef's approval time.

**Human verification.** The chef approves each order. The owner checks the weekly waste log.

**Risks and limitations.** Par levels change with the menu and season; they need reviewing monthly.

**Performance measurement.** Waste per week (recorded in the café's own log); late orders; stock-outs.

## B5. Professional services: a consultancy's proposals

**Original problem.** Proposals took three days to write, and they often repeated earlier wording with errors.

**Existing manual process.** Each proposal was copied from the last one and edited by hand.

**AI-assisted process.** A library of approved sections (scope, timeline, terms) is kept with dates. An AI tool drafts a proposal from the approved sections and the client's discovery notes. A senior consultant checks every claim and every price.

**Implementation steps.** Build the section library from three past proposals. Test the drafting step on two synthetic briefs. Set the review checklist.

**Required tools.** Document editor; section library; a chat assistant with the business training setting confirmed.

**Cost considerations.** Library-building time; subscription; senior review time.

**Human verification.** Every price, date and claim is checked against the library and the price list.

**Risks and limitations.** Confidential client details must not reach an unapproved tool. Proposal terms need the firm's legal review.

**Performance measurement.** Days from brief to proposal; corrections found in review; proposals accepted (recorded in the firm's own log).

## B6. Small manufacturing: a workshop's quality notes

**Original problem.** Quality issues were discussed in the workshop, but the reasons were not recorded, so the same defects returned.

**Existing manual process.** The supervisor wrote notes on paper at the end of the shift.

**AI-assisted process.** Notes are typed into a log with a fixed list of defect types. An AI step groups the notes by type each week and quotes the original lines. The supervisor confirms each group.

**Implementation steps.** Agree the defect list with the team. Test the grouping with fifty synthetic notes. Review the groups in the weekly meeting.

**Required tools.** A spreadsheet log; a chat assistant used on the anonymised log.

**Cost considerations.** Team time to agree the list; subscription; the supervisor's review time.

**Human verification.** The supervisor confirms each group and checks a sample of quoted lines against the original notes.

**Risks and limitations.** Notes may describe people rather than process; the log must focus on the process. Wrong groups can hide a real problem.

**Performance measurement.** Repeat defects per month (from the log's own counts); time to resolve the top defect type.


# Appendix C: Leading Your Team and Handling AI Errors

The chapters of this book are written for the owner. In most small businesses, though, the owner is not the only person who will use an AI tool. A receptionist drafts replies, a bookkeeper categorises transactions, a sales assistant writes follow-ups. Whether AI helps or harms the business depends on how those people use it every day, and on what happens on the day an AI draft goes wrong.

This appendix covers two things the chapters touch on only briefly: bringing a team into AI use in a controlled way, and handling an error once it has reached a customer, a payment or a record. Chapter 13 gives the one-page staff rules; this appendix shows how to introduce them, train against them, check that they are followed, and respond when they are not.

## C1. Three roles, whatever the size of the team

Even in a business of two people, separate three roles for every AI-assisted task. One person may hold more than one role, but the roles should be written down.

| Role | What the role does | What the role must not do |
|---|---|---|
| User | Runs the prompt, using approved inputs only, and records the output. | Send, pay or change a record on the strength of an unchecked draft. |
| Checker | Compares the draft with its source and approves, corrects or rejects it. | Check their own draft for payments, legal documents, personal data or significant customer commitments. Routine low-risk replies built only from approved answers, with redacted data, may be self-checked if another person reviews a sample each month. |
| Owner of the task | Decides whether the task uses AI at all, sets the rules and reviews the results monthly. | Delegate the decision to keep or stop the task. |

The rule that a person should not check their own draft matters most where an error is costly. In a one-person business it is not always possible. A delay between drafting and checking, and reading the output against the source line by line, is an optional practice for low-risk work only; it is not equivalent to an independent check. For anything that reaches a payment, a legal document, personal data or a significant customer commitment, either arrange a check by another person (a trusted colleague, your bookkeeper or adviser) or defer the step until such a check is possible.

## C2. Introducing AI to the team in five steps

A tool introduced without explanation or rules is easy to misunderstand or misuse. A short, deliberate introduction reduces both risks.

1. **Explain the purpose in one sentence.** Name the task and the reason. For example: "We will use an assistant to draft first replies to booking questions, so that replies go out the same morning." Avoid vague statements about transforming the business.
2. **Show the working rule.** Draft, check, decide (Chapter 1). Show one example in which the draft was wrong and the check caught it. People trust a process more when they see it fail safely.
3. **Agree what stays with people.** List the decisions the tool never makes: refunds, prices, complaints about safety, anything legal, anything involving personal data that has not been redacted. Write the list on the one-page staff rules.
4. **Train on synthetic examples.** Use invented customers and invented numbers for every practice task (section C3). No real personal data is used in training.
5. **Review after four weeks.** Ask each person what worked, what did not, and what they stopped doing. Record the answers on the governance page (Chapter 15).

## C3. A one-hour training session

The session below fits a small team in one hour. Run it before anyone uses the tool on real work.

| Time | Activity | Output |
|---|---|---|
| 0–10 min | Purpose and working rule; the list of decisions that stay with people. | Everyone can state the rule in their own words. |
| 10–20 min | The data rules: what may be pasted, what must be redacted, which account and settings to use (Chapter 13). | Each person has checked the settings on their own account. |
| 20–40 min | Practice: each person runs two prompts from the prompt library on synthetic inputs. | Two drafts per person, saved. |
| 40–55 min | Checking: people swap drafts and check them against the synthetic source, marking every unsupported statement. | A list of the errors found. |
| 55–60 min | Questions, and who to ask when unsure. | A named contact. |

Keep the drafts and the list of errors from the session. They are the start of your own record of how the tool fails on your kind of work, which is more useful than any general list.

## C4. A practical skill check

Before a person uses the tool on live work, ask them to complete five short synthetic tasks. The check is practical, not a test of knowledge about AI.

1. Redact a short customer message that contains a name, a phone number and an order number, before pasting it.
2. Run a reply prompt from the business facts sheet, and mark any statement in the draft that is not on the sheet.
3. Check a draft invoice explanation against its invoice and find the one deliberate error you planted in it.
4. Decide, for three short requests, which can be drafted by the tool and which must go to a person, and say why.
5. Record the time taken and the result in the log format your business uses.

**Pass rule:** all five completed, the planted error found, no personal data pasted, and the three routing decisions consistent with your written list. A person who does not pass repeats the task with a colleague, not alone.

## C5. Answering the team's concerns honestly

People raise concerns about AI tools for good reasons. Answer them with what your business has actually decided, not with general reassurance.

- **"Will this replace my job?"** Say what the tool is being used for and what it is not. If you have not decided the wider question, say so. Do not promise what you have not decided.
- **"What if it gets something wrong and I get blamed?"** Explain the checker role and the incident process (section C6): an error that passes a check is a process failure first, and the process is fixed.
- **"Is it safe to put customer details in it?"** Show the data rules and the settings you checked, with the date you checked them. If a type of data is not allowed, say so plainly.
- **"It takes longer to check than to write it myself."** Sometimes that is true. Measure it (Chapter 14). If the net time saved is not positive after the test period, stop using the tool for that task.

## C6. When an AI error reaches a customer or a record

Sooner or later a draft with an error will be sent, paid or recorded. The aim is not to pretend this will never happen, but to find it quickly, limit the harm, and change the rule that let it through.

**What counts as an incident.** Any case in which an AI-assisted output, after the check, caused or could have caused: a wrong statement to a customer; a wrong amount paid, invoiced or recorded; personal data shared where it should not have been; or a commitment the business did not intend to make.

**Three severity levels.** Use simple levels so that people can decide quickly.

| Level | Examples | Who is told, and when |
|---|---|---|
| Low | A typo or a tone problem in a customer message; an internal summary with a minor error that was corrected before use. | Task owner, at the next weekly review. |
| Medium | A wrong date, price or quantity sent to a customer; a miscategorised transaction found at month end. | Task owner, the same day. |
| High | Personal data shared in error; a payment made to the wrong account or for the wrong amount; a commitment with legal or financial effect. | The owner of the business immediately, and your professional adviser where needed. |

**The response, in six steps.**

1. **Stop.** Pause the task that produced the error until step 6 is complete.
2. **Contain.** Prevent further harm: recall or correct the message, stop the payment if possible, restrict access to shared data.
3. **Correct.** Put the record right and tell the affected customer or supplier what was wrong and what you have done, in plain words.
4. **Check obligations.** If personal data was involved, check with your adviser whether you must notify anyone. Notification rules differ between countries and change over time; this book does not state them.
5. **Record.** Write the incident in the log below, the same day.
6. **Fix the rule.** Change the prompt, the check, the inputs or the decision list so that the same error is caught next time. Restart the task only when the fix is written down, tested on synthetic cases that reproduce the original error, and approved by the task owner.

**The incident log.**

| Field | What to write |
|---|---|
| Date and task | When it happened, and which AI-assisted task produced the output. |
| What happened | The output, what was wrong, and who or what it reached. |
| Level | Low, medium or high. |
| How it was found | By the checker, by the customer, at month end, or another way. |
| Containment and correction | What was done, and when. |
| Root cause | The prompt, the input, the check, or the decision list. |
| Rule change | What was changed to prevent a repeat, and who approved it. |
| Restart date | When the task resumed. |

### Prompt (untested in this environment): drafting a short incident summary for the log

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
From the notes below, fill these fields for an incident log: what happened, who or what it reached, how it was found, what was done and when. Use only the facts in the notes. Write NOT IN NOTES for any field the notes do not answer. Do not suggest a root cause; a person decides that. Notes: [paste]
```

## C7. The monthly team review

Once a month, spend twenty minutes with everyone who uses the tool. Keep the agenda fixed so that the review takes place even in busy months.

1. **Results.** The measure for each AI-assisted task (Chapter 14), against its baseline.
2. **Incidents.** Every entry in the incident log, and whether its rule change has worked.
3. **Near misses.** Errors caught by the checker. These show where the prompt or inputs are weak, before an incident occurs.
4. **Settings and costs.** Any change to the tool's terms, settings or price since the last review.
5. **Decisions.** Keep, change or stop each task, with the reason recorded on the governance page.

## Hypothetical example

*A hypothetical four-person bakery with a catering service ("Crumb & Co.", a fictional name) introduced an assistant for drafting replies to catering enquiries. The owner ran the one-hour session using invented enquiries and invented prices. In the swap-and-check exercise, two of the four drafts quoted a delivery charge that was not on the facts sheet; the team added "Do not quote delivery charges" to the prompt before any live use.*

*In the third week, a reply sent to a real customer gave the wrong date for a tasting session. The checker had compared the price and menu against the facts sheet but not the date against the calendar. The owner logged a medium-level incident, called the customer the same day, and added the calendar to the checker's list of sources. At the monthly review the team found no repeat. The figures and events are invented for illustration.*

## Checklist

- [ ] User, checker and task owner are written down for every AI-assisted task.
- [ ] The team has had the one-hour session, using synthetic data only.
- [ ] Each person has passed the five-task skill check before live use.
- [ ] Concerns have been answered with the business's actual decisions.
- [ ] Incident levels, the six-step response and the incident log are in place.
- [ ] The monthly team review has a fixed date and agenda.

## Common mistakes

- **Giving everyone access on the same day without training.** Errors arrive before rules do.
- **Checking your own draft for costly work.** The same blind spot that made the error misses it.
- **Treating an incident as one person's fault.** The process failed; fix the rule.
- **Restarting a paused task before the fix is written, tested and approved.** The same error returns.
- **Skipping the review in a busy month.** That is when near misses are most likely.


# References

First read 28 November 2026 and rechecked 2 December 2026 unless stated. Each source below was opened and read on the vendor's or publisher's own page. Survey figures are quoted as the source states them, with the source's own limits.

1. Federal Reserve Bank of San Francisco. *AI Adoption Among Small Businesses: Qualitative Insights from the Small Business Credit Survey.* Community Development Research Brief 2026-01, 15 July 2026. https://www.frbsf.org/research-and-insights/publications/community-development-research-briefs/2026/07/ai-adoption-in-small-businesses-2024-sbcs/ — Used for "nearly 40% of respondents" using or planning to use AI in the 2024 Small Business Credit Survey. The brief describes its work as an initial qualitative inquiry; it is not a weighted population estimate.
2. Bookipi. *The 2026 AI Adoption Report: Global Small Business Survey.* https://bookipi.com/ai-adoption/ — Online survey of 2,121 small businesses in 17 industries, collected October 2025. Function use: marketing 36.2%, customer service 36.1%, finance 16.4%, inventory 10.9%, HR 6.4%. Barrier question asked of a subset (280 responses from web, tech and media, retail and transport businesses): 22.9% cost or unclear ROI; 18.2% integration; 12.1% data or privacy (the report notes the data or privacy option was not offered to transport businesses). Self-reported; not stated as representative.
3. OpenAI. *ChatGPT Business overview* (Help Center article 8792828) and ChatGPT Business pricing page. https://help.openai.com/en/articles/8792828-chatgpt-business-overview and https://openai.com/business/chatgpt-pricing/ — Standard seat USD 25 monthly or USD 20 billed annually per user; Premium seat USD 125 or USD 100. The help centre says a workspace can start with 1 paid seat; the pricing page says Business plans are available "starting at 2 users". The pricing page lists "No training on your business data by default."
4. Anthropic. Claude pricing page. https://claude.com/pricing — Team plan: Standard seat \$20 per seat per month billed annually (\$25 monthly); Premium seat \$100 (\$125 monthly); "For teams of 2 to 150". The Team prices show a "\$" symbol without a currency code. The Team feature list states "No model training on your content by default."
5. Anthropic. *How do I change my model improvement privacy settings?* https://privacy.claude.com/en/articles/12109829-how-do-i-change-my-model-improvement-privacy-settings — read 2 December 2026. Consumer plans only.
6. Google. Gemini Apps Privacy Hub. https://support.google.com/gemini/answer/13594961 — read 2 December 2026.
7. Microsoft. *Data, Privacy, and Security for Microsoft Copilot.* https://learn.microsoft.com/en-us/copilot/microsoft-365/microsoft-365-copilot-privacy — read 2 December 2026.
8. Google. Google Sheets function list. https://support.google.com/docs/table/25273 — read 2 December 2026 for IF, COUNTIF and ROUNDUP.

# Glossary

**AI (artificial intelligence).** Software that reads, writes, classifies, summarises or generates content from patterns learned in data.

**Automation.** A process that runs when a trigger occurs, with defined actions, checks and logs.

**Baseline.** A measured starting value (time, errors, cost) against which change is compared.

**CRM (customer relationship management).** Software for tracking customers, enquiries and sales.

**Data-use terms.** The vendor's written rules on how it stores, uses and deletes the data you submit.

**Escalation.** Passing a case to a named person because it is outside the rules, sensitive or uncertain; the AI tool does not decide it.

**Exception.** A case that the normal steps do not cover, recorded and handled by a person.

**Hallucination.** An AI output that is confident but false or unsupported by the input.

**Knowledge base.** A dated document of approved facts that an AI tool may use to answer questions.

**Net benefit.** Benefit minus all costs, including checking time, over a defined period.

**Prompt.** The instruction given to an AI tool, usually including role, context, task, constraints and format.

**Redaction.** Removing or replacing identifying information before it is shared.

**ROI (return on investment).** Net benefit divided by cost, or net benefit over a period; this book uses net monthly benefit in currency terms.

**SOP (standard operating procedure).** A written, dated set of steps for a recurring task, with an owner and exception handling.

**Synthetic data.** Invented records that look like real ones but describe no real person or business, used to test a tool or a prompt safely.

**Workflow.** A repeatable sequence of steps from a trigger to a checked output, with a named owner.
