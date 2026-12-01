#!/usr/bin/env bash
# Guarded installer for the PRIVATE STAGING stack (separate compose project `amw-staging`, loopback port 18081, own database/volumes).
# Run ON THE VPS from  <checkout>/digital-marketplace/deploy  — only after the owner has approved the deployment configuration.
#   Dry run (default; creates nothing, only checks):  AMW_STAGING_HOST=staging.example.com ../scripts/staging_install.sh
#   Real run:  AMW_CONFIRM_DEPLOY=yes AMW_STAGING_HOST=staging.example.com [STAGING_USER=reviewer] [STAGING_PASSWORD=...] ../scripts/staging_install.sh
# It never touches other containers/projects, never edits the host reverse proxy, never prints secrets, and refuses to continue when the host
# lacks the RAM for the stack INCLUDING mandatory ClamAV scanning (security controls are not reduced to fit resources).
set -euo pipefail
HOST="${AMW_STAGING_HOST:?set AMW_STAGING_HOST, e.g. staging.example.com (DNS A record must point at this VPS)}"
USER_NAME="${STAGING_USER:-reviewer}"; PORT="${AMW_HTTP_PORT:-18081}"; CONFIRM="${AMW_CONFIRM_DEPLOY:-no}"
export AMW_PROJECT=amw-staging AMW_COMPOSE_FILE=docker-compose.staging.yml AMW_ENV_FILE=.env.staging AMW_HTTP_PORT="$PORT"
C="docker compose -p $AMW_PROJECT -f $AMW_COMPOSE_FILE --env-file $AMW_ENV_FILE"
MIN_AVAIL_MB=2200   # ClamAV measured peak 1.55 GiB (signature update) + the rest of the stack; fixed on purpose
bad=0; ok() { echo "[ok]   $1"; }; no() { echo "[FAIL] $1"; bad=1; }
echo "== preflight (read-only)"
[ -f docker-compose.staging.yml ] && ok "running from deploy/" || no "run this from <checkout>/digital-marketplace/deploy"
command -v docker >/dev/null && docker compose version >/dev/null 2>&1 && ok "docker + compose plugin present" || no "docker/compose plugin missing"
docker info >/dev/null 2>&1 && ok "docker daemon reachable" || no "cannot reach docker daemon (root or docker group needed)"
avail=$(awk '/MemAvailable/{print int($2/1024)}' /proc/meminfo); [ "$avail" -ge "$MIN_AVAIL_MB" ] && ok "available RAM ${avail} MiB >= ${MIN_AVAIL_MB} MiB" || no "available RAM ${avail} MiB < ${MIN_AVAIL_MB} MiB: not enough for the stack with mandatory ClamAV (use a bigger plan or a separate scanner host; do not disable scanning)"
free_mb=$(df -Pm . | awk 'NR==2{print $4}'); [ "$free_mb" -ge 10240 ] && ok "free disk ${free_mb} MiB" || no "free disk ${free_mb} MiB < 10240 MiB"
listen_ports() {  # ss if present, else /proc/net/tcp (state 0A = LISTEN): a missing tool must never look like "nothing listening"
  if command -v ss >/dev/null 2>&1; then ss -ltnH 2>/dev/null | awk '{print $4}'; return; fi
  for f in /proc/net/tcp /proc/net/tcp6; do [ -r "$f" ] && awk 'function h(x,i,v){v=0;x=toupper(x);for(i=1;i<=length(x);i++)v=v*16+index("0123456789ABCDEF",substr(x,i,1))-1;return v} NR>1&&$4=="0A"{split($2,a,":");print "x:" h(a[2])}' "$f"; done
}
if listen_ports | grep -qE "[:.]$PORT$"; then no "port $PORT already in use"; else ok "loopback port $PORT free"; fi
docker ps -a --format '{{.Names}}' 2>/dev/null | grep -q "^${AMW_PROJECT}-" && echo "[note] project $AMW_PROJECT already exists: this run will UPDATE it (own volumes kept)" || ok "no existing $AMW_PROJECT containers"
echo "$HOST" | grep -qE '^[a-z0-9.-]+\.[a-z]{2,}$' && ok "hostname looks valid: $HOST" || no "invalid hostname"
[ "$bad" = 0 ] || { echo "PREFLIGHT FAILED — nothing was created."; exit 1; }
if [ "$CONFIRM" != "yes" ]; then echo "DRY RUN OK — nothing created. Re-run with AMW_CONFIRM_DEPLOY=yes after the owner approves."; exit 0; fi

