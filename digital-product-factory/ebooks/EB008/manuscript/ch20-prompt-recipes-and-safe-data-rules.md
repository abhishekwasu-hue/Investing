# Chapter 20: Prompt Recipes and Safe-Data Rules

Earlier chapters each carried one prompt. This chapter collects the working method behind them: what you may paste into a tool, how a prompt is built, ten recipes you can adapt, and a way to test a prompt on synthetic data and keep the result. None of the prompts has been run against a live AI service by the author, and each is marked untested. A prompt is a draft until you have tested it yourself.

## Three data classes

Decide before you paste. Tools differ in what they store and how they use what you send. Read the current data terms of the specific tool and plan you use, on the vendor's own site, and do not assume that a paid plan or a setting protects you.

| Class | Examples | Rule |
|---|---|---|
| **Green** | Synthetic text you invented, public information, your own text with nothing sensitive | May be pasted, after you have read the tool's terms once |
| **Amber** | Your own business plans, prices, internal notes, drafts | Paste only what the task needs; check the tool's data settings first |
| **Red** | Other people's personal data, client-confidential material, passwords and access codes, account and card numbers, health or legal records | Do not paste. Use a synthetic copy that keeps the structure but changes every identifier |

A prompt that asks you to paste "the full email thread" is asking you to decide. Make that decision on purpose, every time. These rules are a habit, not legal advice, and the book has not been reviewed by a lawyer; if you handle personal data for a business, ask a qualified adviser what your obligations are.

## The anatomy of a safe prompt

Five parts, in this order:

1. **Input safety line:** a reminder to you to use synthetic or redacted text.
2. **Task:** one sentence, with a verb.
3. **Inputs:** only what the tool may use, in square brackets for you to fill in.
4. **Output format:** headings, columns or word limits.
5. **Verification instruction:** what the tool must mark (for example NOT IN INPUT) and what it must not do (invent, calculate beyond what is shown, add sources).

The fifth part does not make the output correct. It makes errors easier for you to find.

## Ten recipes

Each recipe has the prompt, a **Verify** line (what you check before using the result) and a **Limit** (what the recipe is not for).

### Recipe 1: An email from facts

**Prompt (untested in this environment):**

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Write an email of at most 120 words to [recipient role] about [purpose]. Use only these facts: [list of facts]. Return the subject line and the body as two labelled parts. Do not add any fact, date or promise that is not in the list, and mark any sentence that goes beyond the list as NOT IN FACTS.
```

**Verify:** each date, amount and promise against your facts. **Limit:** not for contracts, complaints with legal weight or anything you could not defend to the recipient.

### Recipe 2: An agenda from a purpose

**Prompt (untested in this environment):**

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Draft a meeting agenda for a meeting of [number] minutes with this purpose: [purpose]. Items to cover: [list]. Return a table with the columns: item, minutes, who leads. The minutes must add up to at most [number]; show the sum. Do not add items, and mark any item you cannot match to my list as NOT IN LIST.
```

**Verify:** the minutes sum. **Limit:** the tool does not know who should attend or decide.

### Recipe 3: Dates and commitments from a thread

**Prompt (untested in this environment):**

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
From the message thread below, return a table with the columns: commitment, who made it, date mentioned, exact quote. Include only commitments and dates that appear in the text. If a person or a date is not stated, write NOT STATED. Do not guess and do not infer. Thread: [paste]
```

**Verify:** each row against the original, especially who made the commitment. **Limit:** not a record you can rely on in a dispute without reading the thread.

### Recipe 4: Differences between two texts

**Prompt (untested in this environment):**

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Compare text A and text B below. Return a table with the columns: location, text A wording, text B wording, kind of change (wording, number, date, added, removed). Quote both versions exactly. Do not comment on which text is preferable. If the texts are identical in a section, omit it. Text A: [paste] Text B: [paste]
```

**Verify:** open both texts side by side; check that no change was missed. **Limit:** a missed change is likely in long texts; use your word processor's compare function for anything important.

### Recipe 5: Voice-note transcript to capture lines

