# UX Competitor Review (customer-facing features)

Date: 2026-12-01. Read-only research. Only official public pages; no logins; blocks not bypassed.
Evidence key: V = page fetched and read; S = only a search-result snippet/summary of an official page (page itself not read by me); U = blocked/unreachable (not verified).
Patterns only; no designs copied. Anything not marked V/S is NOT verified. "Not stated" = the page I read did not mention it (it does not prove absence).
Several competitor help pages are old (some 500-1,700 days per the search tool); wording may have changed.

## 1. Fetch status

| Site | Page | Status |
|---|---|---|
| Etsy | help.etsy.com/hc/en-us/articles/115013328108 (Download a Digital Item) | V |
| Etsy | help.etsy.com/hc/en-us/articles/115013196707 (Purchase an Item) | V |
| Etsy | help.etsy.com/hc/en-us/articles/115015628347 (Manage Digital Listings; seller-side, file limits) | V |
| Etsy | help.etsy.com/hc/en-us/articles/115015627947 (Search for Items and Shops) | S |
| Etsy | help.etsy.com/hc/en-us/articles/360000343608 (search article guess) | U (404) |
| Gumroad | gumroad.com/help (index) | V but empty (title only) |
| Gumroad | /help/article/199, /195 (access purchase, issue with purchase) | V but empty (title only); content from S |
| Gumroad | /help/article/268, 194, 204, 128, 133, 191, 327; gumroad.com/discover | S |
| Creative Market | help.creativemarket.com, support.creativemarket.com articles (downloads, refund) | U (403 on fetch); content from S |
| Creative Fabrica | help.creativefabrica.com (index and "where is my purchase") | U (403 on fetch); content from S |
| Payhip | help.payhip.com index | V (category titles only) |
| Payhip | help.payhip.com/article/158-buying-from-payhip | V |
| Payhip | help.payhip.com/article/379, 82, 208 | S |
| Teachers Pay Teachers (extra) | help.teacherspayteachers.com articles (refund, purchases, receipts) | U (403 on fetch); content from S |
| Envato Market | not attempted | not reviewed |

## 2. Findings per marketplace

### Etsy
- Search/filters (S, /115015627947): sort control ("Most relevant" dropdown) for price, top reviews, newest; filter panel with price, shop location, category, item type (Handmade/Vintage); opened by "Show filters" (web) or filters icon (app). No digital-specific filter stated; digital listings are marked "Digital Download" under the listing in results, "Instant Download" on the image in the app.
- Product page / formats (V, /115015628347 and /115013328108): supported types .bmp .doc .gif .jpeg .jpg .mobi .mov .mp3 .mpeg .pdf .png .psp .rtf .stl .txt .zip .ePUB .iBook; up to 5 files per listing, max 20MB each; buyer can check file type "under the listing's Highlights section".
- Previews: not stated on pages read.
- Checkout (V, /115013196707): "Continue as a guest" guest checkout; payment methods named include Klarna, iDEAL, Etsy gift cards; currency-conversion guide is linked; shop coupon codes entered via cart, "at the seller's discretion and can expire"; cart can edit/remove/save for later, divided by shop; separate receipt email per shop.
- Post-purchase (V): Account > Purchases > "Download Files" opens a Downloads page; "View Receipt" on listing page reaches Purchases; guest buyers get a download link in receipt email; files can generally be downloaded again, no stated count limit, while the order is not cancelled/removed; made-to-order items show "In progress" and email buyer when ready; Download button greyed while payment processing.
- Trust (V): "Purchase Protection" wording; digital listings "can't be returned or canceled"; problems such as item not matching listing or file not delivered "may be covered". No "secure payment" wording on the page read.
- Mobile (V): "You can't download a digital purchase through the Etsy app at this time" (use mobile browser/computer).
- Troubleshooting (V): check spam/Promotions tabs, disable ad blockers, re-download corrupted file, extract ZIPs.
- Accessibility statement: not stated on pages read.

### Gumroad
- Discover (S, gumroad.com/discover result pages, not a help article): filters for tags, min/max price, rating threshold; sort Default, Newest, Hot and new, Highest rated, Most reviewed, price low-high / high-low; category-scoped results; tag chips with counts. Labels may differ from the live UI.
- Product page (S): public product data includes rating count, average, star-percentage breakdown, individual reviews with optional seller response (from API docs, not a buyer how-to). Reviews can be hidden per product.
- Pricing/checkout (S, articles 128, 133, 327): discount codes can be automatic (original price shown crossed out beside discounted price) or entered at checkout; discounts do not stack, the larger applies; shareable discount links; pay-what-you-want with a minimum; $0 free products; purchasing-power-parity article exists.
- Post-purchase (S, article 199/204/194): buyer can create an account with purchase email and use the Library; without account, "View content" on the receipt opens the download page; buyer can generate an invoice from a link on the receipt; older purchases: Library > "View receipt".
- Refunds (S): sellers can refund fully or partly; buyers are told to reply to the receipt email (seller is main contact). Library access can be revoked separately by the seller.
- Mobile / accessibility: not stated.

