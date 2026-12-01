#!/usr/bin/env bash
# Backup of the amw-marketplace production project: PostgreSQL dump + private file volume + checksums. Safe: read-only on the stack.
# Usage (from digital-marketplace/deploy):  BACKUP_DIR=/var/backups/amw KEEP=14 ../scripts/prod_backup.sh
set -euo pipefail
: "${BACKUP_DIR:?set BACKUP_DIR}"
C="docker compose -p amw-marketplace -f docker-compose.prod.yml --env-file .env.production"
ts=$(date -u +%Y%m%dT%H%M%SZ); mkdir -p "$BACKUP_DIR"
$C exec -T db pg_dump -U amw --format=custom amw > "$BACKUP_DIR/db-$ts.dump"
$C exec -T api tar -C /data/private_storage -czf - . > "$BACKUP_DIR/files-$ts.tar.gz"
(cd "$BACKUP_DIR" && sha256sum "db-$ts.dump" "files-$ts.tar.gz" > "manifest-$ts.sha256")
test -s "$BACKUP_DIR/db-$ts.dump"
echo "backup $ts OK -> $BACKUP_DIR"
ls -1 "$BACKUP_DIR"/manifest-*.sha256 | sort | head -n -"${KEEP:-14}" | while read -r m; do t=${m##*manifest-}; t=${t%.sha256}; rm -f "$BACKUP_DIR/db-$t.dump" "$BACKUP_DIR/files-$t.tar.gz" "$m"; done || true
