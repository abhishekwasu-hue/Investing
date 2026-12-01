# Final security audit (2026-12-01)
Scope: the application in this repository as implemented — code review of every router/service, automated tools, and targeted regression tests that were **executed**. This is an engineering self-audit, **not** an independent penetration test or a certification. Items I could not verify are listed as such.
## Tools run (actual output)
| Tool | Result |
|---|---|
| Bandit 1.x over `backend/app` (39 files) | 0 high, 0 medium, 2 low (an `assert` in the CLI admin-password length check; one deliberate `except: pass`-style log guard) — reviewed, accepted |
| pip-audit on pinned `requirements.txt` | "No known vulnerabilities found" (database state on 2026-12-01) |
| `npm audit` (frontend lockfile) | 0 vulnerabilities |
| detect-secrets + regex scan (rzp_live_/AKIA/private keys) of tracked files **and git history of `main`** | no real secret found; 19 flagged lines are false positives (development DB URL default, test passwords, UI label words such as "password") |
| Trivy image scan + SBOM (HIGH/CRITICAL) | **enforced gate** in CI job `image-security` and locally (`scripts/image_security_gate.sh`): zero fixable HIGH/CRITICAL in api, web, nginx, postgres, redis, clamav images — see docs/CONTAINER_VULNERABILITY_REPORT.md |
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
**Real ClamAV (job `clamav`, GitHub-hosted Linux runner with 15.6 GiB RAM; image `clamav/clamav:1.5`, ClamAV 1.5.5, signature DB 28196 — measured, not estimated):**
| Measurement | Result |
|---|---|
| clamd memory, idle after start (signatures loaded) | **≈955 MiB** (954.8 / 955.7 MiB before / after the scan tests) |
| clamd CPU at idle | ≈2.5 % |
| Scan of a tiny file | 4 ms |
| Scan throughput (random data, one stream) | 10 MB 0.77 s (13 MB/s) · 50 MB 2.45 s (20 MB/s) · 150 MB 7.12 s (21 MB/s) |
| 4 concurrent 20 MB scans | 1.79 s total |
| Exact EICAR test file | detected as infected |
| EICAR inside a ZIP | detected as infected |
| EICAR embedded after a text prefix | **not detected** — ClamAV's EICAR signature is whole-file; this is ClamAV behaviour, not an AMW rule. Real malware signatures are not limited this way, but it shows why only the exact test file is used in tests |
Notes: the first CI attempt exposed that `LogFile /dev/stdout` makes clamd refuse to start in the official image (fixed: no LogFile). The earlier planning figure "≥ 3 GiB" in this repo is the vendor's recommendation; measured idle use is ≈1 GiB, with additional peak memory during signature reload. **Not measured:** peak memory during `freshclam` reload on a small VPS, behaviour on the Hostinger VPS (capacity audit still required), 200 MB+ archives with deep nesting.
## Container security (Trivy) — Phase 9 closure
The Phase 8 statement "five Python findings unresolved, origin unidentified" is **superseded**: the origin was identified (pip's vendored copies of urllib3/msgpack/setuptools; the npm CLI's bundled libraries; Debian packages in the base layers) and removed or patched. Result of fresh `--no-cache` builds and fresh scans: **0 fixable HIGH/CRITICAL in all six images**; HIGH/CRITICAL findings with no upstream fix remain only as Debian system packages in the api and web images (13 and 9 distinct CVEs) and are classified one by one in `docs/CONTAINER_VULNERABILITY_REPORT.md` (exploitability, mitigation, upstream status). SBOMs: `research/sbom/`. The CI gate fails the build when any fix becomes available and is not applied.
## Phase 9 scanner validation (real clamd 1.5.5, signatures 2026-11-29, measured here and in CI)
| Property | Result |
|---|---|
| Exact EICAR / ZIP-wrapped / nested-ZIP / gzip-wrapped EICAR | detected (real clamd) |
| Clean file | accepted (4–9 ms tiny; 5 MB random archive clean) |
| Scanner unavailable | upload stored in quarantine (`pending`), cannot be submitted, approved, published or delivered; proven on the live staging stack (`staging_failclosed.py`) and by unit tests |
| Scan timeout | `clamd_timeout_seconds` is now a **total** budget per scan (previously per socket operation); a stalled scanner returns an error in ≈ the budget (test: 1 s budget → < 2.5 s) → quarantine |
| Signature freshness | version string parsed; with `AMW_REQUIRE_CLEAN_SCAN=true` a database older than 7 days (`AMW_CLAMD_MAX_SIGNATURE_AGE_DAYS`) makes scans fail closed; admin scanner status shows age; real DB was 2 days old |
| Quarantine / publication | infected rejected at upload and audited with the signature name; unscanned/pending files cannot reach submission, publication or download (tests, staging stack) |
| Concurrent uploads | 8 simultaneous admin uploads, mixed clean/infected: each classified correctly, no cross-contamination; real clamd: 4 × 20 MB concurrent scans 1.8–3.2 s |
| Archive limits | clamd limits (MaxRecursion 17, MaxFiles 10,000, AlertExceedsMax) work: nesting depth 17+ and 10,500 entries are flagged by clamd itself |
| **Decompression bombs — gap found and closed** | real clamd returned **"clean"** for a zip that expands to 300 MB and took ≈ 25 s for a 1 GiB bomb: an oversized single member is *skipped, not flagged*. That is a fail-open for a file the scanner never inspected. Fix: `scanner.archive_policy()` runs before every scan and rejects ZIP-based files with a member > 200 MB, total > 400 MB, > 5,000 entries, nesting > 3, ratio > 200:1 (members > 20 MB), or whose real content disagrees with the header sizes/CRC. The same bomb is now rejected in 0.00 s without touching clamd. Seller bulk-upload ZIPs got a manifest cap (1 MiB) and per-member size checks before reading |
| Not covered | password-protected archives are rejected by the policy ("encrypted") only when ZIP-encrypted; RAR/7z/tar bombs are limited to clamd's own limits; polymorphic/zero-day malware (signatures only) |
### Resource-efficient ClamAV (measured, official image, 4 vCPU sandbox; read the caveat)
| Configuration | Idle RSS | Peak during `RELOAD` of the bundled signatures | Under a 1.4 GB memory cap |
|---|---|---|---|
| default (`ConcurrentDatabaseReload yes`) | 1.06 GiB | **2.0 GiB** | **OOM-killed** during reload |
| `ConcurrentDatabaseReload no` (now in `deploy/clamav/clamd.conf`) | 1.06 GiB | 1.06 GiB | survives (also 1.25 GB and 1.1 GB caps) |
Cost of `no`: clamd stops answering for ≈ 14 s while it reloads; scans wait inside AMW's 120 s budget.
**Caveat found by CI (my first limit was wrong):** the sandbox measurements above ran offline (no signature download). In the real stack `freshclam` downloads new signatures and **loads them once more to test them**, which needs additional memory: with a 1.5 GiB (1,610,612,736 B) container limit the update failed with "Database test FAILED" in CI. The compose limit is therefore 3 GiB (the vendor minimum), steady use is ≈ 1.01 GiB (1,086,132,224 B) and the **measured peak over the first start including the signature download, test and load was 1.55 GiB (1,666,244,608 B)** (CI step "ClamAV memory over the first start", cgroup `memory.peak`, GitHub runner). 3 GiB is conservative; it can be lowered toward 2 GiB after more update cycles have been observed. `ConcurrentDatabaseReload no` and the caps above apply to clamd only, not to the update test. The shared VPS was **not** assumed to have this memory: `scripts/vps_readonly_assessment.sh` checks for ≈ 2.2 GiB (ClamAV's 1.55 GiB update peak plus the rest of the stack). Alternatives if RAM is short: a separate small scanner host (`AMW_CLAMD_HOST=<ip>`; clamd has no authentication, so use a private network/VPN), or accept that mandatory scanning cannot be satisfied (uploads stay quarantined — fail closed). `TestDatabases no` would save the extra memory but removes the integrity test of downloaded signatures; it was not adopted. On-demand `clamscan` per file was not adopted (loads the full database every time).
## Other defects found in Phase 9 by running the real containers
(1) nginx limited **every** `/api/auth/*` call to 10/min per IP, including `/api/auth/me` (called on each page view): visitors were signed out with 503 — fixed, credential endpoints still return 429 after 10 attempts. (2) staging/production compose files contained **no scanner**, so mandatory scanning could not be satisfied — ClamAV service added with limits and healthcheck. (3) `.dockerignore` missing: the whole working tree entered build contexts — added.
## Residual risks and limits (honest list)
- No independent penetration test; no dynamic scanner run. Recommend one before public launch.
- Sessions are bearer/JWT with 60-minute lifetime and no refresh rotation; there is no device/session list UI.
- Rate limits use client IP: behind the host proxy the real IP depends on `X-Forwarded-For` handling (`--proxy-headers`) — verify on staging.
- Email verification is not enforced for purchase (only displayed); password complexity is length-based (10+).
- ClamAV detects known malware only; PDFs/Office files can still carry exploits unknown to signatures; downloads come from the buyer's own browser.
- Download links are bearer-style within their short lifetime (signed, user-bound, expiring) — a leaked link works for up to 5 minutes.
- Audit/download logs have no automatic retention/deletion job yet.
- Admin MFA is TOTP only; no hardware key support or recovery-code workflow.
