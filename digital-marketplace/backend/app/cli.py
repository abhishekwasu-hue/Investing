"""python -m app.cli <command>: init-db | create-admin EMAIL ROLE | reset-mfa EMAIL | scan-pending | import-factory DIR | import-factory-set EBOOKS_DIR"""
import getpass
import json
import sys

from . import models as m
from .db import Base, SessionLocal, engine
from .security import hash_password
from .seed import seed_categories, seed_core


def main():
    cmd = sys.argv[1] if len(sys.argv) > 1 else ""
    with SessionLocal() as db:
        if cmd == "init-db":  # dev convenience; production uses `alembic upgrade head`
            Base.metadata.create_all(engine)
            seed_core(db)
            print("categories seeded:", seed_categories(db))
        elif cmd == "create-admin":
            email, role = sys.argv[2].lower(), (sys.argv[3] if len(sys.argv) > 3 else "super_admin")
            pw = getpass.getpass("Password (min 12 chars): ")
            assert len(pw) >= 12
            seed_core(db)
            db.add(m.User(email=email, password_hash=hash_password(pw), role=role))
            db.commit()
            print("created", email, role, "- enroll MFA on first login (required for privileged roles)")
        elif cmd == "reset-mfa":  # staff member lost the authenticator: they enrol again at next login (run on the server only)
            from .audit import audit
            u = db.query(m.User).filter_by(email=sys.argv[2].lower()).one()
            u.mfa_enabled, u.mfa_secret, u.token_version = False, None, u.token_version + 1
            audit(db, None, "auth.mfa_reset_cli", "user", u.id)
            db.commit()
            print("MFA reset for", u.email)
        elif cmd == "import-factory":
            from .services import factory as fs
            root = sys.argv[2]
            mf = json.load(open(f"{root}/manifest.json"))
            print(fs.import_package(db, mf, fs.dir_loader(root), None))
        elif cmd == "scan-pending":  # cron/manual: rescan every non-clean, non-infected file (e.g. after the scanner was down or signatures updated)
            from .routers.admin import _rescan
            n = 0
            for f in db.query(m.ProductFile).filter(m.ProductFile.scan_status.in_(["pending", "unscanned"])):
                _rescan(db, f, None)
                n += 1
            db.commit()
            print("rescanned", n, "files;", "still not clean:", db.query(m.ProductFile).filter(m.ProductFile.scan_status != "clean").count())
        elif cmd == "import-factory-set":
            from .services.factory_adapter import import_book_set
            import pprint
            pprint.pprint(import_book_set(db, sys.argv[2]))
        else:
            print(__doc__)


if __name__ == "__main__":
    main()
