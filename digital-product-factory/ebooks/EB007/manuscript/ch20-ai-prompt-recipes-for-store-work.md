# Chapter 20: AI Prompt Recipes for Store Work

A prompt is an instruction to an AI tool. A good prompt for store work does three things: it supplies only the facts the tool should use, it asks for a result in a form you can check, and it tells the tool what to do when it does not know. This chapter gives the rules for what you may paste, the five parts of a safe prompt, eight recipes for store tasks, and a way to test a prompt before you rely on it. Every prompt in this book is untested against a live tool. They have been checked only for wording. Test each one yourself on invented data and keep the record.

## Three classes of data

Before pasting anything, classify it.

| Class | What it is | May you paste it? |
|------------------------------------------------|----------------------------------------------------|----------------------------------------------------|
| Green | Invented examples, your own product facts that you would publish, public information | Yes |
| Amber | Your own business data with no personal data: sales by item, costs, stock counts, supplier names as codes | Only after you have read the terms of the tool you use. This book does not state any tool's terms; read them yourself. Replace supplier names with codes if in doubt |
| Red | Anything that identifies a customer or staff member (names, addresses, phone numbers, email, order histories linked to a person), payment or bank details, passwords, supplier contracts and prices you have agreed in confidence | No. Replace with codes first, or do not use the tool for this task |

A prompt that asks the reader to paste unredacted personal data is a faulty prompt. Every prompt in this book starts with a line telling you to use synthetic or redacted text only. Keep that line when you adapt a prompt.

## Five parts of a safe prompt

1. **Input line.** Say what the facts are and put them in square brackets, such as [paste weekly sales].
2. **Task.** One task, with a verb: calculate, list, classify, draft.
3. **Limits.** What the tool must not do: do not change a value, do not recommend, do not add a fact, do not decide.
4. **Format.** The shape of the answer: a table, a list, a number of words.
5. **Check.** Tell the tool to mark anything it cannot match to the input, for example NOT IN INPUT. Then you check the output yourself against the source.

A prompt without a limit tends to produce an answer that sounds complete. A prompt with a "mark as NOT IN INPUT" rule makes gaps visible.

## Eight recipes

Each recipe has the prompt, a line saying what you must verify and a line saying what the recipe cannot do.

### Recipe 1: Tidy a product title to the naming pattern

**Prompt (untested in this environment):**

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Rewrite each product title in this list to follow the naming pattern "type, attribute, size" exactly as in these examples: [paste three correct examples]. Titles: [paste]. Keep every fact in the original title. Do not add a colour, size or material that is not in the original. If a title is missing a part, write MISSING in that part.
Return a table with the original and the rewritten title side by side.
Verify that the rewritten title contains no fact that is not in the original; mark anything uncertain as CHECK.
```

**You verify:** each rewritten title against the product, on a sample of ten. **It cannot:** know whether two titles are the same product.

### Recipe 2: Summarise a delivery log

**Prompt (untested in this environment):**

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
From this delivery log (order number, supplier code, date promised, date received, quantity ordered, quantity delivered, quantity damaged), calculate for each supplier code the number of deliveries, the number on time (received on or before the date promised), the number in full and undamaged, the number on time and in full, and units usable as a percentage of units ordered. Log: [paste]
Return one table with one row per supplier code and show the arithmetic for one supplier.
Check that the deliveries counted equal the rows in the log; mark anything you cannot compute as NOT IN INPUT.
```

**You verify:** one supplier by hand. **It cannot:** tell you why a delivery was late.

### Recipe 3: Sort variance notes into the fixed cause list

**Prompt (untested in this environment):**

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
For each investigation note below, choose one cause from this fixed list: counting error, unrecorded sale, supplier shortage, damage not written off, return not recorded, unknown. Quote the words in the note that support your choice. If the note does not support any cause, answer NEEDS REVIEW. Do not invent a cause and do not combine causes. Notes: [paste]
Return a table with the columns note number, cause, quoted words.
Verify that every quote appears in the note; mark any that do not as NOT IN INPUT.
```

**You verify:** every NEEDS REVIEW and a sample of the rest. **It cannot:** investigate. It only sorts what you have written.

### Recipe 4: Draft a product description from supplied facts

**Prompt (untested in this environment):**

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Write a product description of up to 60 words using only these facts: [paste facts: type, size, material, colour, care, what is in the box]. Do not add any claim about quality, safety, origin, performance or comparison that is not in the facts. Do not mention a price.
Return the description as plain text, then a list of the facts used.
Check that every fact in the description appears in the list I gave; mark any addition as NOT IN INPUT.
```