### Creative Market (all via S; direct fetch blocked U)
- Previews (S): product pages include a file preview showing included file types and folder structure; fonts have a text preview tool.
- Licence (S): licence type appears on the receipt; Purchases page lets buyer open a licence to read its terms; support can send a PDF of licence terms.
- Downloads (S): from product page or Purchases page, including items no longer for sale; support can look up by email or order number; purchases do not expire while product remains on marketplace (shop owner can remove files).
- Refunds (S): digital products generally not returnable; eligible cases listed (duplicate purchase, certain technical issues, accidental purchase not downloaded); 3-day window; at Creative Market's discretion; wrong-licence exchange by buying correct one then requesting refund of original.
- Cart: help article "All About Creative Market's Shopping Cart" exists (title only, content not read).
- Search filters, guest checkout, currency, accessibility: not verified.

### Creative Fabrica (all via S; direct fetch blocked U)
- Library (S): purchased files in "Downloads & License Keys" of the account; list sorted newest first; search bar for a product; must be logged in; downloads come as .zip.
- Licence (S): every download/purchase includes a commercial licence; subscription downloads covered by Subscription License; not resellable/transferable.
- Refunds (S): generally not offered unless the product is faulty; subscription renewals not refundable; a 3-working-day indemnity refund clause exists.
- Business model note (S): one help page says a move to subscription-only from 31 May 2026; earlier purchases retain access. Not verified by me; confirm before relying on it.
- Search filters, previews, guest checkout, currency, accessibility: not verified.

### Payhip (customer-facing)
- Checkout (V, article 158): buyer enters email, selects payment method; "Buy Now" goes straight to checkout; PayPal or debit/credit card "depending on the seller's setup"; processed via Stripe and PayPal. Guest checkout, coupons, currency: not stated on that page.
- Post-purchase (V): email receipt with order details, download or login link, seller contact email; buyer can generate an invoice; digital products delivered instantly via a download page.
- Coupons (S): 100% coupon gives free access, applied at checkout, normal receipt still sent.
- Missing receipt (S): check spam, then contact seller/Payhip with purchase email; receipt can be resent.
- Refunds (S): if order is refunded/cancelled, download page access is revoked immediately; refund policy varies by seller (seller-run FAQs, not official policy). Access-denied errors: try a different browser.
- Help index (V): Buyers category (21 articles), Payments, Sales Tax, Marketing categories exist; contents unread.
- Search/discovery, previews, mobile, accessibility: not verified.

### Teachers Pay Teachers (extra; S only; direct fetch U)
- Purchases (S): "My Purchases" page for downloads; a receipt per order opened from there; itemised annual purchase list article exists.
- Refunds (S): digital sales final except damaged/missing file, preview/description that misrepresents content, or never downloaded; request within one year; case-by-case. Bundle file-opening help article exists.
- Previews: not stated in snippets.

## 3. Comparison against this storefront

Legend: Y = storefront has it (per feature list given); evidence column shows competitor evidence level.

| Area | This storefront | Etsy | Gumroad | Creative Market | Creative Fabrica | Payhip | TPT |
|---|---|---|---|---|---|---|---|
| Search with filters | Y (category, sort, currency, language, format, free samples) | V/S: price, category, sort, location | S: price range, rating, tags, sort incl. highest rated/most reviewed | U | U | not stated | U |
| Price filter | Not in list (currency only) | S | S | not verified | not verified | not stated | not verified |
| Rating filter / sort by rating | Not in list | S (sort top reviews) | S | not verified | not verified | not stated | not verified |
| Format filter | Y | not stated (digital marked in results) | not stated | not verified | not verified | not stated | not verified |
| Preview / sample | Y (cover/collage, PDF sample) | not stated | not stated | S (file/folder preview, font text preview) | not verified | not stated | not stated |
| File formats/sizes shown | Not confirmed in list | V (Highlights file type; limits 20MB x5) | not stated | S (file types/folder structure) | not verified | not stated | not stated |
| Licence terms visible | Legal pages only | not stated | not stated | S (on receipt and Purchases page, PDF on request) | S (commercial licence included) | not stated | not stated |
| Reviews/ratings | Y (verified buyers) | not stated in pages read | S (ratings, breakdown, seller replies) | not verified | not verified | not stated | not verified |
| Seller info | Y (shop page) | not stated | not stated | not verified | not verified | V (seller contact email on receipt) | not stated |
| Guest checkout | Not in list | V | not stated | not verified | U (login required to download) | not stated | not verified |
| Coupons | Y | V (cart, seller-defined, expiry) | S (auto and code, no stacking, link codes) | not verified | not verified | S | not verified |
| Multi-currency | Y (currency filter/checkout per Razorpay) | V (guide linked) | S (PPP article) | not verified | not verified | not stated | not verified |
| Cart | Y | V | not stated | S (article exists) | not verified | not stated | not verified |
| Receipt / invoice | Y (order page, invoice record) | V (per-shop email) | S (invoice generator on receipt) | S (licence on receipt) | not verified | V (invoice from receipt) | S |
| Library / re-download | Y (per-file downloads) | V (Purchases > Download Files) | S (Library) | S (Purchases page) | S (Downloads & License Keys, search, newest first) | V (download page via receipt link) | S (My Purchases) |
| Email delivery link for guests / lost link recovery | Not in list | V | S | S (support lookup) | not verified | S | not verified |
| Wishlist | Y | not verified | not verified | not verified | not verified | not verified | not verified |
| Refund wording | Legal pages (content not checked here) | V (not returnable; Purchase Protection) | S (seller-led) | S (3-day window) | S (faulty only) | S (seller-defined) | S (narrow exceptions, 1 year) |
| Help centre | Y | V | V (index empty to my fetch) | U/S | U/S | V | S |
| Mobile notes | Not stated | V (app cannot download) | not stated | not stated | not stated | not stated | not stated |
| Accessibility statement | Not in list | not stated | not stated | not verified | not verified | not stated | not verified |
| Languages | Y (10 UI languages) | not verified | not verified | not verified | not verified | not verified | not verified |

