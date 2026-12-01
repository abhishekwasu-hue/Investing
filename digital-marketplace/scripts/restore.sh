#!/usr/bin/env bash
# Usage: TARGET_DATABASE_URL=... BACKUP_DIR=... STAMP=20260101T000000Z [STORAGE_ROOT=/restore/path] ./scripts/restore.sh
# Restore into an EMPTY/new database; never point at a live production DB without a maintenance window.
set -euo pipefail
: "${TARGET_DATABASE_URL:?}" "${BACKUP_DIR:?}" "${STAMP:?}"
(cd "$BACKUP_DIR" && sha256sum -c "manifest-$STAMP.sha256")
pg_restore --no-owner --exit-on-error -d "$TARGET_DATABASE_URL" "$BACKUP_DIR/db-$STAMP.dump"
if [ -n "${STORAGE_ROOT:-}" ] && [ -f "$BACKUP_DIR/files-$STAMP.tar.gz" ]; then mkdir -p "$STORAGE_ROOT" && tar -C "$STORAGE_ROOT" -xzf "$BACKUP_DIR/files-$STAMP.tar.gz"; fi
echo "restore of $STAMP complete"
