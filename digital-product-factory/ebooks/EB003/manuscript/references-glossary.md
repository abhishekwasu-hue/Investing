# References

This book contains no market statistics. Tool features mentioned in workflows are generic; check the vendor's current documentation before relying on a feature. The few outside sources used are listed here, each with the date it was read.

- OpenAI, "ChatGPT Business overview", help.openai.com/en/articles/8792828-chatgpt-business-overview, read 29 November and 8 December 2026. Used only for the quoted sentence "OpenAI won't train on your workspace's data" (Appendix A and Chapter 14). The page can change; read your own plan's page.
- OWASP Gen AI Security Project, "LLM01:2025 Prompt Injection", genai.owasp.org/llmrisk/llm01-prompt-injection/, read 8 December 2026. Used for the name of the risk and its one-sentence definition (Chapter 15).
- Wikipedia, "Reorder point", en.wikipedia.org/wiki/Reorder_point, read 8 December 2026. Used for the formula: reorder point = normal consumption during lead time + safety stock (Chapter 19, exercise 9).
- The failure-rate bound in Chapter 12 is arithmetic, not a cited result: it solves (1 - p) to the power n = 0.05.

All business names, people, figures and cases in worked examples are invented.

# Glossary

**Human check.** The named step where a person reviews an output before it is used.

**Measure.** One number that shows whether a workflow saved time or reduced errors, recorded against a baseline.

**Workflow card.** The standard layout used for every workflow: when, steps, check, measure, prompt.

**Untested prompt.** A prompt drafted for this book and not yet run on a live tool with a recorded result.

**Data tier.** A label from 1 to 3 for the sensitivity of a workflow's usual input (Chapter 14, Appendix C).

**Test set.** A fixed file of cases, with expected results, used to test a workflow and to re-test it later.

**Critical failure.** A failure that would cause harm if it reached a customer, a payment or a record, such as an invented fact or a wrong total.

**Drift.** A fall in results over time because the tool, the prompt or the source document changed.

**Workflow register.** The one-page list of live workflows with owner, checker, sources and review dates.

**Planted error.** A known error placed in a batch of outputs to test whether the check finds it.

**Handoff check.** The person's check between two chained workflows.
