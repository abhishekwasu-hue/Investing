# Complete visual review (2026-12-01)
**Open these (no installation needed):** everything is in `digital-marketplace/screenshots/complete-visual-review/` — `AMW_Marketplace_Complete_Visual_Review.pdf` (landscape, 245 pages), `AMW_Marketplace_Visual_Gallery.html` (browsable; download the folder or the ZIP so the full-size links work), `AMW_Marketplace_Page_Inventory.xlsx`, `AMW_Marketplace_All_Screenshots.zip` (all 222 original PNGs + gallery + inventory), `INDEX.md` (every screenshot with its URL), `FINDINGS.md`, `manifest.json`.
## How it was produced (real browser, real app)
The latest `main` was built (`next build`) and started locally with the FastAPI backend, real ClamAV and a **throw-away local PostgreSQL database** (`amw_review`, dropped afterwards). Playwright/Chromium captured full-page PNGs at **1920×1080, 820×1180 and 390×844 (2× scale)** through the actual UI. Isolated test accounts: customer (owns the set + a sandbox product), second customer (refunded order), seller (active test shop), admin (super_admin with MFA, real TOTP login), a user with unverified e-mail, and a fresh customer per screen size for the cart → checkout → payment flow. Nothing is a mock-up. Scripts: `scripts/review_seed.py`, `scripts/visual_review_capture.cjs`, `scripts/visual_review_build.py`.
**Data honesty:** real = EB001–EB010 covers, titles, formats, author, ₹499 / ₹2,000 set price (imported from the Factory files on `main`). Sandbox = accounts, orders, tickets, reviews, a test seller with two "Sandbox sample" products (no covers). **The ten books remain unpublished drafts**; only the Business E-book Set was marked published *inside the throw-away review database* so the storefront can be shown (same as the earlier launch audit). Nothing was published anywhere real, nothing deployed, no live payments.
## Page inventory (22 unique pages = 18 Next.js page templates, the legal template expanded to its 5 documents)
| Category | Unique pages | Pages |
|---|---|---|
| Public storefront | 5 | Home · Browse/search · Category listing · Product detail · Seller shop |
| Customer account | 4 | Wishlist · My account · Library (downloads) · Order detail |
| Seller dashboard | 1 | `/seller` (onboarding + dashboard) |
| Admin dashboard | 1 (14 tab views) | `/admin`: Overview, Products, Orders, Business, Moderation, Sellers, Commission, Categories, Homepage, Coupons, Support, System, Ledger, Audit |
| Authentication | 4 | Log in (incl. MFA step) · Create account · Reset password (2 steps) · Verify e-mail |
| Checkout and payments | 1 | Cart + checkout + sandbox payment (success/failure states) |
| Legal and support | 6 | Help centre · Terms · Privacy · Refunds · Licences · Copyright complaints |
| Settings | 0 dedicated | profile/password are in My account; business settings in Admin → Business/System |
| Error / empty-state pages | 0 custom | default Next.js 404 only; empty states are in-page (captured as additional states) |
| **Total** | **22** | plus non-HTML routes `robots.txt` and `sitemap.xml` (captured) |
## Screenshots: 222 = 74 screens × 3 sizes
41 regular screens (9 storefront, 4 customer, 1 seller, 14 admin tabs, 4 authentication, 3 checkout, 6 legal/support) + 33 additional states (empty search/category/cart/library, 404s, failed/refunded orders, login errors, MFA step, validation errors, unverified account, logged-out access, admin as customer, publication blockers expanded, Marathi/Arabic/Japanese storefront, robots/sitemap).
## Verification of coverage
All 18 `page.tsx` routes, `robots.ts` and `sitemap.ts` have screenshots (dynamic routes: 3 categories, 4 products incl. a real draft book that correctly returns 404, 5 legal documents + an unknown one, 3 orders, 1 shop). Every capture returned the expected HTTP status (the four intentional 404 states return 404); no uncaught JavaScript errors; expected logged-out `401 /api/auth/me` console lines are normal behaviour. A first capture run showed stale data from an old test database (Next.js on-disk fetch cache); it was discarded, the cache set aside, a preflight check added, and the review database re-seeded and recaptured.
## Findings (separate lists; nothing excluded) — details in `FINDINGS.md`, XLSX "Findings", PDF last pages, gallery top
**Broken / defects:** B1 `/library` overflows horizontally on tablet (838 px in 820) and mobile (543 CSS px in 390) because of long file-name buttons · B2 `favicon.ico` 404 on every page · B3 `/admin` as a customer shows the admin shell with "insufficient permissions" instead of redirecting.
**Incomplete interfaces:** I1 Admin Ledger = reconciliation banner only · I2 Admin Homepage form empty until saved · I3 no custom 404/error pages · I4 no dedicated Settings page · I5 Razorpay overlay not shown (sandbox provider; needs real test keys) · I6 seller KYC uses a native `prompt()` (not capturable) · I7 backend-only features without screens (affiliate, subscriptions, licence verification) · I8 individual book pages not public (drafts).
**Placeholder content:** H1 five legal pages are draft placeholders · H2 order page "tax format pending legal review" · H3 sandbox/test data in this review · H4 non-English text machine-drafted · H5 books are drafts with publication blockers.
These were **not fixed** (inspection only; no redesign or new features). B1–B3 are small fixes that can be scheduled if the owner wants them before staging.