echo "== configuration (secrets are generated on the server and never printed)"
if [ ! -f "$AMW_ENV_FILE" ]; then
  umask 077; cp .env.staging.example "$AMW_ENV_FILE"
  sed -i "s/^POSTGRES_PASSWORD=.*/POSTGRES_PASSWORD=$(openssl rand -hex 24)/; s/^AMW_SECRET_KEY=.*/AMW_SECRET_KEY=$(openssl rand -hex 32)/; s#^AMW_PUBLIC_URL=.*#AMW_PUBLIC_URL=https://$HOST#; s#^AMW_CORS_ORIGINS=.*#AMW_CORS_ORIGINS=https://$HOST#; s#^AMW_HTTP_PORT=.*#AMW_HTTP_PORT=$PORT#" "$AMW_ENV_FILE"
  chmod 600 "$AMW_ENV_FILE"; ok "created $AMW_ENV_FILE (mode 600)"
else ok "kept existing $AMW_ENV_FILE"; fi
for k in POSTGRES_PASSWORD AMW_SECRET_KEY; do v=$(grep "^$k=" "$AMW_ENV_FILE" | cut -d= -f2- | sed 's/ *#.*//'); [ -n "$v" ] || { echo "$k is empty in $AMW_ENV_FILE"; exit 1; }; done
grep -q '^AMW_ENV=staging' "$AMW_ENV_FILE" && grep -q '^AMW_PAYMENT_PROVIDER=sandbox' "$AMW_ENV_FILE" && grep -q '^AMW_REQUIRE_CLEAN_SCAN=true' "$AMW_ENV_FILE" && grep -q '^AMW_COOKIE_SECURE=true' "$AMW_ENV_FILE" && grep -q '^AMW_LIVE_PAYMENTS_ENABLED=false' "$AMW_ENV_FILE" \
  && ok "staging is sandbox-only, mandatory scanning on, secure cookies, live payments off" || { echo "refusing: $AMW_ENV_FILE violates a staging safety setting"; exit 1; }
PW="${STAGING_PASSWORD:-}"; if [ -z "$PW" ]; then read -r -s -p "Choose the reviewer (basic-auth) password: " PW; echo; fi
[ "${#PW}" -ge 12 ] || { echo "password must be at least 12 characters"; exit 1; }
STAGING_PASSWORD="$PW" ../scripts/staging_make_htpasswd.sh "$USER_NAME"

echo "== build and start (separate project; other containers untouched)"
if [ "${AMW_SKIP_BUILD:-0}" = 1 ]; then $C up -d --no-build; else CURL_AUTH="$USER_NAME:$PW" ../scripts/prod_deploy.sh; fi   # staging sits behind basic auth: the deploy verification needs the credentials
for i in $(seq 1 80); do [ "$($C ps --format '{{.Health}}' api)" = healthy ] && [ "$($C ps --format '{{.Health}}' clamav)" = healthy ] && break; sleep 5; done
[ "$($C ps --format '{{.Health}}' clamav)" = healthy ] && ok "ClamAV healthy" || { echo "ClamAV not healthy — see: $C logs clamav"; exit 1; }
echo "== validation of the running stack (creates throw-away test users in the STAGING database only)"
STAGING_USER="$USER_NAME" STAGING_PASSWORD="$PW" ../scripts/staging_validate.sh
cat <<TXT

LOCAL STACK READY on 127.0.0.1:$PORT (not yet reachable from the internet).
Remaining host-level steps (they touch the shared reverse proxy, so they are NOT automated):
  1. DNS: A record  $HOST -> this VPS's public IP.
  2. Proxy: add deploy/host-nginx-amw-staging.conf.example as a NEW file (replace STAGING_HOST), then  nginx -t  and only if it passes  reload.
  3. Certificate: certbot for $HOST (see the example file).
  4. Admin:  $C exec api python -m app.cli create-admin <your-email> super_admin   then log in at https://$HOST and enrol MFA.
  5. Open https://$HOST/  (browser asks for user '$USER_NAME' + the password you chose).
TXT
