# Appendix A: Practical Tool Tutorials

Each tutorial follows the same ten headings. **No screenshots are included**: interfaces change too often for a screenshot to stay accurate, and no simulated interface is presented as a screenshot. **No tutorial output is marked as tested**: the author has not run these prompts against an AI service. Use each tutorial on a synthetic example first, then record your own result.

Settings and features below were checked against the vendor's own help or privacy page on 2 December 2026, as listed in A6. Vendor pages change; check them on the day you act.

## A1. Chat assistants (ChatGPT, Claude, Gemini, Microsoft Copilot): data settings first

**1. Business objective.** Set up one chat assistant for drafting and summarising, without sending personal or confidential data by accident.

**2. Required tools.** One account for the assistant you have chosen, with the business plan where your data needs it. Your own list of synthetic test documents.

**3. Input preparation.** Create a synthetic practice file: a fake price list, a fake customer enquiry with invented names. Never use real customer data for the first test.

**4. Step-by-step instructions.**

- *ChatGPT:* OpenAI's ChatGPT Business overview (help.openai.com/en/articles/8792828-chatgpt-business-overview, read 2 Dec 2026) says: "OpenAI won't train on your workspace's data." The page names no data setting and does not say "by default". Check your workspace settings and record what you see, with the date.
- *Claude:* Anthropic's privacy help article "How do I change my model improvement privacy settings?" (privacy.claude.com/en/articles/12109829, read 2 Dec 2026) covers the consumer plans (Free, Pro and Max). It places the setting under Settings, then Privacy, as a toggle labelled "Help Improve our AI models", and says commercial products are covered in a separate article. This book does not state any retention period for it. Check the setting in your own account, and check the provider's current terms, including for Team and Enterprise plans, before using it for business data.
- *Gemini:* review **"Gemini History"**. Google's Gemini Apps privacy hub (support.google.com/gemini/answer/13594961, read 2 Dec 2026) states that, depending on your settings, Google also uses your history to train generative AI models. Google notes that if you have a work or school account, your use of Gemini may be subject to different data-handling terms.
- *Microsoft Copilot (Microsoft 365):* Microsoft's privacy page for Microsoft 365 Copilot (learn.microsoft.com, "Data, Privacy, and Security for Microsoft Copilot", read 2 Dec 2026) states that prompts, responses and data accessed through Microsoft Graph are not used to train foundation models. Confirm this applies to your licence and tenant settings with your administrator.

**5. Copy-ready prompt (untested in this environment).**
```
You are helping a small business owner. Using only the synthetic price list below, write a reply to the customer enquiry. Keep every price exactly as written. If the enquiry asks for something not in the list, write "NOT IN LIST: [item]". Price list: [paste]. Enquiry: [paste]
```

**6. Actual tested output.** None. The author has not run this prompt; record your own result.

**7. Output verification.** Check every price, date and name in the reply against the price list. Check for any promise not in the list. Confirm that the data settings above are the ones your account shows.

**8. Common errors.** Pasting real customer data before checking the setting. Assuming a business plan has the same settings as a personal account. Trusting a reply that adds a discount that was never offered.

**9. Business implementation guidance.** Choose one tool. Set the training setting and record the date you checked. Write the staff rule in Chapter 13: which data classes may be pasted, and into which account.

**10. Expected limitations.** Settings, plan names and retention periods change. The tutorial cannot tell you the setting in your own account; only your account screen can.

## A2. Google Sheets: formulas for the business worksheets

**1. Business objective.** Build a cash-flow view and a stock check that recalculate correctly.

**2. Required tools.** A Google account with Google Sheets. The worksheets in the Editable Business Toolkit.

**3. Input preparation.** Enter synthetic opening cash and monthly flows. Keep one row per month.

**4. Step-by-step instructions.**

