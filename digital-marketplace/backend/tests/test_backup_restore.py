"""Executes scripts/backup.sh and scripts/restore.sh against real PostgreSQL and verifies data + file integrity."""
import os
import shutil
import subprocess
from pathlib import Path

import pytest
from conftest import PDF, buy, create_published
from sqlalchemy import create_engine, text

ROOT = Path(__file__).resolve().parents[2]
pytestmark = pytest.mark.skipif(not shutil.which("pg_dump"), reason="pg_dump not installed")


def test_backup_and_restore_roundtrip(client, ah, ch, category, tmp_path):
    from app.config import settings
    pid = create_published(client, ah, category)
    buy(client, ch, pid)
    url = settings.database_url.replace("+psycopg", "")
    env = {**os.environ, "DATABASE_URL": url, "STORAGE_ROOT": settings.storage_root, "BACKUP_DIR": str(tmp_path / "b")}
    out = subprocess.run([str(ROOT / "scripts/backup.sh")], env=env, capture_output=True, text=True)
    assert out.returncode == 0, out.stderr
    stamp = next((tmp_path / "b").glob("db-*.dump")).name[3:-5]
    admin = create_engine(url.replace("+psycopg", "").replace("postgresql://", "postgresql+psycopg://"), isolation_level="AUTOCOMMIT")
    base = url.rsplit("/", 1)[0]
    with admin.connect() as c:
        c.execute(text("drop database if exists amw_restore"))
        c.execute(text("create database amw_restore"))
    renv = {**env, "TARGET_DATABASE_URL": base + "/amw_restore", "STAMP": stamp, "STORAGE_ROOT": str(tmp_path / "files")}
    res = subprocess.run([str(ROOT / "scripts/restore.sh")], env=renv, capture_output=True, text=True)
    assert res.returncode == 0, res.stderr
    eng = create_engine(base.replace("postgresql://", "postgresql+psycopg://") + "/amw_restore")
    with eng.connect() as c:
        assert c.execute(text("select count(*) from orders where status='paid'")).scalar() == 1
        assert c.execute(text("select count(*) from entitlements")).scalar() == 1
        assert c.execute(text("select count(*) from ledger_entries")).scalar() == 2
        key = c.execute(text("select storage_key from product_files")).scalar()
    assert (tmp_path / "files" / key).read_bytes() == PDF
    # corrupted backup is detected
    dump = next((tmp_path / "b").glob("db-*.dump"))
    dump.write_bytes(dump.read_bytes()[:-10] + b"corruption")
    bad = subprocess.run([str(ROOT / "scripts/restore.sh")], env=renv, capture_output=True, text=True)
    assert bad.returncode != 0
