# SOURCES.md — Primary-source register (India-first digital-products marketplace)

Access date for all rows: 2026-12-01. Method: WebFetch of official pages, plus WebSearch result summaries.
Confidence key: **V** = verified-from-primary (official page fetched this session); **S** = secondary / search-summary only (official URL surfaced, page text not fetched, or non-official source); **U** = UNVERIFIED — page not accessible.
Note: several Razorpay docs URLs resolve to the US-locale docs (`/docs/us/...`); India-specific text must be re-checked with `?preferred-country=IN`.

## 1. Verified facts — Razorpay

| # | Geography | URL | Finding | Implementation implication | Conf |
|---|---|---|---|---|---|
| R1 | Global/API | https://razorpay.com/docs/api/orders/ | `POST /v1/orders` "Creates an order by providing basic details such as amount and currency." | Create a server-side Order per checkout attempt. | V |
| R2 | **US locale only** | https://razorpay.com/docs/api/orders/create/ | `amount` = "smallest currency sub-unit (cents)"; `currency` ISO code; `receipt` optional, up to 40 chars, unique. Page shown was the US variant (USD only). | For INR the sub-unit is paise; the India page itself was NOT retrieved, so confirm `amount` in paise on the IN page before coding. Store `receipt` = internal order id (<=40 chars). | V for US text; INR paise = U (not seen on IN page) |
| R3 | Global | https://razorpay.com/docs/webhooks/validate-test/ | Signature in header `X-Razorpay-Signature`; "calculated using HMAC with SHA256", webhook secret = key, request body = message; validate on raw body ("Do not parse or cast"); duplicate deliveries expected, header `x-razorpay-event-id` "unique per event" for dedupe; old secret needed to validate retries after rotation. Retry schedule not stated on page. | Verify HMAC over raw bytes with constant-time compare; store `x-razorpay-event-id` in a unique-key table before processing; ack 2xx fast. | V |
| R4 | Global/US variant | https://razorpay.com/docs/us/payments/payment-gateway/web-integration/standard/integration-steps (via search) | Checkout success returns payment id, order id, signature; server computes `hmac_sha256(order_id + "|" + razorpay_payment_id, secret)` and compares. Some pages say use order_id from your own server records, not the one returned by Checkout. Direct IN page (…/server-integration/nodejs/payment-gateway/build-integration/) returned 404. | Verify on server before granting download access; use stored order id. | S (search summary of official docs) |
| R5 | Global | https://razorpay.com/docs/api/refunds/ | `POST /v1/payments/:id/refund` (normal and instant listed); fetch/list endpoints; `PATCH /v1/refunds/:id` updates notes; "full or partial refunds"; only `captured` payments refundable; `authorized` payments auto-refund if not captured within 3 days. Refund amount unit not stated on page; normal-vs-instant difference not explained. | Capture must complete before refund; build refund ledger keyed to refund id + webhook events. | V |
| R6 | Global/US variant | https://razorpay.com/docs/us/payments/dashboard/test-live-modes ; https://razorpay.com/docs/us/payments/dashboard/account-settings/api-keys (via search) | Test keys `rzp_test_…`, live `rzp_live_…`; separate key sets; secret shown once at generation; test mode needs no KYC; no real money moves. Direct fetch of /docs/payments/dashboard/test-mode/ was 404. | Separate env configs for test/live; never share keys. | S |
| R7 | India | https://razorpay.com/docs/payments/route/?preferred-country=IN (+ sub-pages "linked-account", "transfer-funds-to-linked-accounts") via search | Linked account's business must deal directly with your customers; written Route use-case submitted for Razorpay review; test deposit verifies linked-account bank details; 24-hour cooling period before transfers; linked-account settlements take 2 working days; transfers supported only in INR. Direct fetch of /docs/route/ was 404; full KYC/document list not found. | Route (split payouts to sellers) is gated on Razorpay approval; whether a marketplace of digital sellers qualifies is a Razorpay + legal question. Design payouts as a pluggable module, not hard-wired. | S |
| R8 | India | https://razorpay.com/docs/payments/international-payments/?preferred-country=IN (via search); fetched variant https://razorpay.com/docs/payments/international-payments/ was US-only | Dashboard path Account & Settings > International Payments > Activate; needs KYC complete and website with T&C, Privacy, Refund/Cancellation, Shipping pages; enabled only after banking-partner approval. Timelines differ across Razorpay blog pages (1–5 working days); a Razorpay FAQ blog mentions 3% platform fee on international cards. Blogs are not binding docs. | Treat international sales as a later phase; plan policy pages up front. | S (blog posts); fees = U |
| R9 | India | https://razorpay.com/blog/razorpay-rbi-pa-cb-licence-international-payments/ (blog title only) | Razorpay holds an RBI PA-CB licence per its own blog. Not confirmed on RBI list. | Do not rely; confirm with Razorpay in writing. | S |