- Put opening cash in B2 and cash in and cash out in C2 and D2.
- In E2 enter `=B2+C2-D2` for closing cash. Copy the formula down, with each opening cell linked to the previous closing cell.
- For a stock reorder check, use `=IF(Q2<=N2,"YES","NO")` to flag items at or below the reorder point (Google's function list confirms the IF syntax as `IF(logical_expression, value_if_true, value_if_false)`).
- For a count of items above a threshold, use `COUNTIF(range, criterion)`, which the function list confirms.
- Use `ROUNDUP(value, [places])` to round an order quantity up to whole units; the toolkit uses it, and Google's function list gives that syntax. With `places` left out, it rounds up to a whole number.

**5. Copy-ready prompt (untested in this environment).**
```
Here is a monthly cash table (below) with columns month, opening cash, cash in, cash out. Write the spreadsheet formula for closing cash in each row, and the formula for the next month's opening cash. Explain each formula in one sentence. Do not calculate values. Table: [paste]
```

**6. Actual tested output.** The worksheet formulas were recalculated in LibreOffice, not in Google Sheets. Recalculate one month by hand in your own copy before you rely on it (step 7).

**7. Output verification.** Recalculate one month by hand. Confirm that closing cash equals opening plus cash in minus cash out.

**8. Common errors.** Opening cash not linked to the previous closing cash. Blank cells treated as zero without a check. Ranges that do not cover the new rows.

**9. Business implementation guidance.** Keep the formulas in one sheet, lock them, and check totals against the bank statement each month.

**10. Expected limitations.** Google's function list changes. Confirm each function before using it in a business record.

## A3. Microsoft Excel: the same worksheet logic

**1. Business objective.** Run the same cash-flow and reorder checks in Excel.

**2. Required tools.** Microsoft Excel and the toolkit workbook.

**3. Input preparation.** Synthetic data only, as in A2.

**4. Step-by-step instructions.** The formulas are the same as in A2 (`=B2+C2-D2`, `=IF(...)`, `=COUNTIF(...)`, `=ROUNDUP(...)`). Use the same layout, and record the Excel version you used, since function support varies between versions. Check the function's syntax in Microsoft's own function reference for your version.

**5. Copy-ready prompt (untested in this environment).**
```
I use Microsoft Excel. For the table below, write one formula per column that calculates closing cash, and explain what each argument means. Do not assume any function is available unless I say so. Table layout: [describe columns]
```

**6. Actual tested output.** None. The author has not tested these formulas in Excel; check one row by hand (step 7).

**7. Output verification.** As in A2. Compare the result with a manual calculation for one row.

**8. Common errors.** Mixing relative and absolute references. Formulas copied into merged cells.

**9. Business implementation guidance.** Use one tool for the worksheet of record and do not keep two versions in parallel.

**10. Expected limitations.** This tutorial does not cover macros or add-ins.

## A4. Canva: visuals for marketing content

**1. Business objective.** Make a consistent social image from an approved fact sheet, with the brand colours and no unlicensed images.

**2. Required tools.** A Canva account. The brand colour list from your brand standards.

**3. Input preparation.** Write the approved text first. Choose images only from sources whose licence you have checked.

**4. Step-by-step instructions.** Create a design at the size the platform offers for your channel. Add the approved text, then set the brand colours. Check each image's licence in the platform before publishing. Keep a record of the licence for every asset.

**5. Copy-ready prompt (untested in this environment).**
```
Write the text for one square social image, under 25 words, from this approved fact sheet only: [paste]. Give a headline and one supporting line. Mark any claim that is not in the fact sheet as NOT IN SHEET.
```

**6. Actual tested output.** None.

**7. Output verification.** Check every word in the design against the approved fact sheet. Check the licence record.

**8. Common errors.** Using a template image whose licence does not cover commercial use. Text too small on a phone screen.

**9. Business implementation guidance.** Keep a brand kit: colours, fonts and approved text blocks. Check the design on a phone before posting.

**10. Expected limitations.** Platform features, licence terms and plan limits change. Read the platform's current licence page for each asset type.

## A5. No-code automation platforms (general method)

**1. Business objective.** Connect one form to one sheet with a validated AI step and a human approval point.

**2. Required tools.** Any no-code workflow platform you have chosen after reading its pricing and data terms, a test form and a test sheet.

**3. Input preparation.** Data map and design card, as in Chapters 12 and the workbook.

**4. Step-by-step instructions.** Build against the test copy only. Add the trigger, then one step at a time. After each step, run one test record. Add the log step. Run the eight standard test cases from the workbook before switching on the live form.

**5. Copy-ready prompt (untested in this environment).**
```
Here is my design card (below). List the steps in the order the platform will run them, the test case that proves each step, and every point where a person must approve. Do not add steps not on the card. Card: [paste]
```

**6. Actual tested output.** None. This is a general method; the author has not built it on a specific platform.

**7. Output verification.** Run the test matrix. Each case must pass before the live form is connected.

**8. Common errors.** Building against live data. Duplicate submissions. Missing required fields.

**9. Business implementation guidance.** Keep the design card and test log with the automation. Review them monthly.

**10. Expected limitations.** This is a method, not a specific platform. Platform features and prices must be checked on the vendor's own pages.

## A6. Sources checked for this appendix

Each vendor statement in this appendix was read on the vendor's own page on the date shown. Pages change; read them again before you act.

| Item | Source checked | Date | What it confirmed |
|----------|------------|------|----------------|
| ChatGPT Business data statement | OpenAI Help Center, "ChatGPT Business overview" | 2 Dec 2026 | "OpenAI won't train on your workspace's data." |
| Claude consumer model-improvement setting | Anthropic privacy help article 12109829 (privacy.claude.com) | 2 Dec 2026 | Toggle name and location for Free, Pro and Max; commercial products covered separately |
| Gemini history setting and training | Google Gemini Apps privacy hub (support.google.com/gemini/answer/13594961) | 2 Dec 2026 | "Gemini History"; history used for training depending on settings; work or school accounts may have different terms |
| Microsoft 365 Copilot training statement | Microsoft Learn, "Data, Privacy, and Security for Microsoft Copilot" | 2 Dec 2026 | Prompts, responses and Microsoft Graph data not used to train foundation models |
| Google Sheets IF, COUNTIF, ROUNDUP | Google Sheets function list (support.google.com/docs/table/25273) | 2 Dec 2026 | Syntax as quoted in A2 |
| Excel functions | Not checked for this book | — | Check Microsoft's function reference for your version |
