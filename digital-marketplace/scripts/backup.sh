#!/usr/bin/env bash
# Usage: DATABASE_URL=postgresql://user:pw@host/db STORAGE_ROOT=/path BACKUP_DIR=/path ./scripts/backup.sh
set -euo pipefail
# NOTE: pg_dump major version must equal the server's (a newer pg_dump emits SET commands older servers reject).
: "${DATABASE_URL:?}" "${BACKUP_DIR:?}"
ts=$(date -u +%Y%m%dT%H%M%SZ)
mkdir -p "$BACKUP_DIR"
pg_dump --format=custom --no-owner "$DATABASE_URL" -f "$BACKUP_DIR/db-$ts.dump"
if [ -n "${STORAGE_ROOT:-}" ] && [ -d "$STORAGE_ROOT" ]; then tar -C "$STORAGE_ROOT" -czf "$BACKUP_DIR/files-$ts.tar.gz" .; fi
(cd "$BACKUP_DIR" && sha256sum db-$ts.dump $( [ -f files-$ts.tar.gz ] && echo files-$ts.tar.gz ) > "manifest-$ts.sha256")
echo "backup $ts written to $BACKUP_DIR"
# retention: keep newest ${KEEP:-14} sets
ls -1 "$BACKUP_DIR"/manifest-*.sha256 | sort | head -n -"${KEEP:-14}" | while read -r m; do t=${m##*manifest-}; t=${t%.sha256}; rm -f "$BACKUP_DIR"/{db-$t.dump,files-$t.tar.gz,manifest-$t.sha256}; done || true
