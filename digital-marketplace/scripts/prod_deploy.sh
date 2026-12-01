#!/usr/bin/env bash
# Deploy/update the amw-marketplace project ONLY. Never touches other containers. Requires .env.production in this directory.
# Usage: ../scripts/prod_deploy.sh            (build + start + migrations run automatically in the api container start command)
set -euo pipefail
PROJECT="${AMW_PROJECT:-amw-marketplace}"; COMPOSE_FILE="${AMW_COMPOSE_FILE:-docker-compose.prod.yml}"; ENV_FILE="${AMW_ENV_FILE:-.env.production}"  # staging: AMW_PROJECT=amw-staging AMW_COMPOSE_FILE=docker-compose.staging.yml AMW_ENV_FILE=.env.staging
test -f "$ENV_FILE" || { echo "$ENV_FILE missing"; exit 1; }
C="docker compose -p "$PROJECT" -f "$COMPOSE_FILE" --env-file "$ENV_FILE""
$C config -q
# keep the currently running images as :previous for rollback
for s in api web; do id=$(docker images -q "$PROJECT-$s:current" 2>/dev/null | head -1 || true); [ -n "$id" ] && docker tag "$id" "$PROJECT-$s:previous" || true; done
$C build
$C up -d
echo "waiting for api health..."; for i in $(seq 1 40); do [ "$($C ps --format '{{.Health}}' api 2>/dev/null)" = "healthy" ] && break; sleep 3; done
$C ps
LOCAL_URL="http://127.0.0.1:${AMW_HTTP_PORT:-18080}" "$(dirname "$0")/verify_deploy.sh"
