# Production deployment package — Hostinger VPS (runbook; NOT executed)
Nothing in this package has been run on the VPS. Deployment needs the owner's explicit approval. The same compose file, deploy, verify, backup, restore and rollback scripts ARE exercised in GitHub Actions (job `production-package`) on a clean runner.
## Files
| File | Purpose |
|---|---|
| `deploy/docker-compose.prod.yml` | production stack as its own project `amw-marketplace`: PostgreSQL 16, Redis 7, api, web, internal nginx; log rotation; memory limits; healthchecks; ONLY published port is `127.0.0.1:${AMW_HTTP_PORT:-18080}` |
| `deploy/.env.production.example` | every setting, with safe defaults (live payments/settlements off, AI none, sandbox forbidden) |
| `deploy/host-nginx-amw.conf.example` | HTTPS server block for the host's existing nginx (new file; existing blocks untouched) |
| `scripts/prod_deploy.sh` · `prod_rollback.sh` · `prod_backup.sh` · `prod_restore.sh` · `verify_deploy.sh` | operator scripts (all scoped to project `amw-marketplace`) |
## 0. Read-only audit of the VPS (before anything else)
```
uname -a; cat /etc/os-release | head -3; nproc; free -m; df -h /; df -h /var/lib/docker
docker --version; docker compose version; docker ps -a; docker network ls; docker volume ls
ss -ltnp                       # which ports are taken (AMW Trading, BagMitra, nginx, ...)
systemctl list-units --type=service --state=running | head -40
ls /etc/nginx/sites-enabled /etc/nginx/conf.d 2>/dev/null; crontab -l
```
Record the output in the deployment ticket. Decide `AMW_HTTP_PORT` from a port that `ss` shows free. If Docker is not installed, install it from Docker's official instructions (owner approval: it changes the host) — do not use any other app's Docker setup.
## 1. Resource requirements
Measured on a GitHub Actions runner (2 vCPU) with the production stack idle after the smoke tests (`docker stats`): web ≈ 75 MiB, api ≈ 79 MiB, PostgreSQL ≈ 33 MiB, redis ≈ 4 MiB, nginx ≈ 5 MiB — about **0.2 GB total at idle** (growth under real traffic, larger catalogues and file downloads is NOT measured). Configured ceilings (adjustable in the compose file): db 1 GB, api 768 MB, web 512 MB, redis 192 MB, nginx 64 MB ≈ 2.5 GB worst case. Disk: images ≈ 1.5–2 GB, PostgreSQL + files grow with the catalogue (the ten-book set is 9 MB) and backups. Treat < 4 GB RAM or < 20 GB free disk as too tight on a shared host; confirm free memory from step 0 first.
## 2. Prepare
1. DNS: A record `shop.<your-domain>` → VPS IP.
2. `git clone` the repo to `/opt/amw-marketplace` (own directory; do not reuse other projects' folders).
3. `cd digital-marketplace/deploy && cp .env.production.example .env.production && chmod 600 .env.production`; fill `POSTGRES_PASSWORD`, `AMW_SECRET_KEY` (`openssl rand -hex 32`), `AMW_PUBLIC_URL`, `AMW_CORS_ORIGINS`, `AMW_HTTP_PORT`. Keep Razorpay on **test** keys until go-live approval. Never commit `.env.production` (git-ignored).
## 3. Deploy
```
cd /opt/amw-marketplace/digital-marketplace/deploy
../scripts/prod_deploy.sh        # validates compose, tags previous images, builds, starts, waits for health, runs verify_deploy.sh
```
Database migrations run automatically when the api container starts (`alembic upgrade head`; categories seeded idempotently). Manual form: `docker compose -p amw-marketplace -f docker-compose.prod.yml --env-file .env.production exec api alembic upgrade head`.
## 4. HTTPS and reverse proxy
Install the host proxy block: copy `host-nginx-amw.conf.example` to `/etc/nginx/conf.d/amw-marketplace.conf`, replace the hostname/port, obtain the certificate (`sudo certbot --nginx -d shop.<domain>`), `sudo nginx -t && sudo systemctl reload nginx`. The block is additive: no existing server block is edited. Then `PUBLIC_URL=https://shop.<domain> ../scripts/verify_deploy.sh`.
## 5. First-run tasks (after verification)
`docker compose -p amw-marketplace -f docker-compose.prod.yml --env-file .env.production exec api python -m app.cli create-admin you@domain super_admin` (prompts for a password) → log in → enrol MFA (required for staff). Import the ebook set only from the owner-approved factory folder: `… exec api python -m app.cli import-factory-set <path inside container>` (mount/copy files first). Everything stays draft until the owner clears blockers and publishes.
## 6. Persistence and backups
Named volumes `amw-marketplace_pgdata`, `_files` (private product files), `_redisdata`. Schedule `BACKUP_DIR=/var/backups/amw KEEP=14 ../scripts/prod_backup.sh` daily (cron, as the deploy user); copy backups off the VPS. Verify restores monthly into a scratch DB: `BACKUP_DIR=... STAMP=<ts> ../scripts/prod_restore.sh` (refuses to touch the live DB without `CONFIRM_LIVE=yes`; stop the api first for a live restore).
## 7. Rollback
`../scripts/prod_rollback.sh` re-tags the `:previous` images and restarts api+web only. Migrations are forward-only: if the release added a migration, take the pre-deploy backup first (`prod_backup.sh` before every deploy) and restore it with `prod_restore.sh` (`TARGET_DB=amw CONFIRM_LIVE=yes CLEAN=1`, api stopped). Emergency stop of only this project: `docker compose -p amw-marketplace -f docker-compose.prod.yml --env-file .env.production stop` (never `docker stop $(docker ps -q)`, never `docker system prune`).
## 8. Preserving AMW Trading, BagMitra and other services
Own directory, own compose project name, own network and volumes; no host ports except one loopback port; the host nginx gets one extra file; no changes to existing containers, databases, cron jobs, firewall or DNS of other apps; resource ceilings via `mem_limit`. Before and after deploy compare `docker ps -a` and `ss -ltnp` — only the `amw-marketplace-*` containers and the new loopback port may differ.
## 9. Verification checklist (tick each; `verify_deploy.sh` automates the first nine)
- [ ] `/healthz` ok · [ ] home renders · [ ] 25 categories · [ ] `/docs` not served · [ ] sandbox payment endpoint closed · [ ] CSP header · [ ] nosniff on API · [ ] admin API 401 without login · [ ] HSTS on HTTPS
- [ ] admin login with MFA works · [ ] a draft import is NOT visible on the storefront · [ ] Razorpay TEST purchase (RAZORPAY_SETUP §4) · [ ] refund · [ ] backup file created and a scratch restore succeeds · [ ] `docker ps -a`/`ss -ltnp` diff shows only AMW additions · [ ] other services still respond
## Readiness levels (honest status)
| Level | Meaning | Status |
|---|---|---|
| **Development** | runs locally, tests pass | ✅ |
| **Sandbox** | full purchase→download flow with sandbox payments, real ebook files, container stack and production package verified on CI runners | ✅ |
| **Production** | real payments, real customers, VPS deployment | ⛔ not ready: needs owner approvals (deploy, publish), Razorpay test then live, legal pages/tax format, antivirus, SMTP, backups scheduled and restore rehearsed on the VPS |
