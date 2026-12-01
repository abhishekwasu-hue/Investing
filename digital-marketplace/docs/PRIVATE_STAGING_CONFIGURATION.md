# Private staging — configuration for owner approval (NOT deployed)
Nothing below has been run on the VPS. Run order: (1) VPS assessment → (2) owner approves THIS configuration → (3) the one-block install → (4) host-proxy/DNS/certificate → (5) owner review. Hostname is unknown to me: replace `staging.<your-domain>`.
## Proposed configuration
| Item | Value |
|---|---|
| URL | `https://staging.<your-domain>/` (you choose the domain; DNS `A staging.<your-domain>` → VPS public IP) |
| Compose project / files | `amw-staging` · `deploy/docker-compose.staging.yml` · `deploy/.env.staging` (generated on the server, mode 600, never committed) |
| Checkout location on the VPS | `/opt/amw-marketplace` (new directory; other apps untouched) |
| Services (own network, own volumes `amw-staging_*`) | PostgreSQL 16 (Alpine, isolated DB `amw`), Redis, **ClamAV** (limit 3 GiB), api (768 MiB), web (512 MiB), nginx (64 MiB) |
| Published ports | **only** `127.0.0.1:18081` (loopback); nothing on 80/443; DB/Redis/ClamAV/api/web unpublished |
| Access control | password wall (HTTP basic auth, user `reviewer`, password you choose, ≥ 12 chars, stored as a salted hash) on everything except `/healthz` |
| HTTPS | host nginx server block (new file `deploy/host-nginx-amw-staging.conf.example`) + Let's Encrypt certificate; HSTS; `AMW_COOKIE_SECURE=true` |
| Indexing | `X-Robots-Tag: noindex, nofollow, noarchive`, `<meta robots noindex>`, `robots.txt Disallow: /`, empty sitemap |
| Payments | `AMW_PAYMENT_PROVIDER=sandbox` (no real money); live payments/settlements `false` (the installer refuses to run otherwise) |
| Products | the ten books remain unpublished drafts; the validation archives its own test product; no public listing |
| Malware scanning | `AMW_REQUIRE_CLEAN_SCAN=true`, `AMW_CLAMD_HOST=clamav` (fail closed; stack refuses to be validated without it) |
| Admin MFA | admin API refuses tokens without MFA; you create your admin with `app.cli create-admin` and enrol TOTP at first login |
| Mail | none (`AMW_SMTP_HOST` empty → messages logged as `not_configured`) |
| Backups | `scripts/prod_backup.sh` (AES-256 encrypted DB dump + files; owner-only directory) — see command below; copy off the VPS yourself |
| Health monitoring | `https://staging.<your-domain>/healthz` (no password) for an uptime monitor; container healthchecks; Admin → System |
| Rollback | `scripts/prod_rollback.sh` (previous api/web images); schema rollbacks via the pre-deploy backup |
| Resource gate | installer refuses unless `MemAvailable ≥ 2200 MiB`, disk ≥ 10 GiB, port 18081 free; no override |
## Commands (after approval) — run on the VPS as root or a docker-group user
**Block 1 — install and validate (one paste; asks once for the reviewer password; prints no secrets).** Dry run first by omitting `AMW_CONFIRM_DEPLOY`.
```
set -e; mkdir -p /opt/amw-marketplace && cd /opt/amw-marketplace && { [ -d .git ] || git clone --depth 1 https://github.com/abhishekwasu-hue/Investing.git .; } && git pull --ff-only && cd digital-marketplace/deploy && AMW_CONFIRM_DEPLOY=yes AMW_STAGING_HOST=staging.<your-domain> ../scripts/staging_install.sh
```
(If the repository is private, clone with your own credentials/deploy key; I have not been given any.) The script: preflight → creates `.env.staging` with generated secrets → creates the password file → `docker compose build/up` for project `amw-staging` only → waits for api and ClamAV to be healthy → runs `staging_validate.sh` (password wall, noindex, rate limits, real ClamAV rejection, MFA, secure cookies, sandbox purchase → download → refund, fail-closed, memory limits, loopback-only) → prints the remaining steps.
**Block 2 — host proxy, certificate, admin (touches the shared reverse proxy; run after Block 1 passes).** Host nginx variant (if your proxy is a container, Caddy or Traefik, give it the same one rule: host `staging.<your-domain>` → `http://127.0.0.1:18081`):
```
cp /opt/amw-marketplace/digital-marketplace/deploy/host-nginx-amw-staging.conf.example /etc/nginx/conf.d/amw-staging.conf && sed -i 's/STAGING_HOST/staging.<your-domain>/g' /etc/nginx/conf.d/amw-staging.conf && nginx -t && systemctl reload nginx && certbot --nginx -d staging.<your-domain> --redirect && nginx -t && systemctl reload nginx && curl -sI https://staging.<your-domain>/healthz | head -1
cd /opt/amw-marketplace/digital-marketplace/deploy && docker compose -p amw-staging -f docker-compose.staging.yml --env-file .env.staging exec api python -m app.cli create-admin <your-email> super_admin
```
`&&` chaining means the proxy is reloaded only if `nginx -t` passes, and nothing else runs after a failure. `create-admin` asks for the admin password interactively (min 12 characters; run it in a real terminal). Then open `https://staging.<your-domain>/`, pass the password wall, log in at `/login` with your admin e-mail and enrol MFA (QR code in the app; privileged roles cannot use the admin area without it).
**Block 3 (optional) — load the ten books as unpublished drafts so you can review them in Admin → Products.** They stay drafts with all publication blockers; nothing becomes public unless you clear the blockers and publish on staging yourself.
```
cd /opt/amw-marketplace/digital-marketplace/deploy && C="docker compose -p amw-staging -f docker-compose.staging.yml --env-file .env.staging" && $C cp /opt/amw-marketplace/digital-product-factory/ebooks api:/tmp/ebooks && $C exec api python -m app.cli import-factory-set /tmp/ebooks
```
**Backup / restore rehearsal / rollback / removal**
```
cd /opt/amw-marketplace/digital-marketplace/deploy && export AMW_PROJECT=amw-staging AMW_COMPOSE_FILE=docker-compose.staging.yml AMW_ENV_FILE=.env.staging BACKUP_DIR=/var/backups/amw-staging BACKUP_PASSPHRASE_FILE=/root/.amw-staging-pass && ../scripts/prod_backup.sh
STAMP=<timestamp printed above> ../scripts/prod_restore.sh      # restores into a scratch database 'amw_restore'
../scripts/prod_rollback.sh                                      # after a second deploy: back to the previous api/web images
docker compose -p amw-staging -f docker-compose.staging.yml --env-file .env.staging down -v   # removes ONLY the staging stack and its volumes
```
Create the passphrase file once yourself (`umask 077; openssl rand -base64 32 > /root/.amw-staging-pass`) and store a copy off the VPS.
## What approval means
"Approved: deploy private staging with this configuration to <host>." Anything that differs (other domain, port, a separate scanner host, Razorpay test keys) needs to be stated in the approval. Not included: production, public hostnames, live payments, SMTP, publication.
