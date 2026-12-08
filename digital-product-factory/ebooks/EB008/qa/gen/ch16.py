from h import *
SLUG = "ch16-research-and-reading-with-verification.md"

def build():
    # percent change vs base
    def pc(a, b): return (Dm(b) - Dm(a)) / Dm(a) * 100
    assert pc(5, 7) == 40 and pc(500, 700) == 40 and pc(40, 38) == Dm("-5")
    assert q(pc(8, 12), 1) == Dm("50.0")
    # share vs points
    p1, p2 = Dm(20), Dm(25)
    pt = p2 - p1; rel = (p2 - p1) / p1 * 100
    assert (pt, rel) == (5, 25)
    t_pc = tbl(["Claim as written", "What to ask", "Worked check"], [
        ["Sales rose 40%", "From what base?", f"5 to 7 units is {f(pc(5,7),0)}%; 500 to 700 is also {f(pc(500,700),0)}%. Only the second is a large change in volume."],
        ["Share went from 20% to 25%", "Points or percent?", f"It rose {f(pt,0)} percentage points, which is a {f(rel,0)}% relative rise."],
        ["Costs fell 5%", "Which costs, over which period?", f"A fall from 40 to 38 is a {f(-pc(40,38),0)}% fall of 2 units; a {f(-pc(40,38),0)}% fall on a base of 4,000 is {int(Dm(4000)*Dm(5)/100)} units."]], [3, 3, 7])
    assert pc(25, 40) == 60 and int(Dm(4000)*Dm(5)/100) == 200
    # reading queue
    Q = [("Industry report", 60, "read"), ("Long article A", 12, "read"), ("Long article B", 15, "skim"), ("White paper", 40, "skim"),
         ("Book chapter", 30, "read"), ("Newsletter run", 20, "drop"), ("Guide for a tool I may not use", 25, "drop"),
         ("Official guidance document", 50, "read"), ("Case study collection", 28, "skim"), ("Opinion piece", 6, "drop")]
    read = sum(p for _, p, a in Q if a == "read"); skim = sum(p for _, p, a in Q if a == "skim"); drop = sum(p for _, p, a in Q if a == "drop")
    total = sum(p for _, p, _ in Q)
    assert (total, read, skim, drop) == (286, 152, 83, 51)
    careful, fast = Dm(20), Dm(60)
    hours_before = Dm(total) / careful
    hours_after = Dm(read) / careful + Dm(skim) / fast
    assert q(hours_before, 1) == Dm("14.3") and q(hours_after, 1) == Dm("9.0")
    weekly = Dm(3)
    wk_b = hours_before / weekly; wk_a = hours_after / weekly
    import math
    assert (math.ceil(wk_b), math.ceil(wk_a)) == (5, 3)
    t_q = tbl(["Group", "Pages", "Speed (pages/hour)", "Hours"], [
        ["Read in full", read, "20", f(Dm(read) / careful, 1)],
        ["Skim", skim, "60", f(Dm(skim) / fast, 1)],
        ["Drop", drop, "-", "0.0"],
        ["**After sorting**", f"**{read + skim}**", "", f"**{f(hours_after, 1)}**"],
        ["Before sorting (all read in full)", total, "20", f(hours_before, 1)]], [5, 2, 3, 2])
    return f"""# Chapter 16: Research and Reading with Verification Habits

Entrepreneurs make decisions on what they read: a competitor's pricing, a rule that applies to their trade, a statistic that justifies a plan. Research is therefore part of the working day, and an unchecked claim is a risk. This chapter gives you a way to write a research question, grade the sources you find, keep a log of claims you rely on, and use AI as an assistant to the search without letting it supply the facts. None of this makes you an expert in a field. It makes you able to say what you checked.

## Start with a question and a use

A research task needs two sentences before you open a browser: the question, and what you will do with the answer.

- **Question:** "What do other small studios in my city charge for a half-day workshop?"
- **Use:** "Set my own price for the next quote, due Friday."

The use decides how much checking is worth doing. A number going into a quote you will send to a client needs a source you can show. A number used for a brainstorm does not. Write the stopping rule as well: "three sources, or one hour, whichever comes first."

## A source ladder

Grade each source as you collect it. This is a working scale for your own notes, not an academic one.

| Level | What it is | How to use it |
|---|---|---|
| **1. Primary** | The original: a law or regulation, an official statistic from the body that publishes it, a company's own published terms, a data table | Cite it; read the exact words |
| **2. Official summary** | A public body's own explainer or guidance page | Good for orientation; check the primary text when money or compliance depends on it |
| **3. Informed secondary** | A professional body, a specialist publication, a named expert who shows the sources | Use for context; follow the links to level 1 |
| **4. Unattributed** | A post with no author, no date or no source | A lead to follow up, never evidence |

If your decision depends on a level 4 claim, find the level 1 behind it or say plainly that you could not.

## The claim log

For every claim you rely on, keep one line. This is the most useful research habit in the book, because it makes your checking visible later.

| Column | Example (fictional) |
|---|---|
| **Claim** | "Workshops in the region run half a day to a full day." |
| **Source and level** | Training provider's public price page, level 1 for its own prices |
| **Link and date accessed** | [link], accessed on the day |
| **How I checked** | Read the page; compared with two other providers |
| **Status** | Confirmed / partly confirmed / not confirmed / contradicted |
| **What I will say** | "Providers I looked at list prices from X to Y" (and not "the market rate is X to Y") |

The last column matters. It stops you from turning "three providers I looked at" into "the market".

## Reading numbers: three questions

Before you repeat a number, ask: from what base? over what period? is it a count, a share, or a change? A percentage with no base can describe a trivial change or a large one.

{t_pc}

If an article gives a percentage and no count, write "base not stated" in your log and do not repeat the number in client work.

## Using AI in research: what it may and may not do

A national standards body lists the production of confidently stated but erroneous or false content, which it calls confabulation, as a recognised risk of generative AI systems (NIST AI 600-1, July 2024; page read 8 December 2026). For research that means one rule: **a tool may help you find questions, terms and structure, but every fact, quotation, figure and reference it gives must be found and read by you in the original.** A reference the tool names that you cannot open does not exist for your purposes.

Good uses: listing search terms, drafting a set of questions for a supplier, explaining a term you then confirm elsewhere, summarising a document you pasted (checking the summary against it), comparing two texts you supplied.

**Prompt (untested in this environment):**

```
{SAFE}
I am researching this question: [question]. I will use the answer for: [use]. List 10 search terms and 5 questions I should answer, in a table with the columns: term or question, why it matters. Do not state any fact, figure, quotation or source. If you are unsure whether a term is the standard one, mark it as CHECK and say what kind of source would confirm it.
```

## Sorting a reading queue by arithmetic

A reading backlog of 286 pages is not a plan. Sort each item by one question: will reading it change something I will do in the next month? Then assign it read, skim or drop.

### Worked example: a fictional queue of ten items

Fictional queue: ten items, 286 pages in all. After sorting, 152 pages are read in full, 83 skimmed and 51 dropped. Speeds are the writer's invented figures (20 pages an hour read, 60 pages an hour skimmed); measure your own for one week and replace them.

{t_q}

Read in full, the queue would take {f(hours_before, 1)} hours, or five weeks at three reading hours a week. After sorting it takes {f(hours_after, 1)} hours, or three weeks. The sort did not make anyone read faster; it removed {drop} pages that would not change a decision and sped up {skim}.

## Notes in your own words

When you save a source, write one sentence in your own words saying what it supports, and one sentence on what it does not. Copying the author's phrases hides whether you understood them. For a quotation, copy the words exactly, mark them, and note the page or section.

## Hypothetical example

*A fictional caterer ("Femi Adeyemi") read that "online orders rose 60% last year". Her claim log asked for the base and found an industry blog with no source. She found the original table, which showed a rise from 25 to 40 orders in one small survey group, and she dropped the claim from her pitch deck.*

## Checklist

- [ ] Every research task starts with a question, a use and a stopping rule.
- [ ] Each source is graded on the ladder.
- [ ] Claims I rely on are in the log, with the date I read them.
- [ ] Percentages are repeated only with a base.
- [ ] Nothing a tool tells me is used until I have read it in the original.

## Common mistakes

- **Copying a figure from a secondary source without finding the original.**
- **Turning "three sources I found" into "the market".**
- **Using a tool's reference list as a source list.**
"""