**Prompt (untested in this environment):**

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Turn this transcript of my own voice note into capture lines for my inbox: one verb-first line per task, one line per question, one line per idea. Keep my wording where possible. Return a list under the headings Tasks, Questions, Ideas. Do not add tasks I did not mention, and mark anything unclear as UNCLEAR with the sentence it came from. Transcript: [paste]
```

**Verify:** that nothing was added or lost; compare the count of tasks you remember with the list. **Limit:** not for recordings of other people.

### Recipe 6: Questions for a discovery call

**Prompt (untested in this environment):**

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
I will talk to a possible client about [topic]. Draft 12 open questions in a numbered list, grouped under: situation, problem, constraints, decision. Do not state any fact about the client or the market, and mark any question that assumes such a fact as ASSUMES FACT. After the list, name two questions that might feel intrusive and say why.
```

**Verify:** that each question is one you are comfortable asking. **Limit:** questions only; the answers are not for the tool.

### Recipe 7: A checklist from a procedure

**Prompt (untested in this environment):**

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Convert the procedure below into a checklist of at most 12 items, each starting with a verb. Keep the order. Return the checklist as a list, then list any step you merged or split. Do not add a step that is not in the procedure; mark any step you believe is missing as POSSIBLY MISSING, without adding it. Procedure: [paste]
```

**Verify:** the checklist step by step against the procedure. **Limit:** for routines, not for safety-critical procedures.

### Recipe 8: Plain-language rewrite that keeps numbers

**Prompt (untested in this environment):**

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Rewrite the text below in plain language at a reading level suitable for a general adult audience. Keep every number, date and name exactly as written. After the rewrite, return a list of every number and date in the original and in the rewrite, side by side, in a table. Do not add or remove any claim. Text: [paste]
```

**Verify:** the number table, then read both versions. **Limit:** not for legal, medical or financial wording, where small changes alter meaning.

### Recipe 9: A formula explained, for you to test

**Prompt (untested in this environment):**

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Explain the spreadsheet formula below step by step, in a numbered list. Then give a small table of three example inputs and the result you expect for each. Say which spreadsheet program your explanation assumes. Do not claim that the formula works until I have tested it, and mark any step you are unsure about as UNSURE. Formula: [paste]
```

**Verify:** type the three examples into your own sheet and compare. Check function names in the program's own help pages. **Limit:** explanations differ between programs.

### Recipe 10: Weaknesses in my plan

**Prompt (untested in this environment):**

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Read my plan below. List up to 8 weaknesses or missing information, in a table with the columns: weakness, which part of the plan, what I would need to check. Label every line as OPINION. Do not state any fact about my market or customers, and do not rewrite the plan. Plan: [paste]
```

**Verify:** treat each line as a question to research (Chapter 16), not as a finding. **Limit:** a tool that has not seen your market cannot know what is missing from it.

## Testing a prompt

Test each prompt you intend to reuse, on synthetic input where you know the right answer. Run it five times, because the same prompt can give different output on different runs. For each run, check the output against the verify line and count the errors you find. Record the prompt name, the tool and version you used, the date, the number of runs and the errors.

### Worked example: a fictional test record

| Prompt | Runs | Runs with at least one error | Errors in total | Errors per run |
|------------------|-------|--------------|-----------|-----------|
| Email from facts | 5 | 2 | 3 | 0.6 |
| Dates and commitments table | 5 | 3 | 5 | 1.0 |
| Plain-language rewrite | 5 | 5 | 10 | 2.0 |

Three of the five runs of the plain-language rewrite had at least one error and the total errors were 10 over five runs, an average of 2.0 per run. Because all errors were found by the number table, the check works; but the prompt still needs a different wording or a human second pass before routine use. The email prompt found errors in two runs of five and the check caught them too. Five runs is a small sample. A clean test shows that the check can catch these errors, and not that the tool will never make a new one.

## Keeping a prompt library

Keep a single document with each prompt, the date it was last tested, the tool, the errors found, and a "do not use for" line. Revisit a prompt when the tool changes, since tools change without notice. Remove prompts you have not used in a quarter.

## Hypothetical example

*A fictional events planner ("Naledi Dube") saved her ten most-used prompts with test records. When her tool changed its interface, she re-ran the three dates-and-commitments tests and found that one prompt now skipped relative dates ("next Friday"). She added a line asking for any relative date to be marked and kept the check.*

## Checklist

- [ ] I know which of the three data classes my input belongs to.
- [ ] Every prompt has the five parts in the anatomy.
- [ ] Every prompt has a verify line I actually use.
- [ ] Each reused prompt was tested on synthetic input at least five times.
- [ ] The prompt library records date, tool and errors.

## Common mistakes

- **Pasting an email thread without deciding who is in it.**
- **Treating a clean test as a guarantee.**
- **Letting a tool supply a source or a figure.**
