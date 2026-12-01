# Chapter 1: Mapping Your Retail Routines

Retail is a set of repeating routines: receiving stock, pricing, selling, counting, ordering, handling returns and answering customers. Most small shops run these routines from memory, which works until staff change or volume grows. Automation should start with a map of these routines, because the map shows which steps are repetitive enough to automate and which carry risk that needs a person.

## The routine map

For each routine, record one line in a table:

| Routine | Frequency | Owner | Systems used | Time per cycle | Main error | Risk if wrong |
|---|---|---|---|---|---|---|
| Receive delivery | Weekly | Stock lead | Paper note, spreadsheet | 45 min | Quantity mismatch | Low |
| Update prices | Monthly | Owner | Price list, till | 60 min | Old price on shelf | High |
| Reorder | Weekly | Owner | Stock sheet, supplier email | 30 min | Stock-out | High |
| Count stock | Monthly | Stock lead | Count sheet | 4 h | Counting error | Medium |
| Handle returns | Daily | Any staff | Till, return note | 5 min each | Refund error | High |

Fill the table with your own figures. The time column should come from a timer over at least two cycles, not from memory.

## What to automate first

Score each routine on four criteria from 1 to 3:

1. **Repetition:** how often the same steps happen.
2. **Structure:** whether inputs and outputs are predictable.
3. **Error cost:** what a mistake costs in money or customer trust (low scores are better to automate).
4. **Data readiness:** whether the data needed exists in one place.

Automate first where repetition and structure are high and error cost is low. Routines with high error cost (pricing, refunds) keep an approval gate even when AI assists.

## Three kinds of task

- **Draft and check tasks:** the tool drafts; a person checks and sends (order emails, replies, descriptions).
- **Calculate and flag tasks:** the tool calculates from data you supply and flags exceptions (reorder points, count variances).
- **Decide tasks:** a person decides; the tool may only summarise options (prices, clearance, supplier choice).


## A routine map, filled in

The routine map lists every recurring operations task with its frequency, time and owner. The example below is hypothetical, for a small homeware shop with one physical store and an online shop.

| Routine | Frequency | Time each time | Owner | Kind of task | Candidate for automation? |
|---|---|---|---|---|---|
| Update stock after deliveries | Twice a week | 45 min | Assistant | Rule-based data entry | Yes, from the delivery note |
| Check reorder levels | Weekly | 60 min | Owner | Calculation | Yes, worksheet flags |
| Draft supplier orders | Weekly | 40 min | Owner | Drafting | Draft only; owner approves |
| Count a section of stock | Weekly | 30 min | Assistant | Physical check | No; record and compare only |
| Update online stock | Daily | 20 min | Assistant | Data sync | Yes, if one stock source (Chapter 7) |
| Change prices | As needed | 15 min | Owner | Decision | No; record and check only (Chapter 6) |
| Process returns | Daily | 20 min | Assistant | Rule-based with judgement | Partly; grading stays with a person |
| Reply to stock questions | Daily | 30 min | Assistant | Drafting | Draft from the stock record |

*Hypothetical map.* The last column applies the three kinds of task in this chapter: rule-based tasks are candidates; decisions are not; physical checks stay with people, with the tool helping only to record and compare.

## Scoring candidates

Rank candidates by three questions, scored 1 to 3: how often the task runs, how long it takes, and how costly an error would be (score 3 for low cost). Start with the highest total. In the example, "update stock after deliveries" and "check reorder levels" score highest: frequent, time-consuming, and errors are caught at the next count. Price changes score low on error cost, which is why they stay manual.


## Measuring the time actually saved

Before automating a routine, record how long it takes for two weeks. After the change, record the time again, including the new checking time. Net time saved = time before − (time after + checking time). If the net figure is not positive after a month, change or stop the automation. Record the figures in the automation register (Chapter 10), so that the decision rests on evidence rather than impressions.

## Hypothetical example

*A hypothetical independent homeware shop ("Hearth & Home", a fictional name) mapped eight routines. Replenishment and count variance were scored as high-repetition and well-structured, so they were automated first. Price changes were scored high on error cost, so they stayed manual with an approval step. The owner's timer showed that counting took four hours a month before the change; the measure is kept in Chapter 10.*

## Checklist

- [ ] Every routine in the shop is listed with owner and frequency.
- [ ] Times are measured over at least two cycles.
- [ ] Each routine has a score on the four criteria.
- [ ] High error-cost routines have an approval gate written in.

## Common mistakes

- **Automating the most visible routine rather than the most repetitive.**
- **Scoring from memory without timing the routine.**
- **No approval gate for prices or refunds.**
