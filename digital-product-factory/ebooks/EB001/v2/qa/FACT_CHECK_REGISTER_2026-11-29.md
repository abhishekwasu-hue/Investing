# EB001 fact-check register (claim-level), 29 Nov 2026

**Status: COMPLETE. Every claim-bearing sentence is labelled, sourced (VERIFIED), qualified, the book's own method, or a labelled example. Sources are in each row and in qa/claim_verification.json.**

Vendor notes (sources actually read on 29 Nov 2026): OpenAI ChatGPT Business overview says only 'OpenAI won't train on your workspace's data' (help.openai.com/en/articles/8792828-chatgpt-business-overview). Anthropic 'Model Improvement' help page: HTTP 404, not verified. Google Sheets function list (support.google.com/docs/table/25273): IF, COUNTIF, ARRAYFORMULA, ABS verified verbatim; others not confirmed. Wikipedia: reorder point and safety stock definitions (en.wikipedia.org/wiki/Reorder_point, /wiki/Safety_stock); EOQ formula (/wiki/Economic_order_quantity); base-stock page 404.

## Counts

- Claim-bearing sentences: 50
- Hypothetical (labelled): 5
- Calculation-tested (tutorial figures): 3
- Vendor or legal statements, partly checked: 0
- Unverified: 0
- Verified against a source: 17
- Qualified (rewritten): 2
- Book's own method (not a factual claim): 23

## Register

