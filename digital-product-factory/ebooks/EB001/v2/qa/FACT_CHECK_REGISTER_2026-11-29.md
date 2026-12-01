# EB001 fact-check register (claim-level), 29 Nov 2026

**Status: INCOMPLETE. This register lists every claim-bearing sentence. Only the calculations in tutorials are tested (fixture report). No general claim has been checked against a source in this pass. Each UNVERIFIED row needs a source, or qualifying words, before publication.**

Vendor notes (sources actually read on 29 Nov 2026): OpenAI ChatGPT Business overview says only 'OpenAI won't train on your workspace's data' (help.openai.com/en/articles/8792828-chatgpt-business-overview). Anthropic 'Model Improvement' help page: HTTP 404, not verified. Google Sheets function list (support.google.com/docs/table/25273): IF, COUNTIF, ARRAYFORMULA, ABS verified verbatim; others not confirmed. Wikipedia: reorder point and safety stock definitions (en.wikipedia.org/wiki/Reorder_point, /wiki/Safety_stock); EOQ formula (/wiki/Economic_order_quantity); base-stock page 404.

## Counts

- Claim-bearing sentences: 49
- Hypothetical (labelled): 2
- Calculation-tested (tutorial figures): 5
- Vendor or legal statements, partly checked: 31
- Unverified: 11

## Register

