# AI Digital Product Factory — Master Plan v1.0
Date: 28 November 2026 | Status: Proposed baseline; market validation pending

## 1. उद्दिष्ट व व्याप्ती
कमी गुंतवणुकीत मूळ, उपयुक्त डिजिटल उत्पादने तयार करणे, प्रकाशित करणे, विक्री करणे आणि प्रत्यक्ष नफ्यानुसार विस्तार करणे. प्रथम तीन उत्पादने आणि 100 वास्तविक ग्राहक हे लक्ष्य; हमी नाही. SaaS, video factory आणि मोठे agent architecture सध्या व्याप्तीबाहेर.

## 2. उपलब्ध संसाधने
ChatGPT: research, product specification, design, QA, ad creatives. Claude/Claude Code: content, templates, store coding, tests. Laptop: production and review. Hostinger VPS/domain: storefront, payment verification and delivery. Existing subscriptions are not unlimited production API access. Keep existing hosted apps isolated; check RAM, disk, backups before deployment.

## 3. प्रारंभिक उत्पादन पोर्टफोलिओ
| ID | Product | Deliverables | Proposed price | Audience |
|---|---|---|---:|---|
| DP001 | 50 Micro SaaS Business Ideas | Original ebook, 50 idea cards, validation checklist, implementation prompts | ₹599 | Entrepreneurs |
| DP002 | Small Business Mega Toolkit | Tested Excel trackers, Word templates, PDF instructions | ₹999 | Small businesses |
| DP003 | Kids Science Activity Bundle | Age-appropriate printable PDF, parent guide, answer key | ₹299 | Parents and teachers |
Prices and topics are hypotheses. Validate competing offers, buyer pain, willingness to pay and differentiation before production. Start with DP001 only if evidence supports it; otherwise reorder. Do not copy competitors or claim unverified earnings.

## 4. Manufacturing SOP
1. Research: record dated sources, competitor prices, customer problems and gaps; interview at least five prospective buyers per niche where feasible.
2. Specification: define audience, promise, deliverables, exclusions, language, format, acceptance tests and price hypothesis.
3. Production: Claude drafts; ChatGPT independently reviews; create original examples, templates and graphics with commercial-use rights.
4. QA: fact-check claims, verify citations, test every spreadsheet formula and link, review grammar, print/mobile readability, age suitability and copyright. Human approval required; no fabricated reviews or data.
5. Package: versioned PDF/ZIP, preview, cover, README, license, support instructions and checksum. Keep editable sources separately.
6. Publish: individual landing page with truthful benefits, preview, price, FAQs, refund terms and buy button.
7. Deliver: verify payment server-side, issue expiring download token, send receipt and download instructions; log fulfillment.
8. Improve: record feedback, refunds, defects, ad performance and release notes. Update product versions without silently replacing approved files.

## 5. Store MVP
One domain, shared catalogue, product-specific pages, checkout, verified payment webhook, thank-you page, private storage, signed downloads, orders, receipts and minimal admin dashboard. Prefer existing/simple stack over new architecture. Razorpay or Cashfree subject to onboarding and approval. Verify webhook signature and order/amount/currency/status; idempotent fulfillment; never trust redirect alone. HTTPS, secrets outside Git, access controls, backups, restore test, minimal personal data, privacy/refund/license terms. Test successful, failed, duplicate and refunded payments plus expired download links. No live deployment until acceptance and compliance approval.

## 6. 30-day execution roadmap
| Days | Work | Exit gate |
|---|---|---|
| 1–3 | Research 20 ideas; shortlist 3 | Evidence-backed product briefs |
| 4–7 | Produce first three prototypes | Complete deliverables |
| 8–10 | QA and packaging | Human approval, no critical defects |
| 11–14 | Store MVP | Working staging catalogue |
| 15–16 | Payment/delivery tests | Verified sandbox transactions |
| 17–18 | 3–4 ad creatives per product | Accurate claims, tracking ready |
| 19–23 | Small Meta Ads experiment | Spend cap and recorded results |
| 24–25 | Review funnel and economics | Continue/revise/stop decision |
| 26–30 | Improve winner, retest | Positive contribution evidence before scaling |
Schedule is provisional; no paid launch before service-rule, tax and payment onboarding checks.

## 7. Budget and unit economics
Additional initial budget proposal ₹4,000–6,000: ads ₹3,000–5,000, contingency ₹1,000. Existing subscriptions/hosting are not free in long-run economics. Taxes, payment fees, refunds and API costs additional. Allocate ad budget in small capped tests; do not auto-increase. Example ₹499 price − ₹150 CAC − ₹25 other variable costs = ₹324 before tax and fixed costs. Actual contribution = net revenue excluding collected tax − refunds − gateway fees − variable delivery/support − acquisition cost. Break-even CAC = net revenue less non-ad variable costs. Track visits, checkout starts, paid orders, conversion, CAC, refunds, contribution and support burden. Do not scale on ROAS alone or small noisy samples. Pause on broken checkout, negative contribution or misleading claims.

## 8. Governance and scaling
Check applicable government service conduct rules and required permission before commercial involvement; company structure does not itself resolve restrictions. Verify GST/invoicing, consumer protection, privacy, commercial rights and payment onboarding with appropriate professionals. Proposed milestones: 3 products month 1, 15 month 2, 30 month 3, 100 month 6, 300 year 1 only if demand, quality and profitability justify expansion. No guaranteed revenue.

## 9. Repository operating rules
Folder: digital-product-factory/. MASTER_PLAN.md is baseline; STATUS.md records progress, evidence, blockers, next action and decisions. Each product gets products/DPxxx/ with brief, research, source, QA and release manifest. Store code under store/ and campaign records under marketing/; never commit credentials, customer data or unlicensed assets. Large binaries outside Git where appropriate. Every completed task must update STATUS.md and relevant files; commit with descriptive message. Read plan and status before starting; avoid repeating completed work or expanding scope without approval.

## 10. Immediate next action
Phase 1: research and validate 20 ideas, rank by buyer pain, demand evidence, competition, production effort, margin and rights risk; select three with evidence. Prepare DP001 specification only after ranking. Do not build store or buy ads yet. Current state: planning only; no market validation, production, payment setup or advertising completed.
