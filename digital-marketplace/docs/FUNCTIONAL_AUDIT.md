# Functional audit against the Master Implementation Prompt (2026-12-01)
Method: each requirement checked in code and/or exercised in a browser or API test. "Tests pass" was not treated as proof — items are classified by what a user can actually do.
Legend: **FULL** implemented and exercised · **PARTIAL** works but a stated part is missing · **MISSING** not built · **EXT** blocked by something outside the code (credentials, legal, owner, service) · **DEFER** deferred by owner decision.

## Defects found and fixed during this audit
| # | Finding | Fix | Evidence |
|---|---|---|---|
| 1 | Public product page rendered internal workflow data ("Publication Blockers" row) | Internal attributes stripped from public API (`INTERNAL_ATTRS`); staff API keeps them | `test_public_product_page_hides_workflow_data…`, audit e2e |
| 2 | Low-contrast text (`text-ink/50–70`) failed WCAG AA on home | Contrast raised sitewide | axe-core in `launch_audit.spec.ts` (home, category, search, product, cart, library, account, order, help, admin ×4, seller) — 0 critical/serious violations |
| 3 | `aria-label` on a role-less `div` (axe: aria-prohibited-attr) | `role="group"` | axe |
| 4 | No customer account page (folder was empty), no order/invoice page, no category pages, no seller shop page | `/account`, `/orders/[n]`, `/category/[slug]`, `/shop/[slug]` | audit e2e |
| 5 | Bundle in library showed a title with no files and no explanation | Explanatory line | screenshot `07-library` |
| 6 | Help form labels lowercase/CSS-capitalised (poor accessible names) | Real label text | audit e2e |
| 7 | Bundles could not be submitted without their own file | Bundle readiness = has items | `test_pending_books_cannot_be_published…` |
| 8 | Razorpay: no browser flow, `order.paid` event unhandled | Checkout.js flow + signature-verified confirm endpoint + event mapping | 5 Razorpay tests (API mocked) |
| 9 | Admin had no UI for coupons, customer tickets, copyright complaints, system health | New Coupons / Support / System tabs | audit e2e |
| 10 | CI container build failed: MinIO public images withdrawn (Docker Hub 404, quay 401) | Replaced by `adobe/s3mock` for local/CI | workflow history |
| 11 | CI: pg_dump/server major mismatch; unpinned pypdf 7 | PG16 client; pinned requirements | earlier CI failures |