| # | File | Sentence (excerpt) | Status |
|---|---|---|---|
| 1 | ap-A-tutorials.md | Settings and features below were checked against the vendor's help or privacy page on 28 November 2026, as stated in each tutorial. | CALC-TESTED (see fixture report) |
| 2 | ap-A-tutorials.md | - *ChatGPT:* OpenAI's ChatGPT Business overview (help.openai.com/en/articles/8792828-chatgpt-business-overview, read 29 Nov 2026) says: "OpenAI won't train on y... | CALC-TESTED (see fixture report) |
| 3 | ap-A-tutorials.md | - *Claude:* the consumer setting is named "Model Improvement" in the account privacy settings (name taken from the Anthropic help material read for this review;... | CALC-TESTED (see fixture report) |
| 4 | ap-A-tutorials.md | - *Gemini:* review **"Gemini History"**. | VENDOR-PARTLY (see note) |
| 5 | ap-A-tutorials.md | Google's Gemini privacy notice states that, depending on your settings, Google also uses your history to train generative AI models. | VENDOR-PARTLY (see note) |
| 6 | ap-A-tutorials.md | Google notes that if you have a work or school account, your use of Gemini may be subject to different data-handling terms. | VENDOR-PARTLY (see note) |
| 7 | ap-A-tutorials.md | - *Microsoft Copilot (Microsoft 365):* Microsoft's privacy page states that prompts, responses and data accessed through Microsoft Graph are not used to train f... | CALC-TESTED (see fixture report) |
| 8 | ap-A-tutorials.md | Required tools.** A Google account with Google Sheets. | VENDOR-PARTLY (see note) |
| 9 | ap-A-tutorials.md | - For a stock reorder check, use `=IF(Q2<=N2,"YES","NO")` to flag items at or below the reorder point (Google's function list confirms the IF syntax as `IF(logi... | CALC-TESTED (see fixture report) |
| 10 | ap-A-tutorials.md | The toolkit uses it; this function's syntax was not verified on Google's page in this edition, so check it in the Sheets function list before relying on it. | VENDOR-PARTLY (see note) |
| 11 | ap-A-tutorials.md | Actual tested output.** The worksheet formulas were recalculated in LibreOffice, not in Google Sheets. | VENDOR-PARTLY (see note) |
| 12 | ap-A-tutorials.md | Expected limitations.** Google's function list changes. | VENDOR-PARTLY (see note) |
| 13 | ap-A-tutorials.md | Required tools.** Microsoft Excel and the toolkit workbook. | VENDOR-PARTLY (see note) |
| 14 | ap-A-tutorials.md | Check the function's syntax in Microsoft's own function reference for your version. | VENDOR-PARTLY (see note) |
| 15 | ap-A-tutorials.md | I use Microsoft Excel. | VENDOR-PARTLY (see note) |
| 16 | ap-B-case-studies.md | Test the grouping with fifty synthetic notes. | VENDOR-PARTLY (see note) |
| 17 | bonus-prompts.md | Do not decide tax treatment. | VENDOR-PARTLY (see note) |
| 18 | bonus-prompts.md | List leads with no contact in the last 7 days. | UNVERIFIED |
| 19 | ch01-understanding-ai.md | - **Chat assistants** (for example ChatGPT, Claude, Gemini, Microsoft Copilot), which take text or files as input and return text. | HYPOTHETICAL |
| 20 | ch01-understanding-ai.md | - **Your private context.** The tool does not know last quarter's sales unless you supply them, and you must decide what data is safe to share (see Chapter 13). | VENDOR-PARTLY (see note) |
| 21 | ch01-understanding-ai.md | - The Federal Reserve Bank of San Francisco's 2026 brief on its 2024 Small Business Credit Survey reports that **nearly 40% of respondents** said they were usin... | UNVERIFIED |
| 22 | ch01-understanding-ai.md | - A 2026 survey by Bookipi of 2,121 small business owners in 17 industries, collected in October 2025, found the highest use in marketing (36.2%) and customer s... | UNVERIFIED |
| 23 | ch03-choosing-ai-tools.md | Read on 28 November 2026 from the official pages, the figures below are the most recent snapshot. | UNVERIFIED |
| 24 | ch03-choosing-ai-tools.md | - **ChatGPT Business** (OpenAI Help Center and pricing page): Standard seat USD 25 per user per month, or USD 20 per user per month billed annually. | VENDOR-PARTLY (see note) |
| 25 | ch03-choosing-ai-tools.md | - **Claude Team** (Anthropic): Standard seat USD 25 per seat per month, or USD 20 billed annually. | VENDOR-PARTLY (see note) |
| 26 | ch03-choosing-ai-tools.md | - Whether the price includes tax (it often does not) | VENDOR-PARTLY (see note) |
| 27 | ch03-choosing-ai-tools.md | (On 28 November 2026 both ChatGPT Business and Claude Team pages stated no training on business data by default. | VENDOR-PARTLY (see note) |
| 28 | ch06-ai-marketing.md | Marketing is where many small businesses first use AI, and the Bookipi survey (2,121 owners, collected October 2025) found marketing to be the most common funct... | UNVERIFIED |
| 29 | ch07-ai-sales-management.md | List leads with no contact in the last 7 days. | UNVERIFIED |
| 30 | ch08-ai-customer-service.md | Customer service is the second most common AI use in the Bookipi survey (36.1%), after marketing. | UNVERIFIED |
| 31 | ch09-ai-financial-management.md | Finance is the least common AI use in the Bookipi survey (16.4%), which suggests many owners are cautious about it, and they are right to be. | UNVERIFIED |
| 32 | ch09-ai-financial-management.md | Money decisions carry legal and tax consequences. | VENDOR-PARTLY (see note) |
| 33 | ch09-ai-financial-management.md | It is not tax, accounting, legal or investment advice. | VENDOR-PARTLY (see note) |
| 34 | ch09-ai-financial-management.md | Bookkeeping, tax and accounting automation are covered in more depth in EB006, and you should involve a qualified accountant for filings and tax positions. | VENDOR-PARTLY (see note) |
| 35 | ch09-ai-financial-management.md | - Tax treatment of any expense, or which tax rate applies | VENDOR-PARTLY (see note) |
| 36 | ch09-ai-financial-management.md | Do not decide tax treatment. | VENDOR-PARTLY (see note) |
| 37 | ch09-ai-financial-management.md | Do not state whether it is tax deductible. | VENDOR-PARTLY (see note) |
| 38 | ch09-ai-financial-management.md | - [ ] Tax and legal questions go to a qualified professional. | VENDOR-PARTLY (see note) |
| 39 | ch10-ai-business-operations.md | Here are my notes from three observations of how we [task] (below). | VENDOR-PARTLY (see note) |
| 40 | ch10-ai-business-operations.md | The thresholds (5% here) are examples. | HYPOTHETICAL |
| 41 | ch10-ai-business-operations.md | Six needed a correction within seven days, so its correction rate was 6 ÷ 40 = 15%. | UNVERIFIED |
| 42 | ch10-ai-business-operations.md | Over the next month the same measure was 3 ÷ 42, which is 7.1%. | UNVERIFIED |
| 43 | ch10-ai-business-operations.md | - [ ] The procedure was written from three observations, not from memory. | VENDOR-PARTLY (see note) |
| 44 | ch13-data-privacy-security.md | Privacy law differs by country and by sector, and it changes; take advice from a qualified professional for your jurisdiction, especially for health, financial ... | VENDOR-PARTLY (see note) |
| 45 | ch13-data-privacy-security.md | - **Assuming "private" mode means no data is kept.** Read the vendor's definition. | VENDOR-PARTLY (see note) |
| 46 | ch14-measuring-ai-roi.md | - Tax on the subscription, where applicable | VENDOR-PARTLY (see note) |
| 47 | ch14-measuring-ai-roi.md | The result is only as reliable as the timed log behind the 5 hours. | UNVERIFIED |
| 48 | ch15-implementation-roadmap.md | Plan the budget before the pilot: subscriptions, usage charges, your time for setup and review, and professional fees for any tax, legal or privacy question. | VENDOR-PARTLY (see note) |
| 49 | ch15-implementation-roadmap.md | It does not provide legal, tax, accounting, financial or investment advice. | VENDOR-PARTLY (see note) |
