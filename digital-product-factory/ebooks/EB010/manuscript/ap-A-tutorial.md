# Appendix A: Practical Tutorial

**Tool:** Excel or Google Sheets, with the rupee cost worksheet supplied with this book (sheet Rupee cost); a chat assistant for the reply step, with the data setting checked first

**Functions used:** Multiplication, MAX, IF and COUNT. All three named functions appear on both Google's and Microsoft's published function lists (see References).

**1. Business objective.** Estimate the monthly cost of a vendor plan in rupees with tax and extra units, and draft a rate-card reply that uses only the approved card.

**2. Required tools.** The tool above, and the rupee cost worksheet supplied with this book (in the worksheets folder of the download).

**3. Synthetic input preparation.** EXAMPLE values only, not prices: plan price B2 = 1000 INR before tax; tax B3 = 18 (enter the number 18, not 18%; the formula divides by 100); included units B4 = 500; expected units B5 = 650; extra-unit charge B6 = 1.50 INR before tax. Synthetic rate card for the reply step (invented, not a real business's card). Use synthetic values first. Do not enter real personal, client or confidential data until you have checked your tool's data settings.

**4. Step-by-step instructions.**

1. Enter the five inputs in B2:B6. Replace each example value with the figure from the vendor's page, with the date and the page address. Confirm the tax rate with your accountant.
2. Extra units B7: `=MAX(0,B5-B4)`.
3. Subscription with tax B8: `=B2*(1+B3/100)`.
4. Extra units with tax B9: `=B7*B6*(1+B3/100)`.
5. Estimated monthly cost B10: `=IF(COUNT(B2,B3,B4,B5,B6)<5,"INCOMPLETE INPUT",B8+B9)`.
6. Reply step: paste only the synthetic rate card and a synthetic enquiry. Ask the assistant to quote only prices on the card and to write ESCALATE: for any price not on it. Check every price in the reply against the card. Before you paste a real rate card, confirm you are allowed to share it.

**5. Copy-ready prompt.** 
```
Using only the rate card below, draft a reply to the enquiry.
Rules: quote only prices that appear on the card. If a price is not on the card, write ESCALATE: and name the item. Do not add tax unless the card states it.
Synthetic rate card (invented): Blouse stitching, INR 250 per piece, minimum order 20 pieces; Embroidery, INR 400 per piece, minimum order 10 pieces.
Synthetic enquiry (invented): 'Can you quote 30 blouse stitchings and 12 embroideries?'
Paste both into the prompt.
Output: the reply, then one line per price quoted, with the card line it comes from.
```

**6. Expected output.** B7 = 150; B8 = 1,180; B9 = 265.50; B10 = 1,445.50 (example values). If B2 is blank, B10 shows INCOMPLETE INPUT. If expected units are 400, B7 = 0 and B10 = 1,180. (Expected values are calculated by hand or independently; they are not measured output.)

**7. Actual tested output.** The worksheet was recalculated in LibreOffice on 29 Nov 2026; it was not run in Excel or Google Sheets. Normal case: B7, B8, B9 and B10 match the expected values (pass). Plan price blank: B10 = INCOMPLETE INPUT (pass). Expected units 400: B7 = 0, B10 = 1,180 (pass). The reply step has not been tested: the prompt was not run in any AI assistant.

**8. Common errors and edge cases.** Tax applied twice (once in the plan price and again in the formula) is a common error: B2 must be before tax. A blank input must not produce a cost: the COUNT guard blocks this. The data setting of the assistant: this book does not state any vendor's data or training setting, because these differ by vendor and plan and can change. Check your own account's privacy and data settings, including any business-plan terms, and record what you see with the date.

**9. Business implementation guidance.** Keep the vendor page and its date next to the sheet. Re-check prices before each renewal.

**10. Limitations.** This tutorial states no vendor price, tax rate or plan limit; all rupee values are examples. The reply step is written out but untested. Data terms for business plans differ by vendor; read them on the vendor's own page and record the date.
