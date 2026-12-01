# Business configuration — what the owner can change without code
Dashboard: **Admin → Business** (view: finance and above; edit: owner role `settings.manage`). Every change is validated, applied within seconds, and written to the audit log with before/after values. Unapproved features are registered as **locked**: the dashboard and API refuse to switch them on.
| Area | Where | Effect | State |
|---|---|---|---|
| Marketplace commission | Admin → Commission (propose → owner approves; scopes global/category/shop) | applied to seller items at checkout; seller checkout is blocked while no approved rate exists | no rate exists |
| Affiliate commission | same screen, scope `affiliate` | platform-funded earnings on referred orders | inactive until approved; payouts disabled |
| Seller subscriptions / customer subscriptions | Admin → Business (plans list) + API create/approve | free approved plans can be subscribed; paid billing locked (`subscriptions.paid_billing_enabled`) | locked |
| Featured listing charges | `featured.listing_fee_minor` (reference) / `featured.billing_enabled` | no billing flow exists; admins feature products manually | locked |
| Product pricing & regional pricing | Admin → Products → Prices (currency, licence, country, compare-at) | storefront price + checkout price; country price beats default; the owner-approved ₹499 / ₹2,000 set price is price-locked | set price: INR only |
| Coupons, campaigns | Admin → Coupons; seller/admin campaign API | percent/fixed; campaign discount before coupon | none |
| Refund rules | `refund.window_days`, `refund.policy_summary` | window enforced for staff (owner may override); summary shown at checkout | unlimited, empty |
| Seller payout settings | `payout.min_minor`, `payout.hold_days`; `payout.live_enabled` locked; `international.settlements_enabled` locked | sandbox settlements honour minimum/hold; no real payouts exist | sandbox only |
| Tax settings | `tax.enabled`, `tax.rate_bps`, `tax.label` | tax-exclusive tax on discounted item price, ledger `tax_payable`, proportional refund reversal; off until a CA confirms the treatment | off |
| Currency settings | `currency.supported`, `currency.default` | which currencies can be paid | INR, USD |
| Download limits | `download.max_per_file`, `download.link_ttl_seconds` | applies to new purchases / new links | 5 per file, 300 s |
Deployment gates deliberately **not** switchable from the dashboard: live payments, live settlements, AI provider (environment variables), so a compromised dashboard session cannot start moving real money.
Preserved owner decisions (tested): the ten-book set is sold as a bundle at ₹499 against ₹2,000, author Sharayu Gaigole, no USD price, no individual book prices. None of the locked/disabled features affects direct sales (`test_gates.py`, `test_business_config.py`).
