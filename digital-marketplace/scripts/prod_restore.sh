#!/usr/bin/env bash
# Restore a backup into a SCRATCH database (default amw_restore) to verify it, or into the live database only with CONFIRM_LIVE=yes (stop the api first).
# Usage: BACKUP_DIR=... STAMP=20260101T000000Z [TARGET_DB=amw_restore] ../scripts/prod_restore.sh
set -euo pipefail
PROJECT="${AMW_PROJECT:-amw-marketplace}"; COMPOSE_FILE="${AMW_COMPOSE_FILE:-docker-compose.prod.yml}"; ENV_FILE="${AMW_ENV_FILE:-.env.production}"  # staging: AMW_PROJECT=amw-staging AMW_COMPOSE_FILE=docker-compose.staging.yml AMW_ENV_FILE=.env.staging
: "${BACKUP_DIR:?}" "${STAMP:?}"
DB="${TARGET_DB:-amw_restore}"
C="docker compose -p "$PROJECT" -f "$COMPOSE_FILE" --env-file "$ENV_FILE""
(cd "$BACKUP_DIR" && sha256sum -c "manifest-$STAMP.sha256")
DUMP="$BACKUP_DIR/db-$STAMP.dump"
if [ -f "$DUMP.enc" ]; then : "${BACKUP_PASSPHRASE_FILE:?encrypted backup: set BACKUP_PASSPHRASE_FILE}"; TMP=$(mktemp); trap 'rm -f "$TMP"' EXIT; openssl enc -d -aes-256-cbc -pbkdf2 -iter 200000 -pass "file:$BACKUP_PASSPHRASE_FILE" -in "$DUMP.enc" -out "$TMP"; DUMP="$TMP"; fi
if [ "$DB" = "amw" ] && [ "${CONFIRM_LIVE:-}" != "yes" ]; then echo "Refusing to overwrite the live database without CONFIRM_LIVE=yes"; exit 2; fi
if [ "$DB" != "amw" ]; then $C exec -T db psql -U amw -d postgres -c "DROP DATABASE IF EXISTS $DB" -c "CREATE DATABASE $DB OWNER amw"; fi
$C exec -T db pg_restore -U amw --no-owner --exit-on-error ${CLEAN:+--clean --if-exists} -d "$DB" < "$DUMP"
echo "restored $STAMP into database '$DB'. File archive (not auto-extracted): $BACKUP_DIR/files-$STAMP.tar.gz"
echo "to restore files into the volume: $C exec -T api tar -C /data/private_storage -xzf - < $BACKUP_DIR/files-$STAMP.tar.gz"
