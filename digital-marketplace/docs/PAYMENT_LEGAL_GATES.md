# PAYMENT_LEGAL_GATES.md

Access date 2026-12-01. This is NOT legal advice and states NO legal conclusions. Each gate is a question for a qualified professional (CA / GST practitioner, advocate, RBI-regulatory counsel). Official-source pointers are given where found; "S" = only search-summary seen, "U" = UNVERIFIED — page not accessible.

## Verified facts (limited)
- V1: Razorpay Route transfers are INR-only; linked accounts need Razorpay review and a 24h cooling period (S; https://razorpay.com/docs/payments/route/?preferred-country=IN).
- V2: Razorpay webhooks: `X-Razorpay-Signature`, HMAC-SHA256 on raw body, `x-razorpay-event-id` for dedupe (V; https://razorpay.com/docs/webhooks/validate-test/).
- V3: CGST s.52 "Collection of tax at source" exists on the official CBIC repository (S; URL below).
- V4: RBI issued Regulation of Payment Aggregators Directions, 2025 on 15 Sep 2025 (S).

## Gates (question, official pointer, professional required, blocks what)

| # | Gate / question for professional | Official pointer | Conf | Approver | Blocks |
|---|---|---|---|---|---|
| G1 | If the platform collects buyer money and later pays sellers, is the platform acting as a payment aggregator / collecting on behalf of sellers under RBI rules, or can it avoid holding funds (e.g. via Razorpay Route or direct-to-seller settlement)? What does the 2025 Directions require of a merchant that is not itself an aggregator? | https://www.rbi.org.in/Scripts/NotificationUser.aspx?Id=12896 | S (full text not read) | RBI-regulatory counsel | Seller payouts, escrow/holding of funds |
| G2 | Does Razorpay Route (INR-only, linked accounts, use-case review) permit this marketplace model, and what seller KYC does it need? | Razorpay Route docs (R7 in research/SOURCES.md) | S | Razorpay written confirmation + counsel | Split payments |
| G3 | Is the platform an "e-commerce operator" under CGST s.52 required to collect TCS on sellers' net taxable supplies? Current rate and notification (secondary sources say 0.5% under Notification 15/2024-CT; date conflict between sources)? Registration, GSTR-8 duties? | https://taxinformation.cbic.gov.in/content/html/tax_repository/gst/acts/2017_CGST_act/active/chapter10/section52_v1.00.html | S | GST practitioner / CA | Seller payout amounts, launch registration |
| G4 | Does CGST s.9(5) (operator liable to pay tax on certain notified services) apply to any service types sold here? Digital goods vs services classification? | Not located | U | GST practitioner | Pricing, invoicing |
| G5 | Are digital downloads sold to Indian consumers or to foreign buyers "OIDAR" under IGST Act; who is liable for GST when the seller is Indian, foreign, or unregistered; what happens with export of services and foreign-buyer sales? Is GST registration needed before first sale/threshold-free for operator? | CBIC OIDAR flier (2017): https://cbic-gst.gov.in/hindi/pdf/e-version-gst-fliers/OIDAR_online%20version_online%20version_20_July_2017.pdf | S (old; check current law) | GST practitioner | Tax invoice format, foreign sales phase |
| G6 | Is the platform a "marketplace e-commerce entity" under the Consumer Protection (E-Commerce) Rules 2020 (Chief Compliance Officer, nodal officer, grievance timelines, seller undertakings, return/refund display)? Status of the 2021 draft amendments? | consumeraffairs.nic.in (official text not located) | S/U | Advocate | Policy pages, grievance flow, refund rules |
| G7 | DPDP Act 2023 and DPDP Rules 2025: which obligations are live on which dates (secondary: Board immediate; later stages at 12 and 18 months from Nov 2025)? Consent notices, children's data, retention, breach reporting, cross-border transfer of buyer/seller data, processor contracts with Razorpay/hosting. | MeitY notification (not located; check meity.gov.in) | S | Privacy counsel | Signup, analytics, email, logs retention |
| G8 | Copyright: who owns/may license AI-generated or AI-assisted products under the Copyright Act 1957? No official Copyright Office position on AI outputs was found; DPIIT working paper Part 1 (Dec 2025) reportedly covers training data only. Seller warranty, indemnity, takedown/notice process, intermediary safe harbour (IT Act s.79) positioning. | DPIIT paper (official PDF not located) | S/U | IP counsel | Seller terms, AI-disclosure policy, takedown flow |
| G9 | Seller terms: platform as intermediary vs seller-of-record for the buyer; licence terms to buyers; refund policy for digital goods (consumer-law treatment of non-returnable digital content); chargeback handling. | n/a | U | Advocate | Terms of Service, refund policy |
| G10 | Income tax: TDS/TCS on seller payouts (e.g. e-commerce participants), PAN collection, reporting for foreign sellers. | Not researched | U | CA | Payout engine |
| G11 | International card payments: Razorpay activation, Indian regulatory treatment of export collection, FEMA/purpose codes, forex handling. | Razorpay IN international page (R8) | S | CA + Razorpay | International phase |

## Required professional approvals before launch (list, not a conclusion)
1. RBI-regulatory counsel: fund-flow model (G1, G2).
2. GST practitioner/CA: registration, s.52, s.9(5), OIDAR, invoicing (G3–G5, G10).
3. Advocate: Terms, Privacy Policy, Refund Policy, E-Commerce Rules compliance, grievance officer (G6, G9).
4. Privacy counsel: DPDP readiness (G7).
5. IP counsel: seller licence, AI-content and takedown policy (G8).
6. Razorpay: written confirmation of account type, Route eligibility, digital-goods category approval.

## Assumptions
- A1: Launch is India-only, INR-only, digital products only, with no AI-generated-content claims by the platform itself.

## Proposals
- P1: Phase 1 = single-merchant-style checkout with manual, ledgered seller payouts only after G1–G3 are answered.
- P2: Ship policy pages (Terms, Privacy, Refund, Contact/Grievance) before enabling live payments; Razorpay activation lists them as prerequisites (S).
- P3: Keep an AI-disclosure field on each listing and a seller warranty of rights; wording to be set by IP counsel.

## Unresolved questions
- Which regulatory category the platform falls in (G1) — decides all payout design.
- Current official text of s.9(5), s.52 rate notification, DPDP commencement table, E-Commerce Rules amendments.
- Any official Indian Copyright Office statement on AI-generated works.
