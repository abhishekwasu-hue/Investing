# Private staging deployment (configuration ready; NOT deployed)
A production-like stack for owner review with **sandbox payments**, access restriction, no search-engine indexing, its own database and storage, health monitoring, backup/restore and rollback. Nothing has been run on the Hostinger VPS; deploying needs explicit owner approval. The same compose file, scripts and checks run on a clean GitHub runner in CI job `staging-package`.
## What is different from production
| Aspect | Staging | Production |
|---|---|---|
| Compose project / files | `amw-staging` · `deploy/docker-compose.staging.yml` · `.env.staging` | `amw-marketplace` · `docker-compose.prod.yml` · `.env.production` |
| `AMW_ENV` | `staging` (hardened: secrets required, secure cookies, no API docs) | `production` (also forbids the sandbox provider, requires clean-scan mode) |
| Payments | `sandbox` provider (no real money) or Razorpay **test** keys | Razorpay live only after owner approval |
| Access | HTTP basic auth on the internal nginx for every path except `/healthz` (+ optionally on the host proxy) | public |
| Indexing | `X-Robots-Tag: noindex, nofollow, noarchive` header, `<meta name=robots noindex>`, `robots.txt` = `Disallow: /`, empty sitemap | indexable |
| Data | own PostgreSQL volume, own private-file volume, own Redis — nothing shared with production or other apps | — |
| Loopback port | 18081 | 18080 |
| Mail | none unless you configure a *test* mailbox; logged as `not_configured` | real SMTP |
| Malware scanning | ClamAV service in the stack (`AMW_REQUIRE_CLEAN_SCAN=true`, fail closed); ~1.06 GiB RAM steady, ~2+ GiB while updating signatures, container limit 3 GiB | same |
| Images | api/web multi-stage runtime images (no pip/npm), nginx/postgres(Alpine, runs as `postgres`)/redis/clamav thin patched images — all pass the vulnerability gate | same |
| Safety rails | secrets must be unique per environment (`openssl rand -hex 32`) | same |
## Steps (after owner approval; read-only audit first — PRODUCTION_DEPLOYMENT.md §0)
1. DNS `staging.shop.<domain>` → VPS; certificate via certbot on the host proxy; add a server block from `deploy/host-nginx-amw.conf.example` (change hostname and port to 18081; add `auth_basic` there too if you want two layers).
2. `cd /opt/amw-marketplace/digital-marketplace/deploy && cp .env.staging.example .env.staging && chmod 600 .env.staging` → fill passwords/secrets/URL.
3. `../scripts/staging_make_htpasswd.sh reviewer` (prompts for the password; file `deploy/staging/htpasswd`, git-ignored, mode 644 in a 700 directory — the nginx worker user must read it; it holds a salted hash only).
4. `AMW_PROJECT=amw-staging AMW_COMPOSE_FILE=docker-compose.staging.yml AMW_ENV_FILE=.env.staging AMW_HTTP_PORT=18081 ../scripts/prod_deploy.sh` (build, start, wait for health, run `verify_deploy.sh`; for the basic-auth check pass `CURL_AUTH=reviewer:<password>`).
5. Create the staging admin: `docker compose -p amw-staging -f docker-compose.staging.yml --env-file .env.staging exec api python -m app.cli create-admin you@domain super_admin`, enrol MFA, import the draft ebook set from the approved factory export, review the storefront. Keep everything unpublished unless you deliberately test publication on staging.
6. **Validate the whole stack with one command** (from `deploy/`): `STAGING_PASSWORD=<reviewer password> ../scripts/staging_validate.sh` — checks password protection, noindex, rate limits (login floods get 429; `/api/auth/me` is never throttled), the deployment checklist, real ClamAV rejection of a ZIP-wrapped EICAR, admin MFA enforcement, Secure+HttpOnly cookies, sandbox purchase → hash-verified download → refund → balanced ledger, fail-closed behaviour with the scanner stopped, per-container memory limits, loopback-only publishing. It creates throw-away users in the **staging** database only. The individual steps are:
   Run the sandbox purchase smoke: `docker compose … cp ../scripts/staging_smoke.py api:/tmp/staging_smoke.py && docker compose … exec -T api sh -c "cd /srv && PYTHONPATH=/srv python /tmp/staging_smoke.py"` — creates test users in the staging DB (use a throw-away staging only), publishes a product, buys, downloads (hash-verified), refunds, checks the ledger.
7. Razorpay **test** mode (optional): set `AMW_PAYMENT_PROVIDER=razorpay` with `rzp_test_…` keys and follow RAZORPAY_SETUP.md; webhooks can reach staging because it has a public hostname (the basic-auth must exempt `/api/payments/webhooks/` for Razorpay — add `location /api/payments/webhooks/ { auth_basic off; … }` to `nginx.staging.conf` before testing webhooks).
## Monitoring, backup, rollback
- Health: `curl -fs https://staging…/healthz` (no credentials) from an external uptime monitor; container healthchecks restart nothing automatically beyond `restart: unless-stopped` — a failed healthcheck is visible in `docker compose ps`. Admin → System shows database, storage, scanner and quarantine status.
- Backup: `BACKUP_DIR=/var/backups/amw-staging BACKUP_PASSPHRASE_FILE=/root/.amw-staging-pass AMW_PROJECT=amw-staging AMW_COMPOSE_FILE=docker-compose.staging.yml AMW_ENV_FILE=.env.staging ../scripts/prod_backup.sh` (encrypted, owner-only). Restore rehearsal into a scratch DB: `STAMP=<ts> … ../scripts/prod_restore.sh` (CI proves encrypt → restore → refusal without passphrase → refusal to overwrite live DB).
- Rollback: `AMW_PROJECT=amw-staging … ../scripts/prod_rollback.sh` (re-tags `:previous` images); database migrations are forward-only — restore the pre-deploy backup for schema rollbacks. Remove staging completely: `docker compose -p amw-staging -f docker-compose.staging.yml --env-file .env.staging down -v` (deletes only staging volumes).
- Preserving other services: see PRODUCTION_DEPLOYMENT.md §8 (own directory/project/network/volumes, one loopback port, additive host-proxy file; compare `docker ps -a` and `ss -ltnp` before/after).
## Not validated
Real host-proxy behaviour (X-Forwarded-For, HTTPS redirects), certbot, Hostinger firewall rules, external uptime monitoring, ClamAV capacity on that VPS, real Razorpay webhooks to a public URL, mail delivery.

## Evidence (Phase 9)
Executed on real containers built from this repository (local Docker 29.9 and GitHub Actions job `staging-package`): `staging_validate.sh` passes end-to-end; staging idle memory api ≈106 MiB, web ≈52 MiB, nginx ≈5 MiB, postgres ≈44 MiB, redis ≈4 MiB, clamav ≈0.5–1.06 GiB steady (limit 3 GiB; an update needs more — see FINAL_SECURITY_AUDIT.md); encrypted backup → restore into a scratch database → wrong passphrase refused → restore over the live database refused. **Still not validated:** behaviour behind the real host proxy with HTTPS and real DNS, Hostinger firewall, external uptime monitoring, the VPS's actual free RAM (run `scripts/vps_readonly_assessment.sh` first), real Razorpay webhooks.
## Defects the real-container run found (all fixed)
`htpasswd` unreadable by nginx (mode 600) · private-file volume not writable by the non-root API · Next.js cache directory not writable · clamd `LogFile /dev/stdout` refused to start · staging/production compose had no scanner · nginx throttled `/api/auth/me` · smoke script not repeatable.
