# AI Digital Product Factory → Marketplace import contract (v1)
Implemented in `backend/app/services/factory.py`; tested in `backend/tests/test_factory.py`. The factory repo currently holds research only (no exported product), so this contract is **proposed by the marketplace** and has not yet been exercised by a real factory export — only by a labelled synthetic fixture.
## Package
A folder (CLI: `python -m app.cli import-factory <dir>`, reading `<dir>/manifest.json`) or an HTTP multipart upload (`POST /api/v1/factory/imports`, field `manifest` + files; auth: staff with `factory.import` or header `X-Factory-Token` = `AMW_FACTORY_SERVICE_TOKEN`).
```json
{ "schema_version": "1", "factory_product_id": "EB001", "version": "1.0.0",
  "title": "…", "author": "…", "description": "…", "category_slug": "ebooks", "language": "en", "keywords": ["…"],
  "cover": "cover.png", "previews": ["p1.png"], "files": ["book.pdf", "book.epub"], "changelog": "…",
  "qa_report": { "passed": true, "checks": ["…"] },
  "declarations": { "copyright_original": true, "ai_assisted": true, "ai_disclosure": "…" },
  "proposed_prices": { "INR": 49900, "USD": 599 }, "approval_status": "approved" }
```
Prices are integer minor units (paise/cents). Required: all fields except cover/previews/keywords/changelog/proposed_prices.
## Rules
1. Rejected (HTTP 422, logged in `factory_imports` + audit log) unless `approval_status=="approved"`, `qa_report.passed==true`, `declarations.copyright_original==true`, `declarations.ai_assisted` stated, and `category_slug` exists.
2. Success creates a **draft** only. Publication always needs marketplace moderation → approve → explicit publish.
3. Idempotent: same `(factory_product_id, version)` + identical manifest → `duplicate` (no new rows); same version with different content → 422 (bump the version).
4. New version of an existing product: title, author and prices are never overwritten. If the product is published, the new version is **staged**; buyers keep the approved version until an admin calls `POST /api/v1/factory/products/{id}/versions/{v}/promote`.
5. Files pass the same validation as manual uploads (extension allow-list, magic bytes, size, scan status). Directory imports reject paths outside the export directory.

## Amendment (2026-12-01): `approval_status: "pending_owner_approval"`
Real factory builds are QA-checked but not owner-approved. The importer now accepts `pending_owner_approval` (with `qa_report.automated_checks_passed: true`): it creates a draft whose `attributes.publication_blockers` lists what is outstanding (always "factory approval pending owner", plus "copyright declaration pending owner" when `copyright_original` is not true and "licence terms declaration pending owner" when `licence_declared` is not true, plus any `publication_blockers` in the manifest). Publication is refused (HTTP 409 `publication_blocked`) until the owner role (`settings.manage`) clears each blocker via `POST /api/admin/products/{id}/blockers/clear` (audited). `approval_status: "approved"` keeps the strict rules above. The adapter for the real folder layout (`services/factory_adapter.py`) verifies `RELEASE_MANIFEST.sha256` before importing.
