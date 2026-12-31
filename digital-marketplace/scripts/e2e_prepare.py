"""Prepare a throw-away E2E database: schema, taxonomy, a staff admin with MFA, and ONE clearly-labelled test fixture product.
Never run against a real database."""
import io
import os
import sys
from datetime import datetime, timezone

os.environ["AMW_DATABASE_URL"] = os.environ.get("E2E_DATABASE_URL", "postgresql+psycopg://amw:amw@localhost:5432/amw_e2e")
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "backend"))
from sqlalchemy import text  # noqa: E402
from app import models as m  # noqa: E402
from app.db import Base, SessionLocal, engine  # noqa: E402
from app.security import hash_password  # noqa: E402
from app.seed import seed_categories, seed_core  # noqa: E402
from app.services import products as ps  # noqa: E402
from pypdf import PdfWriter  # noqa: E402

with engine.begin() as c:
    c.execute(text("DROP SCHEMA public CASCADE; CREATE SCHEMA public;"))
Base.metadata.create_all(engine)
SECRET = "JBSWY3DPEHPK3PXP"
with SessionLocal() as db:
    seed_core(db)
    seed_categories(db)
    db.add(m.User(email="admin@example.com", password_hash=hash_password("e2e-admin-password"), role="super_admin", mfa_enabled=True, mfa_secret=SECRET))
    db.commit()
    w = PdfWriter()
    for _ in range(5):
        w.add_blank_page(300, 400)
    buf = io.BytesIO()
    w.write(buf)
    cat = db.query(m.Category).filter_by(slug="ebooks").one()
    p = ps.create_product(db, ps.ProductIn(title="E2E Fixture Ebook (test data)", author="Test Fixture", category_id=cat.id,
        description="This is an automated-test fixture product, not a real catalogue item. " * 4,
        prices=[ps.PriceIn(currency="INR", amount_minor=49900, compare_at_minor=69900), ps.PriceIn(currency="USD", amount_minor=599)]), None, "manual")
    ps.add_file(db, p, "fixture.pdf", buf.getvalue(), "1.0")
    ps.make_pdf_sample(db, p, 2)
    p.status, p.published_at, p.live_version = "published", datetime.now(timezone.utc), p.current_version
    db.commit()
REAL = os.environ.get("FACTORY_EBOOKS_DIR")
if REAL:  # LOCAL THROW-AWAY DB ONLY: real factory books imported as drafts, then the set is published locally so the purchase flow can be exercised
    from app.services.factory_adapter import import_book_set
    with SessionLocal() as db:
        rep = import_book_set(db, REAL, None)
        assert rep["bundle"], rep
        b = db.get(m.Product, rep["bundle"]["product_id"])
        b.attributes = {**b.attributes, "publication_blockers": []}
        b.status, b.is_featured = "published", True
        b.published_at = datetime.now(timezone.utc)
        for x in [b, *(db.get(m.Product, i.item_id) for i in db.query(m.BundleItem).filter_by(bundle_id=b.id))]:
            x.live_version = x.current_version
        db.commit()
        print("real factory set imported; bundle published in this LOCAL test DB only:", rep["bundle"])
print("e2e db ready")
