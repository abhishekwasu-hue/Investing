# Visual review findings (broken / incomplete / placeholder — kept separate, nothing excluded)
All 22 implemented pages were captured at three sizes; every route returned the expected HTTP status; no uncaught JavaScript errors were recorded. Expected logged-out `401 /api/auth/me` console lines are normal behaviour and not listed.

## Broken / defects
- **B1 Library page overflows horizontally on tablet and mobile** (`/library`): Long file-name buttons make the page wider than the screen: 838 px content in 820 px (tablet) and 543 CSS px in 390 px (mobile). Customers must scroll sideways; the sticky header is also squeezed. Screens: library, payment-success-library
- **B2 favicon.ico is missing (HTTP 404 on every page load)** (`/favicon.ico`): Every page logs a failed favicon request in the browser console. Cosmetic, but visible in the browser tab. Screens: home
- **B3 Opening /admin as a non-staff user shows the admin shell with 'insufficient permissions' instead of redirecting** (`/admin`): The tab bar of the control centre is rendered for a customer; only a red message tells them they lack permission (the API itself correctly returns 403). Screens: admin-as-customer

## Incomplete interfaces
- **I1 Admin → Ledger shows only a reconciliation banner** (`/admin (Ledger tab)`): No account balances or entries table; only 'ledger balanced' / discrepancy JSON. Screens: admin-ledger
- **I2 Admin → Homepage form is empty until content is saved** (`/admin (Homepage tab)`): Fields for hero text per language are blank; the storefront uses built-in default text meanwhile. Screens: admin-homepage
- **I3 No custom 404 or error pages** (`any unknown route`): Default Next.js '404 This page could not be found' text; no error boundary page, no styled empty-route page. Screens: not-found-route, not-found-product, not-found-draft-book, not-found-legal
- **I4 No dedicated Settings page** (`/account, /admin`): Personal settings live in My account (profile, password); business settings in Admin → Business and System. There is no separate settings route. Screens: account, admin-business
- **I5 Razorpay payment window cannot be shown** (`/cart`): The cart uses the sandbox provider here; the Razorpay Checkout overlay needs real Razorpay test keys (not provided) and is an external window. Screens: checkout-sandbox
- **I6 Seller KYC uses a browser prompt() dialog** (`/seller`): A native browser dialog collects the PAN digits for sellers whose KYC is not submitted; native dialogs cannot be screenshotted (test seller was pre-approved). Screens: seller-dashboard
- **I7 Backend features without any screen** (`—`): Affiliate programme, customer subscriptions, licence-key verification and seller coupons UI beyond the seller dashboard form have no customer-facing pages (APIs exist; disabled by owner decision). Screens: —
- **I8 Individual book pages are not public** (`/p/<book>`): EB001–EB010 are unpublished drafts, so their own product pages return 404; the set page shows all ten covers and details. Drafts are visible only in Admin → Products. Screens: not-found-draft-book, admin-products-blockers-open

## Placeholder / draft content
- **H1 Legal pages are draft placeholders** (`/legal/terms, /privacy, /refunds, /licenses, /copyright`): Each page states 'Not legally reviewed — this page is a draft'; text is short placeholder-grade copy pending professional legal review. Screens: legal-terms, legal-privacy, legal-refunds, legal-licenses, legal-copyright
- **H2 Invoice-style order page: tax format pending legal review** (`/orders/[number]`): Order pages say 'not a tax invoice — tax format pending legal review'. Screens: order-detail
- **H3 Sandbox / test data in this review** (`various`): 'Sandbox sample' products without covers, shop 'Sandbox Studio (test seller)', 'Sandbox mode' notice at checkout, test accounts and reviews — created only for this review in a throw-away local database. Screens: product-sandbox-planner, shop, checkout-sandbox
- **H4 Non-English storefront text is machine-drafted and unreviewed** (`/ (language switcher)`): Marathi, Hindi, Arabic, Japanese and other storefront strings were drafted by software and need native-speaker review; dashboards are English only by design. Screens: home-lang-mr, home-lang-ar, home-lang-ja
- **H5 The ten books are unpublished drafts with publication blockers** (`/admin (Products)`): Only the Business E-book Set is marked published, and only in the review database, to show the storefront; the real state of EB001–EB010 is 'draft'. Screens: admin-products-blockers-open
