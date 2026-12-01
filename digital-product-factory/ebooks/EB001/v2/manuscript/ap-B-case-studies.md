# Appendix B: Case Studies (Hypothetical)

**All six case studies are hypothetical.** The businesses, owners and numbers are invented to illustrate the method. No real business results are claimed. Use them as worked examples, then build your own case from your own records.

Each case follows the same structure: the original problem, the existing manual process, the AI-assisted process, implementation steps, required tools, cost considerations, human verification, risks and limitations, and performance measurement.

## B1. Retail: a homeware shop and reorder checks

**Original problem.** A small homeware shop ran out of its three best-selling items twice in one quarter.

**Existing manual process.** The owner counted shelves on Friday and ordered by feel.

**AI-assisted process.** A weekly sheet records the last eight weeks of sales for each item. The four-week average and the reorder point are calculated by formula. An AI chat assistant drafts the supplier order email; the owner checks quantities and approves.

**Implementation steps.** Set up the sheet with synthetic data first. Agree lead times with suppliers in writing. Run the sheet alongside the manual process for four weeks.

**Required tools.** A spreadsheet; a chat assistant with the training setting checked; the email account.

**Cost considerations.** Time to set up; the chat assistant subscription; the owner's checking time.

**Human verification.** The owner checks every quantity against the sheet before sending.

**Risks and limitations.** A promotion can distort the average; the sheet needs a promotion flag. Lead times change.

**Performance measurement.** Stock-outs per month; orders corrected before sending; time per weekly order.

## B2. E-commerce: a small online seller and returns

**Original problem.** Returns took a week to process, and customers asked the same questions about return conditions.

**Existing manual process.** Each return email was answered individually from memory.

**AI-assisted process.** A written returns policy and a short FAQ form the knowledge base. A chat assistant drafts replies that quote only the policy. Any refund decision goes to the owner.

**Implementation steps.** Write the policy and FAQ. Test ten synthetic return messages. Route refund requests to the owner.

**Required tools.** Store email; a chat assistant; the FAQ page.

**Cost considerations.** Writing time; assistant subscription; owner review time.

**Human verification.** Every refund and every reply quoting a date is checked.

**Risks and limitations.** An assistant may invent a policy term if the knowledge base is silent. The FAQ must say what to do when it is silent.

**Performance measurement.** Average days to first reply; number of replies corrected; repeat questions.

## B3. Service business: a bookkeeping practice for small clients

**Original problem.** Clients sent receipts in batches at month-end, and the practice spent days matching them.

**Existing manual process.** Receipts were typed into a ledger by hand.

**AI-assisted process.** Clients upload receipts weekly. An AI step drafts the date, supplier and amount for each receipt. A bookkeeper checks each draft against the image before posting.

**Implementation steps.** Agree a receipt routine with clients. Test the draft step with fifty synthetic receipts. Set a rule that totals are recalculated.

**Required tools.** A document intake folder; a spreadsheet; an AI tool used only on redacted images or text.

**Cost considerations.** Tool subscription; the bookkeeper's checking time; client onboarding.

**Human verification.** Every posted entry is checked by a bookkeeper. Any unclear item is queried.

**Risks and limitations.** Receipts with personal data must be redacted first. The practice must check the data terms of any tool it uses.

**Performance measurement.** Hours per client per month; query rate; entries corrected after posting.

## B4. Restaurant: a café and supplier orders

**Original problem.** Supplier orders were placed late, causing waste and shortages.

**Existing manual process.** The chef texted orders from memory.

**AI-assisted process.** A par-level sheet lists the minimum stock for each ingredient. The sheet flags items below par. An AI chat assistant drafts the order text, using only the flagged quantities. The chef approves before sending.

**Implementation steps.** Set par levels with the chef. Test the flag logic with synthetic stock counts. Start with one supplier.

**Required tools.** A spreadsheet; a messaging app; a chat assistant.

**Cost considerations.** Time to set par levels; subscription; the chef's approval time.

**Human verification.** The chef approves each order. The owner checks the weekly waste log.

**Risks and limitations.** Par levels change with the menu and season; they need reviewing monthly.

**Performance measurement.** Waste per week (recorded in the café's own log); late orders; stock-outs.

## B5. Professional services: a consultancy's proposals

**Original problem.** Proposals took three days to write, and they often repeated earlier wording with errors.

**Existing manual process.** Each proposal was copied from the last one and edited by hand.

**AI-assisted process.** A library of approved sections (scope, timeline, terms) is kept with dates. An AI tool drafts a proposal from the approved sections and the client's discovery notes. A senior consultant checks every claim and every price.

**Implementation steps.** Build the section library from three past proposals. Test the drafting step on two synthetic briefs. Set the review checklist.

**Required tools.** Document editor; section library; a chat assistant with the business training setting confirmed.

**Cost considerations.** Library-building time; subscription; senior review time.

**Human verification.** Every price, date and claim is checked against the library and the price list.

**Risks and limitations.** Confidential client details must not reach an unapproved tool. Proposal terms need the firm's legal review.

**Performance measurement.** Days from brief to proposal; corrections found in review; proposals accepted (recorded in the firm's own log).

## B6. Small manufacturing: a workshop's quality notes

**Original problem.** Quality issues were discussed in the workshop, but the reasons were not recorded, so the same defects returned.

**Existing manual process.** The supervisor wrote notes on paper at the end of the shift.

**AI-assisted process.** Notes are typed into a log with a fixed list of defect types. An AI step groups the notes by type each week and quotes the original lines. The supervisor confirms each group.

**Implementation steps.** Agree the defect list with the team. Test the grouping with fifty synthetic notes. Review the groups in the weekly meeting.

**Required tools.** A spreadsheet log; a chat assistant used on the anonymised log.

**Cost considerations.** Team time to agree the list; subscription; the supervisor's review time.

**Human verification.** The supervisor confirms each group and checks a sample of quoted lines against the original notes.

**Risks and limitations.** Notes may describe people rather than process; the log must focus on the process. Wrong groups can hide a real problem.

**Performance measurement.** Repeat defects per month (from the log's own counts); time to resolve the top defect type.