## 2. Verified facts — Competitors (details in COMPETITOR_MATRIX.md)
Official pages fetched OK: Etsy fees help (360000344908, 360035902374), Gumroad /pricing, Payhip /pricing, Lemon Squeezy /pricing, TPT /Become-A-Seller. Fetch blocked (403/404): Envato author help, Creative Market support, Creative Fabrica open-store, Etsy Creativity Standards article, Gumroad refund help. Those rows rely on search-result snippets of official URLs and are marked S/U.

## 3. Verified facts — Indian legal pointers (all S unless noted; none were fetched from the official page)
| # | URL | What the search summary indicated | Conf |
|---|---|---|---|
| L1 | https://taxinformation.cbic.gov.in/content/html/tax_repository/gst/acts/2017_CGST_act/active/chapter10/section52_v1.00.html | Official CBIC page for CGST s.52 "Collection of tax at source" (amended by Finance Act 2023 w.e.f. 1 Oct 2023). Operator collects TCS on net taxable supplies by others; deposit within 10 days after month end; GSTR-8. Rate 0.5% (0.25% CGST+0.25% SGST or 0.5% IGST) per Notification 15/2024-CT per secondary commentary; date of notification differs between sources. | Section existence S; rate S/U |
| L2 | https://cbic-gst.gov.in/hindi/pdf/e-version-gst-fliers/OIDAR_online%20version_online%20version_20_July_2017.pdf | CBIC OIDAR flier: OIDAR defined in IGST Act; foreign supplier to non-taxable online recipient may appoint a person in taxable territory (conflicting secondary info on REG-01 vs REG-10). 2017 document; may be outdated. | S |
| L3 | CGST Act s.9(5) (e-commerce operator liable to pay tax on notified services) | NOT researched / not found. | U |
| L4 | https://www.rbi.org.in/Scripts/NotificationUser.aspx?Id=12896 | RBI (Regulation of Payment Aggregators) Directions, 2025, ref RBI/DPSS/2025-26/141, 15 Sep 2025; categories PA-O, PA-P, PA-CB; replaces 2020 guidelines; existing merchants onboarded by 31 Dec 2025 get one year to comply (per secondary analyses). Full text not read. | S |
| L5 | https://meity.gov.in (official notification not located) | DPDP Rules 2025 notified Nov 2025 (13/14 Nov per sources), phased: Board immediately, 12 months and 18 months stages (secondary). Exact stage mapping not verified. | S |
| L6 | consumeraffairs.nic.in (official text not located) | Consumer Protection (E-Commerce) Rules 2020 notified 23 Jul 2020; marketplace entity duties, Chief Compliance Officer, nodal officer, seller undertakings; applies to goods and services incl. digital (per law-firm commentary). June 2021 draft amendments; final status unknown. | S |
| L7 | DPIIT working paper (Dec 2025) – official PDF not located | Part 1 on AI training data / hybrid licensing; authorship/ownership of AI outputs deferred to later part. No official "Indian Copyright Office position" on AI outputs was found. | S / U |

## 4. Assumptions
- A1: Razorpay IN docs use paise (1 INR = 100 paise); consistent with Razorpay's "smallest sub-unit" wording but unseen on the IN page.
- A2: Seller payouts will be manual/ledger-based at launch unless Route eligibility is confirmed.

## 5. Proposals
- P1: Build webhook handler per R3 (raw body, HMAC-SHA256, event-id dedupe) and checkout verification per R4 as the only paths that mark an order paid.
- P2: Re-fetch every Razorpay row with `?preferred-country=IN` and via an authenticated dashboard before build.

## 6. Unresolved questions
- Does Razorpay Route accept a digital-products multi-seller marketplace, and what KYC does each seller need?
- Razorpay IN: refund amount units, instant refund eligibility, settlement timelines, international card activation for digital goods.
- Current status of CGST s.9(5), s.52 rate notification, OIDAR rules for foreign sellers/buyers.
- Final DPDP stage dates; E-Commerce Rules amendments; DPIIT part 2 on outputs.
