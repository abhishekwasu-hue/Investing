# Chapter 12: Spreadsheets as a Data Store

Many small-business automations read from or write to a spreadsheet. A spreadsheet is a sensible place to start: everyone can see it, and it needs no new software. But a sheet designed for people to read is often hard for an automation to use reliably. Merged cells, totals in the middle of data, colours that carry meaning, and columns that change order all break automations. This chapter sets out the rules that make a sheet a dependable data store, and the signs that it is time to move to a proper database.

## Structure rules

1. **One header row,** in row 1, with short, unique column names that never change without a change request (Chapter 9).
2. **One record per row,** with nothing else in the data area: no blank rows, subtotals or notes.
3. **A unique identifier** in the first column, created once and never reused.
4. **One kind of value per column:** dates in a date column, numbers without currency symbols in a number column (Chapter 2).
5. **Fixed lists through validation,** so that people choose from a list rather than typing.
6. **No merged cells, and no meaning in colour alone;** if a colour means something, add a status column.
7. **Formulas in separate, protected columns,** or on a separate sheet, so that an automation never writes over them.
8. **Separate sheets** for data, lookups, exceptions and the run log.

## Reading and writing safely

Automations should find rows by the identifier, not by row number, because row numbers change when someone sorts or deletes. When an automation updates a row, it should change only the columns it owns, listed on the design card. Columns that people edit should be separate from columns the automation writes, so that both do not change the same cell.

## Protecting the sheet

Limit edit access to the people who need it. Protect the header row, the identifier column and formula columns. Keep version history switched on and know how to restore a version. Before any change to the columns, make a copy and follow the change routine.

## Checking the sheet regularly

Add a simple check row or check sheet that counts records, blank required cells and duplicate identifiers. *Hypothetical example:* a check sheet shows 412 records, 3 blank required cells and 0 duplicate identifiers. The owner fixes the three blanks at the weekly check. A rising count of blanks usually means a form or a person is bypassing validation.

## Signs it is time to move

A spreadsheet stops being the right store when:

- several people and automations edit it at the same time and changes collide;
- it is large enough that it becomes slow to open or recalculate;
- you need relationships between records that lookups cannot handle reliably;
- you need detailed control over who can see which rows.

Moving is a project in its own right: run it through the change routine (Chapter 9), with a data map (Chapter 2) from the old structure to the new.

## Hypothetical example

*A hypothetical cleaning company kept its jobs in a sheet with colour-coded statuses and a total row under each week. Its first automation failed whenever a new week was added, because the total row sat in the data. The owner moved the totals to a summary sheet, added a status column instead of colours and an identifier column, and the automation then ran without those failures. The details are invented for illustration.*

## Checklist

- [ ] One header row, one record per row, a unique identifier.
- [ ] Fixed lists use validation; meaning is never in colour alone.
- [ ] Formulas sit in protected columns or a separate sheet.
- [ ] Automations find rows by identifier and write only their own columns.
- [ ] A check sheet counts records, blanks and duplicates.

## Common mistakes

- **Totals and notes inside the data area.**
- **Finding rows by row number.**
- **People and automations writing to the same cells.**
