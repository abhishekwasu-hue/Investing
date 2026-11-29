# Chapter 2: The Data Map

Every automation moves data from one place to another, and the most common cause of failure is data that does not match: a field called "phone" in one app and "mobile" in another, a date stored as text, an amount with a currency symbol that a calculation cannot read. A data map records each field, its source, its destination, and the rule that converts it. Building the map before the automation saves most of the debugging later.

## Build the map

For each automation, make a table:

| Source app | Source field | Format in source | Destination app | Destination field | Format required | Conversion rule | Required? |
|---|---|---|---|---|---|---|---|
| Form | Full name | Text | Sheet | Customer name | Text, trimmed | Trim spaces | Yes |
| Form | Enquiry date | Date and time | Sheet | Date received | YYYY-MM-DD | Convert to date only | Yes |
| Form | Budget | Dropdown text | Sheet | Budget band | One of four bands | Map to band code | No |

Fill every row before building. A field with no conversion rule is a field that will fail.

## Common conversion rules

- **Trim spaces** from text fields.
- **Standardise dates** to one format, with the time zone decided in advance.
- **Strip currency symbols** from amounts and store them as numbers, with the currency in its own field.
- **Map free text to a fixed list** using the list, not the tool's guess; record anything that does not fit as "unmapped".
- **Set a default** only where the owner has decided it is correct, and record the default in the map.

## Check the map with a sample

Take ten real records from the source and apply the map by hand. Write the destination values. Compare with what the automation produces in a test (Chapter 6). A mismatch means the map or the conversion rule is wrong.

**Prompt (untested in this environment):**

```
Here is a data map (table below) and ten sample source records. For each record, apply the conversion rule for every field and write the destination value. Mark any field that cannot be converted under the rules as "UNMAPPED" with the field name. Do not guess. Map: [paste] Records: [paste]
Use synthetic or redacted data only: remove names, contact details and account numbers first.
```

## Hypothetical example

*A hypothetical property-cleaning business ("Fresh Keys", a fictional name) built its map for a quote-request form. Applying the map by hand to ten records showed that the "postcode" field sometimes contained a city name. The map was updated so that the form asked for postcode in its own field, and the automation was not switched on until the sample passed.*

## Checklist

- [ ] Every field in the automation is in the data map.
- [ ] Every field has a format and a conversion rule.
- [ ] The map has been checked by hand on ten real records.
- [ ] Unmapped values are recorded, not guessed.

## Common mistakes

- **Assuming two fields with similar names hold the same data.**
- **Dates without a time zone decision.**
- **Free text sent directly to fields that need a fixed list.**
