#!/usr/bin/env bash
# Roll back api+web to the images tagged :previous by prod_deploy.sh. Database migrations are forward-only: if a release added a migration,
# restore the pre-deploy DB backup (prod_restore.sh) instead of only swapping images. Other services are untouched.
set -euo pipefail
PROJECT="${AMW_PROJECT:-amw-marketplace}"; COMPOSE_FILE="${AMW_COMPOSE_FILE:-docker-compose.prod.yml}"; ENV_FILE="${AMW_ENV_FILE:-.env.production}"  # staging: AMW_PROJECT=amw-staging AMW_COMPOSE_FILE=docker-compose.staging.yml AMW_ENV_FILE=.env.staging
for s in api web; do docker image inspect "$PROJECT-$s:previous" >/dev/null || { echo "no :previous image for $s"; exit 1; }; docker tag "$PROJECT-$s:previous" "$PROJECT-$s:current"; done
docker compose -p "$PROJECT" -f "$COMPOSE_FILE" --env-file "$ENV_FILE" up -d --no-build api web
LOCAL_URL="http://127.0.0.1:${AMW_HTTP_PORT:-18080}" "$(dirname "$0")/verify_deploy.sh"
