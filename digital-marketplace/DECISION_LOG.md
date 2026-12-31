# Decision log
| Date | Decision | Rationale |
|---|---|---|
| 2026-12-01 | Modular monolith: FastAPI + SQLAlchemy 2 + PostgreSQL 16; Next.js 16 | Per master prompt; versions checked via npm/pip registries |
| 2026-12-01 | Money as integer minor units; banker's rounding for commission | No floats in finance |
| 2026-12-01 | No default commission; seller checkout blocked until owner-level approval | "Do not activate unapproved commercial terms" |
| 2026-12-01 | JWT in HttpOnly cookie + double-submit CSRF; Bearer also accepted | CSRF-safe cookies; API clients |
| 2026-12-01 | Factory new versions of published products are staged until promoted | Don't ship unreviewed content to live buyers |
| 2026-12-01 | Local-disk storage default, S3Storage implemented but untested | No paid infra without approval |
| 2026-12-01 | Redis-backed rate limit with local fallback | Multi-worker safety without failing open |
| 2026-12-01 | Plain Tailwind components instead of shadcn/ui | Avoid generator/tooling dependency; same accessibility checks via Playwright |
| 2026-12-01 | CI installs postgresql-client-16 | Runner pg_dump 17 emitted `transaction_timeout`, rejected by PG16 restore (found by real CI failure) |
| 2026-12-01 | UI i18n via local dictionary + cookie, not next-intl | 3 languages, ~60 strings; avoids routing changes; product content translations kept in DB |
| 2026-12-01 | LLM cost from env-configured per-Mtok prices; default model claude-sonnet-5-5 | No hard-coded prices; budget cap default $5/day |
| 2026-12-01 | FTS: GIN index on to_tsvector(simple) + prefix tsquery; price sort in SQL | Measured 4x speed-up at 5k products |
| 2026-12-01 | Password reset token = itsdangerous signed {user, hash fragment}, 1 h TTL | Single-use without a token table; changes invalidate; no enumeration |
| 2026-12-01 | Watermark via reportlab overlay + pypdf merge at download time | Per-buyer traceability; not DRM |
| 2026-12-01 | Pin all backend requirements to the tested versions (celery dropped from requirements: unused) | CI pulled pypdf 7.x which removed an API we used; unpinned deps caused a real CI failure |
| 2026-12-01 | Dashboards (/admin, /seller) forced to English; no language switcher there | Owner instruction: global project, dashboards English only |
| 2026-12-01 | Owner: keep hi/mr, allow more languages later → i18n registry with per-key English fallback and RTL dir | Adding a language = one registry entry + dictionary |
| 2026-12-01 | Added global UI languages es, fr, de, pt, ar(RTL), zh, ja (storefront only) | Owner: "add global languages"; chosen as widest-reach set beyond hi/mr; more can be added via registry |
| 2026-12-01 | Factory books imported with approval_status `pending_owner_approval` + publication blockers | Real builds are QA-checked but not owner-approved; the importer must not assert approval or copyright |
| 2026-12-01 | Set (bundle) is the only sale unit; single books carry no price | Owner decision: set ₹499 (list ₹2,000), no per-book/USD price |
| 2026-12-01 | Internal workflow attributes hidden from public API | Audit finding: blockers leaked on product page |
| 2026-12-01 | Local/CI S3 = adobe/s3mock; boto3 `when_required` checksums | MinIO public images withdrawn; new boto3 checksum defaults break S3-compatible stores |

## Phase 8
- Unscanned files are never deliverable in hardened production (clean-scan required) unless explicitly acknowledged.
- Features without owner approval are locked in the business-config registry and cannot be enabled from the dashboard.
- Factory branch inspected but not merged (owner decision).
- Guest checkout not built (owner decision, QUESTIONS 27).

## Phase 9
- Fixed Trivy findings by removing the tools that vendor vulnerable libraries (pip, npm) rather than pinning around them; no ignore file.
- Third-party images are rebuilt as thin derivatives (`apk upgrade`); PostgreSQL moved to the Alpine variant (full test suite passes) and runs as the `postgres` user so the vulnerable `gosu` helper can be deleted.
- Mandatory scanning stays on (`AMW_REQUIRE_CLEAN_SCAN=true`); the stack carries its own ClamAV with `ConcurrentDatabaseReload no` (measured: avoids a 2 GiB reload peak).
- Decompression-bomb protection is enforced by the application before the scanner because real clamd returned "clean" for an oversized member.
- Factory branch: inspected and reported only; not merged.

## 2026-12-10
- Northbound Technologies Private Limited owns/operates the Marketplace; it is NOT named as publisher/imprint of any book (books: author only). Bank (current account) details to follow from the owner.

## 2026-12-31
- Buyers receive `live_version`, not `current_version`: a seller's update must not reach buyers before review, and must not take the product away from existing buyers.
- One upload at a time per API process by default: scanning is memory-heavy on a small VPS; waiting is better than failing.
- The API trusts forwarded addresses from any peer because only the internal nginx can reach it; nginx accepts the header from private addresses only.
