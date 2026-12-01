#!/usr/bin/env bash
# Roll back api+web to the images tagged :previous by prod_deploy.sh. Database migrations are forward-only: if a release added a migration,
# restore the pre-deploy DB backup (prod_restore.sh) instead of only swapping images. Other services are untouched.
set -euo pipefail
for s in api web; do docker image inspect "amw-marketplace-$s:previous" >/dev/null || { echo "no :previous image for $s"; exit 1; }; docker tag "amw-marketplace-$s:previous" "amw-marketplace-$s:current"; done
docker compose -p amw-marketplace -f docker-compose.prod.yml --env-file .env.production up -d --no-build api web
LOCAL_URL="http://127.0.0.1:${AMW_HTTP_PORT:-18080}" "$(dirname "$0")/verify_deploy.sh"
