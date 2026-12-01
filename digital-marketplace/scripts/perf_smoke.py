"""Latency smoke test on a throw-away DB: seeds N published synthetic products (perf data only) and times key endpoints in-process."""
import os, statistics, sys, time
os.environ["AMW_DATABASE_URL"] = os.environ.get("PERF_DATABASE_URL", "postgresql+psycopg://amw:amw@localhost:5432/amw_perf")
os.environ["AMW_ENV"] = "test"
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "backend"))
from fastapi.testclient import TestClient  # noqa: E402
from sqlalchemy import text  # noqa: E402
from app import models as m  # noqa: E402
from app.db import Base, SessionLocal, engine  # noqa: E402
from app.main import app  # noqa: E402
from app.seed import seed_categories, seed_core  # noqa: E402

N = int(sys.argv[1]) if len(sys.argv) > 1 else 5000
with engine.begin() as c:
    c.execute(text("DROP SCHEMA public CASCADE; CREATE SCHEMA public;"))
import subprocess; subprocess.run(["alembic", "upgrade", "head"], check=True, cwd=os.path.join(os.path.dirname(__file__), "..", "backend"), env={**os.environ})
with SessionLocal() as db:
    seed_core(db); seed_categories(db)
    cats = [c.id for c in db.query(m.Category)]
    for i in range(N):
        p = m.Product(category_id=cats[i % len(cats)], slug=f"perf-{i}", title=f"Perf product {i} planner guide", description=f"synthetic perf data {i} " * 10, status="published", current_version="1.0")
        p.prices = [m.ProductPrice(currency="INR", amount_minor=1000 + i), m.ProductPrice(currency="USD", amount_minor=100 + i)]
        db.add(p)
    db.commit()
cl = TestClient(app)
def bench(name, path, n=100):
    ts = []
    for _ in range(n):
        t = time.perf_counter(); r = cl.get(path); ts.append((time.perf_counter() - t) * 1000); assert r.status_code == 200, (path, r.status_code)
    ts.sort(); print(f"{name:28s} p50={statistics.median(ts):7.1f}ms p95={ts[int(n*.95)-1]:7.1f}ms")
print(f"products={N}")
bench("list (24/page)", "/api/products")
bench("search q=planner", "/api/products?q=planner")
bench("category filter", "/api/products?category=ebooks")
bench("price filter", "/api/products?min_price=2000&max_price=3000")
bench("sort price_asc", "/api/products?sort=price_asc", 20)
bench("product detail", "/api/products/perf-42")
bench("featured (home)", "/api/featured")
bench("categories", "/api/categories")
