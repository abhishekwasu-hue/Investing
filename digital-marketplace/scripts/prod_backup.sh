#!/usr/bin/env bash
# Backup of the amw-marketplace production project: PostgreSQL dump + private file volume + checksums. Safe: read-only on the stack.
# Usage (from digital-marketplace/deploy):  BACKUP_DIR=/var/backups/amw KEEP=14 ../scripts/prod_backup.sh
set -euo pipefail
PROJECT="${AMW_PROJECT:-amw-marketplace}"; COMPOSE_FILE="${AMW_COMPOSE_FILE:-docker-compose.prod.yml}"; ENV_FILE="${AMW_ENV_FILE:-.env.production}"  # staging: AMW_PROJECT=amw-staging AMW_COMPOSE_FILE=docker-compose.staging.yml AMW_ENV_FILE=.env.staging
: "${BACKUP_DIR:?set BACKUP_DIR}"
C="docker compose -p "$PROJECT" -f "$COMPOSE_FILE" --env-file "$ENV_FILE""
umask 077   # backups contain customer data: owner-only files
ts=$(date -u +%Y%m%dT%H%M%SZ); mkdir -p "$BACKUP_DIR"; chmod 700 "$BACKUP_DIR"
$C exec -T db pg_dump -U amw --format=custom amw > "$BACKUP_DIR/db-$ts.dump"
$C exec -T api tar -C /data/private_storage -czf - . > "$BACKUP_DIR/files-$ts.tar.gz"
# optional encryption at rest: BACKUP_PASSPHRASE_FILE=/root/.amw-backup-pass (AES-256-CBC, PBKDF2). The passphrase must be stored separately from the backups.
if [ -n "${BACKUP_PASSPHRASE_FILE:-}" ]; then
  for f in "db-$ts.dump" "files-$ts.tar.gz"; do openssl enc -aes-256-cbc -pbkdf2 -iter 200000 -salt -pass "file:$BACKUP_PASSPHRASE_FILE" -in "$BACKUP_DIR/$f" -out "$BACKUP_DIR/$f.enc" && rm -f "$BACKUP_DIR/$f"; done
  (cd "$BACKUP_DIR" && sha256sum "db-$ts.dump.enc" "files-$ts.tar.gz.enc" > "manifest-$ts.sha256")
  test -s "$BACKUP_DIR/db-$ts.dump.enc"; echo "backup $ts OK (encrypted) -> $BACKUP_DIR"
else
(cd "$BACKUP_DIR" && sha256sum "db-$ts.dump" "files-$ts.tar.gz" > "manifest-$ts.sha256")
test -s "$BACKUP_DIR/db-$ts.dump"
echo "backup $ts OK -> $BACKUP_DIR"
fi
ls -1 "$BACKUP_DIR"/manifest-*.sha256 | sort | head -n -"${KEEP:-14}" | while read -r m; do t=${m##*manifest-}; t=${t%.sha256}; rm -f "$BACKUP_DIR/db-$t.dump" "$BACKUP_DIR/files-$t.tar.gz" "$BACKUP_DIR/db-$t.dump.enc" "$BACKUP_DIR/files-$t.tar.gz.enc" "$m"; done || true