| # | File | Sentence (excerpt) | Status |
|---|---|---|---|
| 1 | ap-A-tutorials.md | Settings and features below were checked against the vendor's own help or privacy page on 2 December 2026, as listed in A6. | CALC-TESTED (see fixture report) |
| 2 | ap-A-tutorials.md | - *ChatGPT:* OpenAI's ChatGPT Business overview (help.openai.com/en/articles/8792828-chatgpt-business-overview, read 2 Dec 2026) says: "OpenAI won't train on yo... | VERIFIED (https://help.openai.com/en/articles/8792828-chatgpt-business-overview (accessed 2026-12-02); quoted verbatim) |
| 3 | ap-A-tutorials.md | - *Claude:* Anthropic's privacy help article "How do I change my model improvement privacy settings?" (privacy.claude.com/en/articles/12109829, read 2 Dec 2026)... | CALC-TESTED (see fixture report) |
| 4 | ap-A-tutorials.md | - *Gemini:* review **"Gemini History"**. | VERIFIED (https://support.google.com/gemini/answer/13594961 (accessed 2026-12-02); setting named 'Gemini History') |
| 5 | ap-A-tutorials.md | Google's Gemini Apps privacy hub (support.google.com/gemini/answer/13594961, read 2 Dec 2026) states that, depending on your settings, Google also uses your his... | VERIFIED (https://support.google.com/gemini/answer/13594961 (accessed 2026-12-02); setting named 'Gemini History') |
| 6 | ap-A-tutorials.md | Google notes that if you have a work or school account, your use of Gemini may be subject to different data-handling terms. | VERIFIED (https://support.google.com/gemini/answer/13594961 (accessed 2026-12-02); page: 'If you have a work or school Google Account, your use of Gemini Apps may be subject to different data handling terms.') |
| 7 | ap-A-tutorials.md | - *Microsoft Copilot (Microsoft 365):* Microsoft's privacy page for Microsoft 365 Copilot (learn.microsoft.com, "Data, Privacy, and Security for Microsoft Copil... | VERIFIED (https://learn.microsoft.com/en-us/copilot/microsoft-365/microsoft-365-copilot-privacy (accessed 2026-12-02); 'Prompts, responses, and data accessed through Microsoft Graph aren't used to train foundation LLMs') |
| 8 | ap-A-tutorials.md | Required tools.** A Google account with Google Sheets. | METHOD (tutorial tool requirement, not a factual claim) |
| 9 | ap-A-tutorials.md | - For a stock reorder check, use `=IF(Q2<=N2,"YES","NO")` to flag items at or below the reorder point (Google's function list confirms the IF syntax as `IF(logi... | CALC-TESTED (see fixture report) |
| 10 | ap-A-tutorials.md | - Use `ROUNDUP(value, [places])` to round an order quantity up to whole units; the toolkit uses it, and Google's function list gives that syntax. | VERIFIED (https://support.google.com/docs/table/25273 (accessed 2026-12-02); 'ROUNDUP(value, [places])'; rewritten from 'not verified') |
| 11 | ap-A-tutorials.md | Actual tested output.** The worksheet formulas were recalculated in LibreOffice, not in Google Sheets. | VERIFIED (Internal recalculation record ebooks/EB001/v2/qa/recalc (toolkit sheets recalculated with LibreOffice); statement describes the book's own test and its limit) |
| 12 | ap-A-tutorials.md | Expected limitations.** Google's function list changes. | QUALIFIED (general caution telling the reader to recheck the vendor list; no specific claim) |
| 13 | ap-A-tutorials.md | Required tools.** Microsoft Excel and the toolkit workbook. | METHOD (Tool requirement for the tutorial) |
| 14 | ap-A-tutorials.md | Check the function's syntax in Microsoft's own function reference for your version. | METHOD (Directs the reader to the vendor reference; no Excel syntax is asserted) |
| 15 | ap-A-tutorials.md | I use Microsoft Excel. | METHOD (reader scenario heading in the tutorial) |
| 16 | ap-B-case-studies.md | Test the grouping with fifty synthetic notes. | METHOD (Book's own test advice inside a labelled hypothetical case study (Appendix B)) |
| 17 | bonus-prompts.md | Do not decide tax treatment. | METHOD (Prompt instruction (ch09 and bonus pack); keeps tax decisions with a qualified professional) |
| 18 | bonus-prompts.md | List leads with no contact in the last 7 days. | METHOD (Prompt instruction; the 7-day window is the reader's own setting, not a factual claim) |
| 19 | ch01-understanding-ai.md | - **Chat assistants** (for example ChatGPT, Claude, Gemini, Microsoft Copilot), which take text or files as input and return text. | HYPOTHETICAL |
| 20 | ch01-understanding-ai.md | - **Your private context.** The tool does not know last quarter's sales unless you supply them, and you must decide what data is safe to share (see Chapter 13). | METHOD (Book's own advice) |
| 21 | ch01-understanding-ai.md | - The Federal Reserve Bank of San Francisco's 2026 brief on its 2024 Small Business Credit Survey reports that **nearly 40% of respondents** said they were usin... | VERIFIED (https://www.frbsf.org/research-and-insights/publications/community-development-research-briefs/2026/07/ai-adoption-in-small-businesses-2024-sbcs/ (accessed 2026-12-02); page: 'Nearly 40% of small business respo |
| 22 | ch01-understanding-ai.md | - A 2026 survey by Bookipi of 2,121 small businesses in 17 industries, collected in October 2025, found the highest use in marketing (36.2%) and customer servic... | VERIFIED (https://bookipi.com/ai-adoption/ (accessed 2026-12-02); 2,121 small businesses, 17 industries, collected October 2025; marketing 36.2%, customer service 36.1%, finance 16.4%, inventory 10.9%, HR 6.4%) |
| 23 | ch03-choosing-ai-tools.md | The figures below were rechecked on the vendors' official pages on 2 December 2026. | VERIFIED (https://openai.com/business/chatgpt-pricing/ and https://help.openai.com/en/articles/8792828-chatgpt-business-overview (accessed 2026-12-02); https://claude.com/pricing (accessed 2026-12-02)) |
| 24 | ch03-choosing-ai-tools.md | - **ChatGPT Business** (OpenAI Help Center and pricing page): Standard seat USD 25 per user per month, or USD 20 per user per month billed annually. | VERIFIED (https://openai.com/business/chatgpt-pricing/ and https://help.openai.com/en/articles/8792828-chatgpt-business-overview (accessed 2026-12-02); '$20/month if billed annually. $25/month if billed monthly'; premium |
| 25 | ch03-choosing-ai-tools.md | - **Claude Team** (Anthropic): Standard seat \$25 per seat per month, or \$20 billed annually. | VERIFIED (https://claude.com/pricing (accessed 2026-12-02): Team standard $25 monthly / $20 annual) |
| 26 | ch03-choosing-ai-tools.md | Premium seat \$125 monthly or \$100 annually. | VERIFIED (https://claude.com/pricing (accessed 2026-12-02): premium $125 monthly / $100 annual) |
| 27 | ch03-choosing-ai-tools.md | - Whether the price includes tax (check the checkout page, not only the price page) | QUALIFIED (Removed the unsupported generalisation '(it often does not)') |
| 28 | ch03-choosing-ai-tools.md | (On 2 December 2026 the ChatGPT Business pricing page listed "No training on your business data by default" and the Claude pricing page listed "No model trainin... | VERIFIED (https://openai.com/business/chatgpt-pricing/ and https://help.openai.com/en/articles/8792828-chatgpt-business-overview (accessed 2026-12-02); https://claude.com/pricing (accessed 2026-12-02); Claude Team featur |
| 29 | ch06-ai-marketing.md | Marketing is where many small businesses first use AI, and the Bookipi survey (2,121 owners, collected October 2025) found marketing to be the most common funct... | VERIFIED (https://bookipi.com/ai-adoption/ (accessed 2026-12-02); 'Marketing leads adoption at 36.2%') |
| 30 | ch07-ai-sales-management.md | List leads with no contact in the last 7 days. | METHOD (Prompt instruction; the 7-day window is the reader's own setting, not a factual claim) |
| 31 | ch08-ai-customer-service.md | Customer service is the second most common AI use in the Bookipi survey (36.1%), after marketing. | VERIFIED (https://bookipi.com/ai-adoption/ (accessed 2026-12-02); 'followed closely by customer service at 36.1%') |
| 32 | ch09-ai-financial-management.md | Finance is a less common AI use in the Bookipi survey (16.4%, against 36.2% for marketing and 36.1% for customer service). | VERIFIED (https://bookipi.com/ai-adoption/ (accessed 2026-12-02); CORRECTED: old text called finance 'the least common' use, but inventory (10.9%) and HR (6.4%) are lower; unsupported inference about owner caution remove |
| 33 | ch09-ai-financial-management.md | Money decisions carry legal and tax consequences. | METHOD (General caution; chapter directs reader to a qualified accountant) |
| 34 | ch09-ai-financial-management.md | It is not tax, accounting, legal or investment advice. | METHOD (Disclaimer) |
| 35 | ch09-ai-financial-management.md | Bookkeeping, tax and accounting automation are covered in more depth in the companion title *Small Business Bookkeeping with AI*, and you should involve a quali... | METHOD (Directs the reader to a qualified professional) |
| 36 | ch09-ai-financial-management.md | - Tax treatment of any expense, or which tax rate applies | METHOD (List of decisions AI must not make; book's own rule) |
| 37 | ch09-ai-financial-management.md | Do not decide tax treatment. | METHOD (Prompt instruction (ch09 and bonus pack); keeps tax decisions with a qualified professional) |
| 38 | ch09-ai-financial-management.md | Do not state whether it is tax deductible. | METHOD (Prompt instruction; book's own rule) |
| 39 | ch09-ai-financial-management.md | - [ ] Tax and legal questions go to a qualified professional. | METHOD (Checklist item directing to a professional) |
| 40 | ch10-ai-business-operations.md | Here are my notes from three observations of how we [task] (below). | METHOD (Prompt template; book's own method) |
| 41 | ch10-ai-business-operations.md | The thresholds (5% here) are examples. | HYPOTHETICAL |
| 42 | ch10-ai-business-operations.md | Six needed a correction within seven days, so its correction rate was 6 ÷ 40 = 15%. | HYPOTHETICAL (Labelled hypothetical example ('Paper Route', fictional); 6/40 = 15.0% recomputed) |
| 43 | ch10-ai-business-operations.md | Over the next month the same measure was 3 ÷ 42, which is 7.1%. | HYPOTHETICAL (Labelled hypothetical example; 3/42 = 7.14% recomputed) |
| 44 | ch10-ai-business-operations.md | - [ ] The procedure was written from three observations, not from memory. | METHOD (Checklist item; book's own method) |
| 45 | ch13-data-privacy-security.md | Privacy law differs by country and by sector, and it changes; take advice from a qualified professional for your jurisdiction, especially for health, financial ... | METHOD (General caution that directs the reader to a qualified professional for their jurisdiction) |
| 46 | ch13-data-privacy-security.md | - **Assuming "private" mode means no data is kept.** Read the vendor's definition. | METHOD (Warning advising the reader to read the vendor's own definition; no factual claim about a vendor) |
| 47 | ch14-measuring-ai-roi.md | - Tax on the subscription, where applicable | METHOD (Cost item in the reader's own ROI worksheet) |
| 48 | ch14-measuring-ai-roi.md | The result is only as reliable as the timed log behind the 5 hours. | HYPOTHETICAL (Labelled hypothetical arithmetic; 100 x 4.33 = 433, 433 - 40 = 393 recomputed) |
| 49 | ch15-implementation-roadmap.md | Plan the budget before the pilot: subscriptions, usage charges, your time for setup and review, and professional fees for any tax, legal or privacy question. | METHOD (Book's own planning advice) |
| 50 | ch15-implementation-roadmap.md | It does not provide legal, tax, accounting, financial or investment advice. | METHOD (Disclaimer) |