## Requirement matrix
| § | Requirement | Status | Notes |
|---|---|---|---|
| 2 | Preserve projects, reuse code, commit milestones | FULL | 4 PRs merged; open PR #5. Factory outputs live on another session's branch (`ccr-0b0b0dcc-uue4vt`), **not merged to main** — read-only use |
| 3 | Research with sources | PARTIAL | Razorpay verified (US-region pages mostly); competitor fees partly; Indian legal items are questions only |
| 4 | Stack | PARTIAL | Next.js/TS ✔ Tailwind ✔ FastAPI ✔ PG16 ✔ SQLAlchemy ✔ Alembic ✔ Redis ✔ (rate limits) S3 code ✔ Docker/Nginx ✔ Actions ✔ pytest/Vitest/Playwright ✔. **Not used:** shadcn/ui (plain Tailwind), Celery (jobs synchronous) |
| 5 | Category engine (25 families, hierarchical, admin-managed) | PARTIAL | 25 seeded; create via UI incl. parent/formats/names; **editing existing categories and attribute definitions: API only** |
| 6 | Storefront | PARTIAL | FULL: home, category, search/filters/sort, trending & best sellers (real orders only), new, featured, creators, bundles, free samples filter, wishlist, cart, checkout, register/login/reset, account, history, library, downloads, reviews, shop page, help, legal drafts, 10 languages. PARTIAL: "regional language collections" = language filter + categories (no curated collections) |
| 7 | Product detail | FULL | gallery/cover, PDF sample, formats & sizes, pages, language, version, seller, licences, discount, per-currency/country price, verified reviews, related, bundle contents, usage text. Software compatibility via category attributes |
| 8 | Seller dashboard | PARTIAL | FULL: register, shop, logo/banner, KYC reference submit, products create/upload/submit, bulk ZIP, orders, analytics, reviews reply, download analytics. PARTIAL (API only, no UI): product edit, version upload (UI fixed to 1.0), regional prices, campaigns, coupons, settlements history, tickets, notifications. MISSING: seller-created bundles, seller profile editing. EXT: payment-provider onboarding (needs Route/legal) |
| 9 | Admin dashboard | PARTIAL | FULL: overview from ledger, moderation/publish, sellers, categories(create), commission(owner gate), homepage CMS, products create+upload, orders+refund, coupons, support+complaints, system health, audit, reconciliation. PARTIAL: customer/role management (list in System tab; role change API only), AI jobs (count only; API), payments mgmt. MISSING: fraud review rules; tax configuration (EXT legal) |
| 10 | Factory integration | FULL | Contract v1 + real-layout adapter; 10 real books imported as drafts (see FACTORY_INTEGRATION_REPORT.md) |
| 11 | Payments/orders | PARTIAL | Sandbox FULL (success, failure, duplicate/replayed/tampered webhooks, refunds, invoices (unreviewed), ledger, reconciliation). Razorpay: code complete, **tested with mocks only**. EXT: credentials; provider-side settlement reconciliation |
| 12 | Delivery & security | PARTIAL | FULL: private storage, entitlements, signed expiring links, limits, checksums, file validation, size caps, PDF sample, watermark, licence keys, rate limiting (Redis), RBAC, MFA, CSRF, audit, backups. PARTIAL: malware scanning (ClamAV hook, **no AV running** → files `unscanned`), secret management (env only) |
| 13 | AI module | PARTIAL | Deterministic helpers + LLM adapters (mock-tested) + approval gate + budget. MISSING: semantic discovery, support assistant, sales analysis. DEFER/EXT: paid provider off |
| 14 | Business model engine | PARTIAL | Direct sales, commission rules, bundles, campaigns, coupons, licence tiers FULL. Affiliates, subscription plans: built but **disabled** (DEFER). Featured-listing charges: MISSING by design (DEFER) |
| 15 | Global/regional | FULL | en/hi/mr/es/fr/de/pt/ar(RTL)/zh/ja storefront (machine-drafted, unreviewed), INR/USD, country prices, localized numbers; dashboards English-only by owner decision; hreflang not done |
| 16 | Legal gates | EXT | Gates implemented as flags/approvals; legal pages are drafts; GST/TCS/TDS, PA rules, DPDP unresolved |
| 17 | Database | FULL | 41 tables, 5 migrations verified up/down/up; `customers` modelled as role on `users` (design choice) |
| 19 | Acceptance tests | FULL | see TEST_REPORT.md |
| 20 | Deployment | PARTIAL | Images built + stack smoke-tested green in CI; VPS not audited or touched (reserved approval) |
| 21 | Documentation | FULL | all 17 listed files exist; this audit + 4 launch docs added |

## What this means for selling company-owned products
Core path (discover → cart → checkout → pay → library → download, refunds, invoices, audit, ledger) is complete and tested in sandbox. **Not ready for public sale until:** Razorpay test run with real test keys and then live approval; owner authorisation to publish; clearing publication blockers on the set; legal pages and tax/invoice format reviewed; antivirus configured; hosting chosen. See LAUNCH_CHECKLIST.md.

## Phase 7 delta (2026-12-01)
| Finding / change | Evidence |
|---|---|
| Download limit counted per purchase → multi-file books (EB001: 7 files) could not be fully downloaded. Now per file | `test_real_books.py` |
| Home showed the same set three times and empty hero space; bundle cards showed a text placeholder | Hero with real covers, de-duplicated sections, 6-cover collage on cards (screenshots `*-01-home`, `*-04-product`) |
| Storefront strings still English on product/auth pages | 21 keys × 10 languages; dashboards remain English-only (e2e) |
| Tablet width never tested | `tablet` Playwright project (820×1180) incl. axe + no horizontal overflow |
| Version row showed "—" for sets | hidden when empty |
Classification changes: §20 Deployment → PARTIAL→**FULL as a package** (built + CI-exercised) but deployment itself remains EXT (owner approval).
