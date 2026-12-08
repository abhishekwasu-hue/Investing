# Chapter 17: Adapting a Workflow and Writing Your Own Card

The 100 workflows in this book are starting points. Your business has its own documents, its own wording and its own risks, so most workflows need adapting, and some tasks you do are not in the book at all. This chapter shows how to adapt a recipe safely and how to write a new card that meets the same standard. The workflows you write are yours; they are not numbered with the 100.

## The full card

Each recipe in Chapters 1 to 10 shows five fields. A workflow that goes into live use needs five more.

| Field | What to write |
|-----------------|-----------------------------------------------------|
| When | The trigger: the exact situation that starts the workflow |
| Steps | Three to five numbered steps, each doable by one person |
| Check | The test a person applies to the output, in terms of the source |
| Measure | One number, with a baseline |
| Prompt | Wording with an input-safety line, placeholders in square brackets, an output format and a verification rule |
| Owner and checker | Two named people, or one person and a second pair of eyes |
| Data tier | 1, 2 or 3 (Chapter 14) |
| Source documents | The files the tool may read, with dates |
| Test set | The file of 20 cases and the last result (Chapter 12) |
| Stop rule | What makes you pause: any critical failure, or a drop in passes (Chapter 16) |

## The anatomy of a prompt

Every prompt in the book is built from the same five parts. When you write your own, put each part in its own sentence so a reviewer can see if one is missing.

1. **Input safety.** A line saying the text must be synthetic or redacted.
2. **Task.** One task, in one sentence, with its limit: "under 100 words", "five folders", "20 rows".
3. **Source boundary.** What the tool may use: "use only the policy text below".
4. **Output format.** Columns, headings or a fixed phrase for the refusal, such as NOT COVERED.
5. **Verification rule.** What the tool must show so that you can check it: the source sentence for each fact, arithmetic written out, a marker for anything not in the input.

A weak prompt and a stronger one, for a task close to workflow 22:

> Weak: Write a nice description of our new kettle.

> Stronger: Using only the specification below, write a product description of under 80 words. Do not add any feature, number or claim that is not in the specification; write MISSING where you would need one. After the description, list each claim with the specification line it comes from. Specification: [paste]

The weak version fails every one of the five parts. It cannot be tested, because no one can say what a pass looks like.

## Worked example: adapting three recipes

These examples use invented businesses and show what changes and what stays.

**1. A cleaning service adapts workflow 38, the appointment rescheduling message.** The book's version assumes a policy about notice periods. The cleaning service has a different rule: a visit moved within a short notice window is charged. The owner replaces the policy paragraph with her own, dated, and adds three test cases for the edge: a request that arrives after the window, a request for a change of address, and a request to cancel a block of visits. The check is unchanged. The measure is changed from minutes per message to the number of messages that needed a second reply from the customer.

**2. A small shop adapts workflow 51, the reorder point check.** The shop does not record lead times in days; it orders when it sees an empty shelf. Before the workflow can run, the shop must collect two things: usage per day or week from its own records, and the number of days a supplier takes. The adaptation is a data task first. Until the shop has the numbers, the workflow lists missing values and stops, which is what its prompt already tells it to do.

**3. A consultancy adapts workflow 14, the call summary.** The book version summarises a call with a client. The consultancy wants to use it for internal team meetings. The input now holds staff names rather than client data, so the staff names are replaced by roles before pasting (tier 2) or the input is treated as tier 3, and the check changes: each action item must name an owner who was present, and the owner confirms it.

In each case the adaptation did four things: it changed the source, it changed or added test cases, it kept the check, and it re-ran the test before use.

## A five-question screen for a new workflow

Before you write a card for a task that is not in the book, answer five questions in writing.

1. Does the task repeat at least a few times a month? (Chapter 11)
2. Can you point to the source the tool will be allowed to use?
3. Can a person check the output against that source in a few minutes?
4. What is the worst result if an error slips through? Score it 1 to 3.
5. Does the input fall in tier 3? If so, can it be redacted or replaced with placeholders?

If the answer to question 2 or 3 is no, do not automate it yet. Write down what would make it possible, such as a written policy, a price list or a template.

## Prompt for reviewing a card

**Prompt (untested in this environment):**
```
Use synthetic or redacted data only. Review the workflow card below against this list: trigger stated, steps numbered, check stated in terms of a source, one measure, prompt contains an input-safety line, a task limit, a source boundary, an output format and a verification rule. Return a table with columns: Item, Present (yes or no), Quote from the card, Gap. Do not rewrite the card. If an item is missing, write MISSING in the Quote column. Card: [paste]
```

**Check:** confirm that each quote appears in the card, and that every "yes" is justified by the quote.

## Checklist

- Five original fields plus owner, tier, sources, test set and stop rule.
- The prompt has all five parts, each in a separate sentence.
- The source documents are named and dated.
- Test cases include at least one missing-input case and one out-of-scope case.
- The card was tried on three real examples, with the output checked, before use.

## Common mistakes

- Copying a recipe without replacing its policy or price source.
- Writing a prompt that cannot fail.
- Combining two tasks in one card.
- Skipping the stop rule because "we will notice".
