# Final security audit (2026-12-01)
Scope: the application in this repository as implemented — code review of every router/service, automated tools, and targeted regression tests that were **executed**. This is an engineering self-audit, **not** an independent penetration test or a certification. Items I could not verify are listed as such.
## Tools run (actual output)
| Tool | Result |
|---|---|
| Bandit 1.x over `backend/app` (39 files) | 0 high, 0 medium, 2 low (an `assert` in the CLI admin-password length check; one deliberate `except: pass`-style log guard) — reviewed, accepted |
| pip-audit on pinned `requirements.txt` | "No known vulnerabilities found" (database state on 2026-12-01) |
| `npm audit` (frontend lockfile) | 0 vulnerabilities |
| detect-secrets + regex scan (rzp_live_/AKIA/private keys) of tracked files **and git history of `main`** | no real secret found; 19 flagged lines are false positives (development DB URL default, test passwords, UI label words such as "password") |
| Trivy image scan (HIGH/CRITICAL, fixable only) | runs in CI job `containers` (informational, logs in the Actions run) — see "Container security" below for what it reported |
| ClamAV real-daemon tests | CI job `clamav` (see "Malware scanning") |
Not run: dynamic scanners (OWASP ZAP/Burp), fuzzing, SAST beyond Bandit, third-party pentest.
## Findings fixed in this phase (verified by tests)
| # | Finding | Severity | Fix | Regression test |
|---|---|---|---|---|
| 1 | A production process could start with the **default development secret key**, default DB password, insecure cookies or the sandbox payment provider | High (config) | `Settings.validate_for_runtime()` aborts start-up in production/staging; production also requires clean-scan mode or an explicit acknowledgement | `test_hardened_environments_refuse_insecure_defaults` |
| 2 | No per-account brute-force protection (limits were per IP only; distributed guessing possible) | Medium | account lockout after N failures in M minutes (default 10 / 15 min), checked before the password; other accounts unaffected | `test_account_lockout_blocks_even_the_correct_password…` |
| 3 | Validation errors echoed submitted values (a short password was returned in the 422 body) | Low | handler returns only field path/message/type | `test_validation_errors_never_echo_submitted_secrets` |
| 4 | API responses were cacheable by default | Low | `Cache-Control: no-store` on every `/api/*` response without its own policy | `test_api_responses_are_not_cacheable…` |
| 5 | Uploaded files were never scanned by a real engine (only an EICAR string) | High (malware) | quarantine workflow with ClamAV (below) | `test_malware_scan.py`, CI `clamav` job |
| 6 | Missing storage object returned HTTP 500 and burnt the buyer's download quota | Medium | 503 + audit + quota untouched | `test_missing_storage_object…` |
| 7 | Backups were world-readable and unencrypted | Medium | `umask 077`, directory 0700, optional AES-256 (`BACKUP_PASSPHRASE_FILE`), restore refuses without the passphrase | CI `staging-package` encrypted backup/restore step |
| 8 | Containers kept default privileges | Low | `no-new-privileges` on all services, `cap_drop: ALL` for api and web (non-root users) in production/staging compose | CI jobs start these stacks |
| 9 | Unpinned dependency broke a build | Low | all backend requirements pinned | earlier CI |
| 10 | Password reset/verification mail pathways | — | single-use signed tokens, constant response (no account enumeration), reset revokes sessions, verification tokens bound to the email address | `test_password_reset_flow…`, `test_registration_sends_verification…` |
## Coverage by requested area
| Area | Evidence | Result |
|---|---|---|
| Authentication/authorization | role→permission tables; privileged roles need MFA; `test_every_admin_and_seller_route_rejects_anonymous_and_unprivileged_callers` walks **every** `/api/admin`, `/api/seller` and factory route from the OpenAPI schema (anonymous → 401/403, customer → 403; > 60 operations) | pass |
| Privilege escalation | role not mass-assignable; staff cannot be sellers; role change revokes sessions; only owner role can approve commercial terms, clear publication blockers, release quarantined files | pass |
| Customer/seller isolation | seller queries scoped by shop id with identical 404 for foreign ids; seller orders/tickets/analytics contain no buyer PII (`test_seller_cannot_read_buyer_pii…`); entitlement/download/order IDOR tests | pass |
| API security | CORS allow-list with credentials, security headers, rate limits (Redis-shared), request size caps, OpenAPI/docs disabled in hardened envs | pass |
| IDOR/XSS/CSRF/SQLi | IDOR tests above; React escaping + CSP + JSON-LD escaping; double-submit CSRF for cookie sessions (Bearer is CSRF-immune); parameterised SQLAlchemy with injection-string tests | pass (static + targeted) |
| Brute force | per-IP limits + per-account lockout | pass |
| Session expiry | JWT expiry tested (expired/forged/`alg=none` tokens rejected); logout/role change/password change bump `token_version` | pass; no refresh tokens (60-min sessions) |
| Password reset | single-use, 1 h, no enumeration, revokes sessions, MFA still enforced after reset | pass |
| Webhook replay | unique (provider, event id), HMAC verification, amount/currency cross-check, tampered/duplicate/forged cases; staging smoke + Razorpay script test | pass (mock/sandbox) |
| Unauthorised publication/financial operations | publication needs approved state + cleared blockers + clean scans + `product.publish`; refunds need `order.refund`; settlements `finance.settle` (sandbox only); commission/plans/blockers/release need owner role | pass |
| Malicious uploads | extension allow-list, magic bytes, size cap, filename sanitising, server-generated keys, antivirus quarantine, rejection of infected files at upload, images re-served with `nosniff` | pass with ClamAV (see below) |
| Download token manipulation | signed, expiring, user-bound tokens; tampered/garbage tokens → 403; links die on refund; limits per file | pass |
| Secret leakage | scans above; settings never returned by APIs; validation errors sanitised; Razorpay script never prints secrets (tested) | pass |
| Dependency vulnerabilities | pip-audit/npm audit clean | pass |
| Container security | non-root app/web users, `no-new-privileges`, dropped capabilities, loopback-only published port, no DB/Redis ports published | Trivy output below |
| Backup security | owner-only files, optional encryption, checksum manifests, restore refuses live overwrite and encrypted restore without passphrase | pass (CI) |
| PII exposure | email logs store masked addresses; public endpoints tested for leaks; support/complaint data only in staff views; download logs keep IP (retention to be set by counsel) | pass; retention policy open |
## Malware scanning (ClamAV)
Sources: `research/CLAMAV_VERIFICATION.md` (official docs; V/S/U marks). Design: upload → scan before storage (INSTREAM) → **clean** stored/deliverable; **infected** rejected, never stored, audit-logged; **scanner error/limit/timeout** → file stored in **quarantine** (`pending`), not deliverable and blocks submission/publication when clean scans are required; `unscanned` only when no scanner exists (never allowed in production). Admin → System shows scanner reachability/version (signature DB), the quarantine list, rescan, owner-only manual release with mandatory reason (never for infected) and purge of infected files; every scan is an audit-log entry; `python -m app.cli scan-pending` re-scans after outages or signature updates. Signature updates are performed by the official container's freshclam (daily by default; rate-limits per official docs — use a persistent signature volume, never many fresh containers). Covers/previews/shop images are scanned too.
**Resource requirement (official docs):** minimum 3 GiB RAM, 4 GiB preferred; signature load ≈ 1.2 GiB and a reload peaks ≈ 2.4 GiB. The CI `clamav` job measures start-up time, memory and scan speed on a 7 GB runner — the measured values are recorded below after the first green run. **Do not enable ClamAV on the shared VPS unless the host has this memory free** (audit `free -m` first, PRODUCTION_DEPLOYMENT.md §0); alternatives: a separate small VM/container host for clamd, or a managed scanning service (not researched).
ClamAV real-daemon measurements: pending the first run of CI job `clamav` (not measured on this sandbox host; no figures claimed).
## Container security (Trivy)
Trivy image scan: pending the first run of CI job `containers` (no results claimed).
## Residual risks and limits (honest list)
- No independent penetration test; no dynamic scanner run. Recommend one before public launch.
- Sessions are bearer/JWT with 60-minute lifetime and no refresh rotation; there is no device/session list UI.
- Rate limits use client IP: behind the host proxy the real IP depends on `X-Forwarded-For` handling (`--proxy-headers`) — verify on staging.
- Email verification is not enforced for purchase (only displayed); password complexity is length-based (10+).
- ClamAV detects known malware only; PDFs/Office files can still carry exploits unknown to signatures; downloads come from the buyer's own browser.
- Download links are bearer-style within their short lifetime (signed, user-bound, expiring) — a leaked link works for up to 5 minutes.
- Audit/download logs have no automatic retention/deletion job yet.
- Admin MFA is TOTP only; no hardware key support or recovery-code workflow.
