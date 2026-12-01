#!/usr/bin/env bash
# One-command validation of a running private staging stack (also used by CI job `staging-package`).
# Usage (from deploy/): STAGING_USER=reviewer STAGING_PASSWORD=... ../scripts/staging_validate.sh
# Env: AMW_PROJECT (amw-staging) AMW_COMPOSE_FILE (docker-compose.staging.yml) AMW_ENV_FILE (.env.staging) AMW_HTTP_PORT (18081)
# Creates throw-away users/products in the STAGING database only (run it on staging, never on production). Exits non-zero on the first failed property.
set -euo pipefail
P=${AMW_PROJECT:-amw-staging}; F=${AMW_COMPOSE_FILE:-docker-compose.staging.yml}; E=${AMW_ENV_FILE:-.env.staging}; PORT=${AMW_HTTP_PORT:-18081}
U=${STAGING_USER:-reviewer}; PW=${STAGING_PASSWORD:?set STAGING_PASSWORD (the basic-auth password; never printed)}
B=http://127.0.0.1:$PORT; C="docker compose -p $P -f $F --env-file $E"
ok() { printf 'PASS  %s\n' "$1"; }; fail() { printf 'FAIL  %s\n' "$1"; exit 1; }
code() { curl -s -o /dev/null -w '%{http_code}' "$@"; }
echo "== access restriction, indexing, monitoring"
[ "$(code $B/)" = 401 ] && ok "storefront requires a password" || fail "storefront reachable without a password"
[ "$(code $B/api/categories)" = 401 ] && ok "API requires the password" || fail "API reachable without a password"
[ "$(code -u $U:wrong-password $B/)" = 401 ] && ok "wrong password refused" || fail "wrong password accepted"
curl -fs $B/healthz | grep -q ok && ok "/healthz answers without credentials (uptime monitor)" || fail "healthz"
curl -sI -u "$U:$PW" $B/ | grep -qi "x-robots-tag: noindex" && ok "X-Robots-Tag: noindex" || fail "noindex header"
curl -fs -u "$U:$PW" $B/robots.txt | grep -q "Disallow: /" && ok "robots.txt disallows everything" || fail "robots.txt"
curl -fs -u "$U:$PW" $B/ | grep -qi 'name="robots" content="noindex' && ok "meta robots noindex" || fail "meta robots"
echo "== rate limits: credential endpoints limited, page-view endpoints not"
bad=0; for i in $(seq 1 30); do c=$(code -u "$U:$PW" $B/api/auth/me); [ "$c" = 401 ] || bad=1; done; [ $bad = 0 ] && ok "/api/auth/me never throttled (30 calls)" || fail "/api/auth/me was throttled"
got429=0; for i in $(seq 1 16); do c=$(code -u "$U:$PW" -X POST -H 'content-type: application/json' -d '{"email":"nobody@example.com","password":"wrong-wrong-wrong"}' $B/api/auth/login); [ "$c" = 429 ] && got429=1; done; [ $got429 = 1 ] && ok "login flood answered 429" || fail "login flood not limited"
echo "== deployment checklist"; CURL_AUTH="$U:$PW" LOCAL_URL=$B "$(dirname "$0")/verify_deploy.sh" | sed 's/^/  /'
echo "== scanner, MFA, secure cookies, sandbox purchase -> download -> refund -> ledger"
$C cp "$(dirname "$0")/staging_smoke.py" api:/tmp/staging_smoke.py; $C exec -T api sh -c "cd /srv && PYTHONPATH=/srv python /tmp/staging_smoke.py" | sed 's/^/  /'
echo "== fail closed: scanner stopped"
$C stop clamav >/dev/null; trap '$C start clamav >/dev/null' EXIT
$C cp "$(dirname "$0")/staging_failclosed.py" api:/tmp/staging_failclosed.py; $C exec -T api sh -c "cd /srv && PYTHONPATH=/srv python /tmp/staging_failclosed.py" | sed 's/^/  /'
$C start clamav >/dev/null; trap - EXIT
echo "== isolation and resource limits"
vols=$(docker volume ls --format '{{.Name}}' | grep -c "^${P}_" || true); [ "$vols" -ge 4 ] && ok "own volumes ($vols) prefixed ${P}_" || fail "staging volumes missing"
for s in db redis clamav api web nginx; do cid=$($C ps -q $s); lim=$(docker inspect -f '{{.HostConfig.Memory}}' "$cid"); [ "$lim" -gt 0 ] && ok "memory limit set on $s ($((lim/1048576)) MiB)" || fail "no memory limit on $s"; done
pub=$(docker ps --filter "label=com.docker.compose.project=$P" --format '{{.Ports}}' | grep -o '[0-9.]*:[0-9]*->' | sort -u | tr '\n' ' '); echo "  published: $pub"; echo "$pub" | grep -qvE '^(127\.0\.0\.1:[0-9]+-> ?)*$' && fail "something is published beyond loopback" || ok "only loopback ports are published"
docker stats --no-stream --format '  {{.Name}} {{.MemUsage}} {{.CPUPerc}}' $(docker ps -q --filter "label=com.docker.compose.project=$P")
echo "STAGING VALIDATION PASSED"
