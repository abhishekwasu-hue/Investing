# Chapter 13: Forms and Intake Design

Most automations begin with an intake: a web form, a booking request, an order or an email. The quality of everything after it depends on the quality of what comes in. Fixing data at the source is cheaper than catching it later in validation. This chapter shows how to design forms that produce clean, complete data, tell people what will happen next, and collect only what the business needs.

## Ask only for what you need

Every field should have a purpose on the design card. Fields that are not used downstream add effort for the person filling in the form and may add data-protection obligations (Chapter 18). Remove them.

## Design each field for its data

| Need | Field design |
|---|---|
| A choice from a known set | Dropdown or option buttons with the exact list from the data map |
| A date | A date picker, not free text |
| A number | A number field with a minimum and maximum |
| An email address | An email field with format checking |
| A phone number | A field with format guidance and an example |
| Free description | A long-text field with a character limit |

Mark required fields clearly and make the form refuse to submit without them. Where a field is optional, decide what the automation does when it is empty and write it in the data map.

## Help the person filling it in

Use plain labels and a short example where the format matters. Group related fields. Keep the form as short as the purpose allows. After submission, show a confirmation that says what happens next and when: "We reply within one working day." If the automation sends a confirmation message, it should repeat the key details so the person can spot a mistake.

## Consent and notices

If the form collects personal data, tell people who you are, what you will use the data for and how to contact you, in plain words near the submit button, with a link to your privacy notice. Where you want to send marketing messages, ask separately and do not tick the box in advance. The rules differ by country; check them with a qualified adviser (Chapter 18).

## Protecting against spam and duplicates

Public forms attract automated spam. Use the spam protection your form tool offers, and add a check in the automation for obvious junk, routing it to the exception list rather than deleting it unseen. To reduce duplicates, show a clear confirmation so people do not submit twice, and give each submission an identifier that the automation checks (Chapter 19).

## Testing a form

Test a form as you would an automation: submit complete, incomplete, oddly formatted and duplicate entries, and check what arrives. Ask one person who has never seen it to fill it in while you watch, without helping. Their hesitations show where labels are unclear.

## Retiring old forms

Old versions of a form, still linked from old pages or emails, are a common source of bad data. When you replace a form, close the old one with a message pointing to the new one, and search your website and templates for links to it.

## Hypothetical example

*A hypothetical tutoring agency found that a tenth of its enquiries arrived with a subject typed as free text. The cause was an old form still linked from a newsletter. The owner closed the old form with a pointer to the new one, and the share of unmapped subjects in the exception list fell sharply over the following month, by its own log. The details are invented for illustration.*

## Checklist

- [ ] Every field has a purpose on the design card.
- [ ] Field types match the data map; required fields are enforced.
- [ ] The confirmation says what happens next.
- [ ] Notices and consent are clear; marketing consent is separate and not pre-ticked.
- [ ] Old forms are closed and their links removed.

## Common mistakes

- **Free-text fields where a list would do.**
- **Collecting data nobody uses.**
- **Leaving old forms open.**
