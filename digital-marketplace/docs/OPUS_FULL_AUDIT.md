# Full marketplace audit and fixes — 2026-12-31
Scope: every backend module and router, all migrations, every storefront / seller / admin screen, deployment files and nginx, dependencies.
Method: read the code, write a probe for each suspected defect, keep only what the probe confirmed, fix it, run the same probe again. 30 of 33 probes failed before the fixes; all pass now and are permanent tests (`backend/tests/test_opus_audit.py`, `frontend/e2e/audit_ui.spec.ts`).
This is an AI engineering audit. It is not a penetration test, a legal or tax opinion, or a declaration of production readiness.

## 1. Fixed — critical
| # | Defect (evidence before) | Fix |
|---|---|---|
| C1 | Behind nginx every visitor had one IP address (172.17.0.2). Ten wrong logins by customer A gave customer B "too many attempts" (429) on the first try; audit logs held the wrong IP | nginx takes the address from the host proxy, private peers only; uvicorn trusts nginx. After: B gets a normal answer, both real IPs recorded |
| C2 | A file upload blocked the whole API while it was scanned: health check took 5.25 s during a 6 s scan | Uploads run off the event loop, one at a time by default (`AMW_MAX_CONCURRENT_UPLOADS`), 503 after a 30 s wait. After: 0.03 s |
| C3 | A seller could replace the file or cover of a live product without review; buyers received the unreviewed file | New `live_version` (migration 0007): buyers keep the approved version until the new one is approved and published; a version already delivered cannot be replaced |
| C4 | Products of a suspended seller stayed on sale | Hidden and not purchasable at once; existing buyers keep their downloads |

## 2. Fixed — money
| Defect | Fix |
|---|---|
| Several partial refunds left a 1-unit residue in commission | Commission reversal is cumulative and ends at exactly zero |
| Settlement could pay a seller for an order refunded inside the hold period | Refunds always count; settlement runs are serialised per shop |
| Paying an order also emptied products added to the cart afterwards | Only the ordered products leave the cart |
| Cart showed the list price although a campaign price was charged (₹499.00 against ₹249.50) | Cart shows the campaign price |
| A coupon could be used more often than its limit | Row lock and a 30-minute hold for other customers' pending orders |
| Retrying checkout lost the payment details | The same details are returned |
| Payment-provider outage during checkout/refund gave a crash; a retried refund had no idempotency key | 503, nothing recorded, the retry uses the same Razorpay idempotency key |
| The webhook secret of the sandbox was a known default | Derived private value outside development |

## 3. Fixed — security and control
- Wrong one-time codes now count towards the lockout; a password reset clears the lockout; response time no longer reveals whether an account exists.
- An ordinary product edit could remove publication blockers; a set could be published although titles inside it were blocked. Both refused now.
- The generic settings route could change locked business settings. Refused now.
- Refunded buyers can no longer review. An administrator cannot change their own role or suspend their own account.
- About fifteen inputs that crashed the API (HTTP 500) now get a clear 4xx answer.
- New for staff: suspend/restore an account, hide/show a review with a recorded reason, ledger entry list, command `reset-mfa`.

## 4. Fixed — screens
Before/after: `screenshots/opus-audit/before-after.png`; all sizes in `screenshots/opus-audit/`.
- Helpful 404 and error pages; an API outage no longer looks like "product not found" to customers and search engines.
- After sign-in or registration the visitor returns to the product (addresses outside the site are refused).
- Search shows every result (before: only the first 24); the sitemap lists all products, categories and legal pages.
- Cart marks products no longer on sale; a double click cannot start two checkouts; currencies come from the admin setting.
- Copyright complaint form in the Help centre (the API existed without a form).
- Seller: real identity form, correction after rejection, version number at upload. Admin: ledger table, built-in homepage wording visible, seller identity details, reject, unfeature; cancelling a prompt changes nothing.

## 5. Test results
| Suite | Result |
|---|---|
| Backend, PostgreSQL 16, real EB001–EB010 files | 177 passed, 10 skipped (need real ClamAV / S3 / SMTP) |
| Migration 0001→0007, down, up, `alembic check` | clean |
| Frontend unit / type check / build | 9 passed / clean / clean |
| Browser: desktop, tablet, phone (57 runs incl. accessibility and overflow checks) | All pass. In the first parallel run 6 failed: 3 from a duplicate button name (fixed), 3 because the parallel runs shared one database; all 6 pass when run one after another |
| npm audit / pip-audit | 0 / 1 (below) |

## 6. Open — known and accepted for now
- Pillow 13.0.0, CVE-2026-137940: crash in `ImageMath` with a crafted TIFF; no fixed release exists. Pillow comes with reportlab; neither our code nor reportlab uses `ImageMath`. Update when a release appears.
- A one-time code can be used twice inside its short validity. Registration says when an e-mail already exists (rate limited).
- One customer with two parallel orders can exceed a coupon limit, or pay twice for the same product (refund needed).
- E-mails lost in a crash are not sent again. Webhook payloads and logs have no automatic deletion.
- Refunds or disputes made in the Razorpay dashboard are not synchronised: make refunds in our admin.
- Archived products cannot be restored from the UI; staff cannot open product files in the admin; privacy export/deletion is manual.

## 7. Owner decisions
- Platform coupons currently reduce the seller's share too. Keep, or should the platform bear them?
- A seller may review a product of their own shop that they bought. Allow?
- Retention periods for logs and personal data.
- Unchanged items: `docs/OWNER_CONFIGURATION_CHECKLIST.md`, `docs/COMPANY_DETAILS.md` (address, GSTIN, support contacts, grievance officer, Razorpay, domain, staging approval, key rotation, EPUBCheck). Razorpay is still mock-tested only. EB001–EB010 remain unpublished drafts.