## 4. Essential launch-quality gaps (verified evidence only)

These are gaps relative to patterns that at least one competitor page states. Whether the storefront already covers them was NOT audited here (I used only the feature list given); verify against the code before acting. They are suggestions for decision, not built.

1. Lost-link / guest recovery path: Etsy (V) gives guests a download link in the receipt email and a spam-folder troubleshooting list; Payhip (V) receipt carries download or login link plus seller contact; Gumroad (S) lets buyers use the receipt link without an account. Check that the storefront order email carries a working download link and that a recovery path exists.
2. Download troubleshooting text near downloads: Etsy (V) states ZIP extraction, corrupted file re-download, file type check, ad-blocker advice. Short, per-format help on the library/order page.
3. File type and size shown before purchase: Etsy (V) points buyers to listing Highlights for file type; Creative Market (S) shows file types and folder structure. Confirm the product page shows formats and file sizes.
4. Licence terms reachable from the purchase/receipt: Creative Market (S) shows licence type on receipt and in Purchases; Creative Fabrica (S) states commercial licence included. Confirm a per-product licence statement is available at product page and order/library.
5. Price-range filter and rating sort/filter in search: Etsy (S) lists price filter and top-review sort; Gumroad (S) lists min/max price, rating threshold, sort by highest rated and most reviewed. Current list has category, sort, currency, language, format, free samples; a price range and rating filter are not in the list.
6. Plain refund wording on product/checkout: Etsy (V), Creative Market (S), Creative Fabrica (S), TPT (S), Payhip (S) all state digital-sale refund terms in clear language (windows or exceptions). Confirm the storefront states its own policy at product page and checkout; the policy itself is the owner's decision.
7. Guest checkout decision: Etsy (V) offers guest checkout; Creative Fabrica (S) requires login to download. The storefront list does not say which it supports; decide and state it.
8. Mobile download behaviour: Etsy (V) documents an app limitation; the storefront should be checked on phone for download and PDF-sample behaviour (owner rule D.3).

Not recommended as launch-essential (single-source only or unverified): subscriptions, pay-what-you-want, purchasing-power pricing, auto-applied discounts.

## 5. Not verified / limits
- Creative Market, Creative Fabrica and TPT direct pages returned 403; their content above is from search summaries only.
- Gumroad help articles fetched as titles only; content is from search summaries. Discover filter labels come from result pages, not a help article.
- No competitor accessibility statements or mobile layout claims were found, so none are asserted.
- Envato Market not attempted. Etsy product page elements (reviews, seller info, previews) not stated on pages read.
- No live-site UI was viewed; all findings are from help text, so current UI may differ.

## 6. Summary (10 lines)
1. Reviewed Etsy, Gumroad, Creative Market, Creative Fabrica, Payhip and TPT; Envato not attempted.
2. Fetched and read (V): Etsy download/purchase/digital-listing help, Payhip buying help and index.
3. Creative Market, Creative Fabrica, TPT returned 403; Gumroad articles returned titles only; those findings are snippet-level (S).
4. Etsy: guest checkout, shop coupons, per-shop receipts, Purchases > Download Files, no app downloads, 20MB x5 file limits (V).
5. Gumroad: Discover price/rating/tag filters and rating sorts, Library, invoice from receipt, non-stacking discounts (S).
6. Creative Market: file/folder preview, licence on receipt and Purchases page, 3-day refund window (S).
7. Creative Fabrica: searchable newest-first downloads list, commercial licence included, faulty-only refunds (S).
8. Payhip: receipt with download/login link, Stripe/PayPal, 100% coupons, access revoked on refund (V/S).
9. Candidate gaps: lost-link recovery, download troubleshooting, format/size and licence visibility, price/rating filters, refund wording, guest-checkout decision, mobile download check.
10. Storefront coverage of these gaps was not audited here; verify in code before acting; nothing was built.
