import os
import tempfile

os.environ.setdefault("AMW_DATABASE_URL", "postgresql+psycopg://amw:amw@localhost:5432/amw_test")
os.environ["AMW_ENV"] = "test"
os.environ["AMW_STORAGE_ROOT"] = tempfile.mkdtemp(prefix="amw_store_")
os.environ["AMW_RATE_LIMIT_PER_MINUTE"] = "1000"

import pytest  # noqa: E402
from fastapi.testclient import TestClient  # noqa: E402
from sqlalchemy import text  # noqa: E402

from app import models as m  # noqa: E402
from app.db import Base, SessionLocal, engine  # noqa: E402
from app.main import app  # noqa: E402
from app.security import hash_password, make_token, reset_rate_limits  # noqa: E402
from app.seed import seed_categories, seed_core  # noqa: E402

PDF = b"%PDF-1.4\n" + b"x" * 200


@pytest.fixture(scope="session", autouse=True)
def _schema():
    Base.metadata.drop_all(engine)
    Base.metadata.create_all(engine)
    yield


@pytest.fixture(autouse=True)
def clean_db():
    # wait until both mail workers are idle: an e-mail of the previous test still being logged would deadlock with TRUNCATE
    from threading import Barrier
    from app import mailer
    gate = Barrier(mailer._pool._max_workers, timeout=30)
    for f in [mailer._pool.submit(gate.wait) for _ in range(mailer._pool._max_workers)]:
        f.result()
    with engine.begin() as c:
        names = ", ".join(f'"{t.name}"' for t in Base.metadata.sorted_tables)
        c.execute(text(f"TRUNCATE {names} RESTART IDENTITY CASCADE"))
    with SessionLocal() as db:
        seed_core(db)
        seed_categories(db)
    reset_rate_limits()
    yield


@pytest.fixture
def client():
    return TestClient(app)


@pytest.fixture
def db():
    with SessionLocal() as s:
        yield s


def mk_user(db, email, role="customer", password="correct-horse-battery"):
    u = m.User(email=email, password_hash=hash_password(password), role=role, display_name=email.split("@")[0])
    db.add(u)
    db.commit()
    return u


def auth(u, mfa=True):
    return {"Authorization": f"Bearer {make_token(u.id, u.token_version, mfa)}"}


@pytest.fixture
def admin(db):
    return mk_user(db, "root@example.com", "super_admin")


@pytest.fixture
def ah(admin):
    return auth(admin)


@pytest.fixture
def customer(db):
    return mk_user(db, "buyer@example.com")


@pytest.fixture
def ch(customer):
    return auth(customer)


@pytest.fixture
def category(db):
    return db.query(m.Category).filter_by(slug="ebooks").first()


def create_published(client, ah, category, title="Practical AI Handbook", inr=49900, usd=599, files=None):
    """Creates a first-party product through the admin API and publishes it via the real workflow."""
    r = client.post("/api/admin/products", headers=ah, json={
        "title": title, "author": "Test Author", "description": "A real description " * 10, "category_id": category.id,
        "prices": [{"currency": "INR", "amount_minor": inr}, {"currency": "USD", "amount_minor": usd}]})
    assert r.status_code == 201, r.text
    pid = r.json()["id"]
    for name, data in (files or [("book.pdf", PDF)]):
        r = client.post(f"/api/admin/products/{pid}/files", headers=ah, data={"version": "1.0"}, files={"file": (name, data)})
        assert r.status_code == 201, r.text
    for step in ("submit", "approve", "publish"):
        r = client.post(f"/api/admin/products/{pid}/{step}", headers=ah)
        assert r.status_code == 200, (step, r.text)
    return pid


def buy(client, ch, pid, currency="INR", outcome="success", coupon=None):
    assert client.post("/api/cart", headers=ch, json={"product_id": pid}).status_code == 201
    r = client.post("/api/checkout", headers=ch, json={"currency": currency, "coupon_code": coupon})
    assert r.status_code == 201, r.text
    o = r.json()
    if o["status"] == "pending":
        pr = client.post(f"/api/payments/sandbox/{o['payment']['provider_order_id']}/{outcome}", headers=ch)
        assert pr.status_code == 200, pr.text
    return o


def clear_item_blockers(client, ah, db, bundle_id):
    """TEST database only: the owner clears the blockers of every title in a set (publishing a set with a blocked title is refused)."""
    r = client.post(f"/api/admin/products/{bundle_id}/publish", headers=ah)
    assert r.status_code == 409 and r.json()["detail"]["publication_blocked"]
    for b in db.query(m.BundleItem).filter_by(bundle_id=bundle_id):
        bl = client.get(f"/api/admin/products/{b.item_id}", headers=ah).json()["attributes"].get("publication_blockers") or []
        if bl:
            assert client.post(f"/api/admin/products/{b.item_id}/blockers/clear", headers=ah, json={"clear": bl}).status_code == 200