**You verify:** every claim against the product and the supplier's information. **It cannot:** know what is true of your product, or check labelling rules for your market.

### Recipe 5: Route a customer message

**Prompt (untested in this environment):**

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Classify each message below into exactly one of these categories: ORDER STATUS, RETURN, PRODUCT QUESTION, COMPLAINT, OTHER. If a message mentions a refund, damage, a safety concern or a legal threat, add the flag ESCALATE. Do not write a reply and do not promise anything. Messages: [paste messages with personal details removed]
Return a table with the columns message number, category, flag.
Verify that every message has exactly one category; mark any message you cannot classify as NEEDS REVIEW.
```

**You verify:** all ESCALATE items, and a sample of the others. **It cannot:** reply for you or decide a refund.

### Recipe 6: Draft a shift handover note

**Prompt (untested in this environment):**

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Arrange these shift notes into the sections Stock, Orders, Prices, Returns, Supplier, Customer, Problems, Next person must. Use only the notes. Where a note says what is not yet known, keep that wording. If a section has no notes write NONE. Do not add actions or deadlines that are not in the notes. Notes: [paste]
Return the note as short bullet points under each section heading.
Check that every bullet traces to a line in my notes; mark any addition as NOT IN INPUT.
```

**You verify:** against your own memory of the shift. **It cannot:** know what you forgot to write.

### Recipe 7: Summarise the weekly measures

**Prompt (untested in this environment):**

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Here are the weekly measures for four weeks: [paste measure, weekly values, how each was counted]. For each measure, state the first and last value and the change, with the arithmetic. Do not state causes, do not predict and do not judge whether a change helps or hurts. List any measure where the way of counting changed.
Return a table with one row per measure, then up to three plain sentences describing the changes only.
Verify that every number appears in my input; mark anything else as NOT IN INPUT.
```

**You verify:** the arithmetic of two measures. **It cannot:** tell you what caused a change.

### Recipe 8: Make a training quiz from a procedure

**Prompt (untested in this environment):**

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
From this store procedure write [number] short quiz questions with the correct answer for each, taken only from the text. Include at least two questions about what a person must decide and the tool must not. Do not add rules that are not in the text. Procedure: [paste]
Return a numbered list of question and answer pairs, and next to each answer quote the sentence of the procedure that supports it.
Check that every quoted sentence appears in the procedure; mark any answer without a quote as NOT IN INPUT.
```

**You verify:** each answer against the procedure. **It cannot:** make the procedure right.

## Testing a prompt before use

1. **Write 20 test cases** from invented data: about half ordinary cases; a few with a missing field; one or two duplicates; and several that a person must handle (for example a refund request or a safety concern).
2. **Write the expected result for each case before you run the prompt.**
3. **Run the prompt and record** each result as pass, minor error (a person would fix it in seconds) or fail.
4. **Add a rule for the must-go-to-person cases:** every one of them must be sent to a person. One miss is a fail of the prompt.
5. **Record** the prompt text, the tool and date, the results and what you changed.

A worked record: 20 test cases, 16 pass, 3 minor errors and 1 fail; 4 must-go-to-person cases and all 4 sent to a person. That is 16 of 20 = 80% fully correct, and 19 of 20 = 95% usable after a person's check. The result shows how the prompt behaved on those 20 cases. It does not show how it will behave on real data. Keep a person's check in place, test again whenever you change the prompt or the tool, and review a sample of real outputs each month.

## Hypothetical example

*A hypothetical shop ("Lantern Lane") tried the message-routing recipe on 20 invented messages, 4 of which mentioned a refund or damage. The prompt put one damage message in the wrong category and missed no escalation. The owner added a line about damaged goods, ran the 20 again, and wrote the two results in the test record. She kept a person to read every escalated message.*

## Checklist

- [ ] Data is classified before it is pasted, and red data is never pasted.
- [ ] Each prompt has an input line, one task, limits, a format and a check.
- [ ] Every prompt is tested on 20 invented cases with the expected result written first.
- [ ] Must-go-to-person cases always reach a person.
- [ ] Test records are kept with date, tool and result.

## Common mistakes

- **Pasting real customer details "just this once".**
- **A prompt with no limit and no check.**
- **Treating a good result on 20 cases as a guarantee.**
- **Letting the tool decide a refund, a price or an order.**
