# Chapter 2: The Data Map

Every automation moves data from one place to another, and the most common cause of failure is data that does not match: a field called "phone" in one app and "mobile" in another, a date stored as text, an amount with a currency symbol that a calculation cannot read. A data map records each field, its source, its destination, and the rule that converts it. Building the map before the automation saves most of the debugging later.

## Build the map

For each automation, make a table with one row per field and these columns: source app, source field, format in source, destination app, destination field, format required, conversion rule, and whether the field is required. Where every field moves between the same two apps, write the apps once above the table. Three rows for a web form (source) that feeds a sheet (destination):

| Source field | Source format | Sheet field | Sheet format | Rule | Required? |
|---|---|---|---|---|---|
| Full name | Text | Customer name | Text, trimmed | Trim spaces | Yes |
| Enquiry date | Date and time | Date received | YYYY-MM-DD | Convert to date only | Yes |
| Budget | Dropdown text | Budget band | One of four bands | Map to band code | No |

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

## A complete map for an enquiry form

*Hypothetical example.* The map for a tutoring agency's enquiry form:

| Form field | Form format | Sheet field | Sheet format | Rule | Required? |
|---|---|---|---|---|---|
| Name | Text | Contact name | Text, trimmed | Trim spaces | Yes |
| Email | Text | Email | Valid email | Lower case; reject if no "@" and domain | Yes |
| Phone | Text | Phone | Digits with country code | Remove spaces and dashes; add the country code if missing | Yes |
| Subject | Dropdown | Subject code | One of six codes | Map by the subject list | Yes |
| Year group | Dropdown | Year | Number | Map label to number | Yes |
| Preferred days | Checkboxes | Days | Comma-separated list | Join selected days | No |
| Message | Long text | Notes | Text up to 1,000 characters | Trim; cut at 1,000 and flag | No |
| Submitted at | Date and time | Date received | YYYY-MM-DD | Convert to the business time zone, then to date | Yes |

## Recording the sample check

Apply the map by hand to ten records and record the result for each:

| Record | Fields mapped | Unmapped fields | Result |
|---|---|---|---|
| 1–7 | All | None | PASS |
| 8 | 7 of 8 | Phone: contains letters ("call after 5") | Exception |
| 9 | All | None | PASS |
| 10 | 7 of 8 | Subject: "other" typed into a free-text box on an older form | Exception |

Eight of ten records passed. The two exceptions are not errors in the map; they show where the form allows bad input. The fix belongs at the source: a phone field that accepts digits only, and an old form that is retired. Chapter 13 covers form design.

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
