# References

Platform features, plans, limits and prices change frequently and are not stated as facts in this book; check each vendor's current documentation and price page before any decision. Data-protection, security and sector rules apply to automations that handle personal or financial data.

Sources used for statements of fact (all accessed 8 December 2026):

- MDN Web Docs, "429 Too Many Requests", developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/429.
- MDN Web Docs Glossary, "Idempotent", developer.mozilla.org/en-US/docs/Glossary/Idempotent.
- OWASP Cheat Sheet Series, "Secrets Management Cheat Sheet", cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html.
- Amazon Builders' Library, "Timeouts, retries, and backoff with jitter", aws.amazon.com/builders-library/timeouts-retries-and-backoff-with-jitter/.
- Google Docs Editors Help, "Google Sheets function list", support.google.com/docs/table/25273.

Every business, name, figure and result in the worked examples is invented for illustration. No automation or AI tool was run live for this book.

# Glossary

**AI step.** A point in an automation where a language model reads input and returns a bounded output.

**Alert.** A short message to a named person that an automation needs attention.

**Change control.** The routine for making, testing, approving and logging changes to a live automation.

**Data map.** A table recording each field, its source, destination, format and conversion rule.

**Design card.** A one-page specification for an automation, updated after testing.

**Exception route.** The path for records that fail validation; they go to a person for correction.

**Heartbeat check.** A comparison of the runs expected with the runs logged, used to find an automation that failed without an error.

**Idempotent.** Describes a step whose effect is the same whether it runs once or several times.

**Jitter.** A small random variation in the wait before a retry, so that many retries do not coincide.

**Key.** An identifier that is unique for each real item, used to detect duplicates.

**Kill switch.** The quickest safe way to stop an automation.

**Least privilege.** Giving a connection only the access its steps need.

**Rollback.** Restoring the previous working version of an automation.

**Secret.** A password, key or token that grants access and must not be written in cards, sheets, prompts or screenshots.

**Silent failure.** A failure that produces no error because nothing ran or nothing was done.

**Test matrix.** A list of test cases with expected and actual results, recorded for each run.

**Trigger.** The event that starts an automation.
