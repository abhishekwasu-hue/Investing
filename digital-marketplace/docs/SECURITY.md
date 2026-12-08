# Security (implemented vs not)
| Control | Status |
|---|---|
| Passwords | argon2id; min 10 chars |
| Sessions | JWT in HttpOnly SameSite=Lax cookie (+Secure in prod) or Bearer; `token_version` revokes all sessions on logout/role change; CSRF double-submit header enforced for cookie auth (tested) |
| RBAC | role→permission tables; privileged roles require MFA claim; MFA = TOTP RFC 6238 (tested) |
| IDOR / isolation | seller queries always filtered by own shop_id, foreign ids return 404; entitlements checked against owner (tested) |
| Downloads | private storage, signed expiring tokens, per-entitlement limit, revocation on refund, scan gate (tested) |
| Uploads | extension allow-list, magic-byte check, size cap, filename sanitising, server-generated keys (path traversal), EICAR signature rejection (tested). **No real AV unless ClamAV (`AMW_CLAMD_HOST`) is configured**; files are stored as `unscanned` and `AMW_REQUIRE_CLEAN_SCAN=true` blocks delivery of them |
| Webhooks | HMAC-SHA256 signature, unique event id, amount/currency match (tested) |
| SQLi | SQLAlchemy parameterised queries only |
| XSS | React escaping; CSP; nosniff/frame-deny headers; the only `dangerouslySetInnerHTML` is product JSON-LD with `<` escaped to \u003c (tested) |
| Rate limiting | in-process sliding window on login/register/checkout/support (use Redis for multi-worker prod: **not done**) |
| Audit | audit_logs on auth, moderation, refunds, settlements, imports, role changes |
| Backups | `scripts/backup.sh` / `restore.sh` with checksums; roundtrip tested |
| Not implemented | license-key activation API (per-machine limits), CAPTCHA, SAST, independent penetration test. (Implemented since this table was written: password reset, e-mail verification, per-order PDF watermark, licence-key verification, Redis-shared rate limiting when `AMW_REDIS_URL` is set, dependency audits and a container vulnerability gate; see FINAL_SECURITY_AUDIT.md.) |
Piracy cannot be fully prevented; controls above only limit casual sharing.
