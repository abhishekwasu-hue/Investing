# COMPLETE VISUAL REVIEW (verbatim owner instruction, 2026-12-01)
Inspect the latest AMW Digital Marketplace implementation in abhishekwasu-hue/Investing. Do not perform new feature development or redesign the website. The owner wants to visually inspect the complete application before deployment.

1. COMPLETE PAGE INVENTORY — inspect all implemented frontend routes, layouts, dashboards and navigation; exact inventory of every implemented page (public storefront, customer account, seller dashboard, admin dashboard, authentication, checkout and payments, legal and support pages, settings, error and empty-state pages); report the actual number of unique pages per category and the total; do not invent pages.

2. CAPTURE ACTUAL SCREENSHOTS — start the existing application locally from the latest main; use Playwright to capture full-page screenshots of every implemented page at Desktop 1920×1080, Tablet 820×1180, Mobile 390×844; use actual EB001–EB010 covers, product information and realistic sandbox data; capture authenticated customer, seller and admin interfaces with isolated test accounts; include all significant tabs, forms, modals and dashboard sections; no AI mockups or substitute illustrations.

3. ORGANIZE under digital-marketplace/screenshots/complete-visual-review/: 01-Storefront, 02-Customer, 03-Seller, 04-Admin, 05-Authentication, 06-Checkout, 07-Legal-Support, 08-Mobile, 09-Tablet, 10-Additional-States; meaningful filenames; record the page URL.

4. DELIVERABLES — AMW_Marketplace_Complete_Visual_Review.pdf (landscape, actual screenshots of every implemented page with names, URLs, short descriptions, large and readable); AMW_Marketplace_All_Screenshots.zip (all original full-resolution screenshots); AMW_Marketplace_Page_Inventory.xlsx (page number, page name, route, user role, purpose, implementation status, screenshot filename); AMW_Marketplace_Visual_Gallery.html (browsable gallery with category filters and desktop/tablet/mobile previews).

5. FINAL VERIFICATION — every implemented frontend route has a screenshot or a documented reason; identify broken pages, incomplete interfaces and placeholder content separately; do not silently exclude incomplete pages; do not publish products, deploy to the VPS or activate live payments.

6. REPOSITORY AUTO-SAVE — save this prompt at digital-marketplace/prompts/COMPLETE_VISUAL_REVIEW.md; save all deliverables in the Investing repository; commit and push; provide direct accessible links to the PDF, ZIP, Excel inventory and HTML gallery; report in Marathi: total implemented pages, pages by category, total screenshots, missing or incomplete pages, download links. The owner must be able to inspect the entire website without installing or running the application.
