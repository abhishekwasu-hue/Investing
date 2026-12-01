"""Controlled load test (stdlib asyncio + httpx). Prepares a throw-away DB, then drives progressive concurrency levels against a RUNNING stack.
  python scripts/load_test.py prepare            # DB + synthetic data (perf data only)
  python scripts/load_test.py run --api http://127.0.0.1:8000 --web http://127.0.0.1:3000 --levels 10,25,50,100 --seconds 12 --scenarios all --label baseline
Reports p50/p95/p99, throughput, error rate, server CPU/RSS (psutil, by listening port) and PostgreSQL connection counts. Writes JSON to --out."""
import argparse, asyncio, itertools, json, os, random, statistics, subprocess, sys, time
import httpx, psutil

DB = os.environ.get("PERF_DATABASE_URL", "postgresql+psycopg://amw:amw@localhost:5432/amw_load")
os.environ["AMW_DATABASE_URL"] = DB
os.environ["AMW_ENV"] = "test"
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "backend"))
N_CATALOG, N_BUY, N_USERS = 3000, 20000, 120
_buy_counter = itertools.count(0)  # globally unique checkout product per iteration (a user can only buy a product once)


def prepare():
    from sqlalchemy import text
    from app import models as m
    from app.db import Base, SessionLocal, engine
    from app.seed import seed_categories, seed_core
    from app.services import products as ps
    with engine.begin() as c:
        c.execute(text("DROP SCHEMA public CASCADE; CREATE SCHEMA public;"))
    subprocess.run(["alembic", "upgrade", "head"], check=True, cwd=os.path.join(os.path.dirname(__file__), "..", "backend"), env={**os.environ})
    from app.security import hash_password
    with SessionLocal() as db:
        seed_core(db); seed_categories(db)
        cats = [c.id for c in db.query(m.Category)]
        pw = hash_password("load-test-password-1")
        for i in range(N_USERS):
            db.add(m.User(email=f"load{i}@example.com", password_hash=pw, role="customer"))
        for i in range(N_CATALOG + N_BUY):
            p = m.Product(category_id=cats[i % len(cats)], slug=f"perf-{i}", title=f"Perf product {i} planner guide", description=f"synthetic perf data {i} " * 10, status="published", current_version="1.0")
            p.prices = [m.ProductPrice(currency="INR", amount_minor=1000 + i % 900), m.ProductPrice(currency="USD", amount_minor=100 + i % 90)]
            db.add(p)
            if i % 2000 == 0:
                db.flush()
        db.commit()
        for i in range(5):  # real files (2 MB) for download throughput
            p = m.Product(category_id=cats[0], slug=f"perf-file-{i}", title=f"Perf file product {i}", description="file product " * 10, status="published")
            p.prices = [m.ProductPrice(currency="INR", amount_minor=100)]
            db.add(p); db.flush()
            ps.add_file(db, p, f"book{i}.pdf", b"%PDF-1.4\n" + os.urandom(2 * 1024 * 1024), "1.0")
        from app.services import bizconfig
        db.add(m.Setting(key="cfg.download.max_per_file", value={"value": 100000})); db.commit()
    print("prepared", N_CATALOG, "catalog products,", N_BUY, "checkout products, 5 x 2MB file products,", N_USERS, "users")


def pct(xs, p):
    xs = sorted(xs)
    return xs[min(len(xs) - 1, int(len(xs) * p))] if xs else 0


class Stats:
    def __init__(self):
        self.lat, self.errors, self.bytes, self.by_status = [], 0, 0, {}

    def add(self, ms, ok, status, nbytes=0):
        self.lat.append(ms); self.bytes += nbytes
        self.by_status[status] = self.by_status.get(status, 0) + 1
        if not ok:
            self.errors += 1


def proc_by_port(port):
    for c in psutil.net_connections(kind="tcp"):
        if c.status == "LISTEN" and c.laddr.port == port and c.pid:
            return psutil.Process(c.pid)
    return None


async def sampler(ports, stop, out):
    procs = {p: proc_by_port(p) for p in ports}
    for pr in procs.values():
        if pr: pr.cpu_percent(None)
    while not stop.is_set():
        await asyncio.sleep(1)
        for port, pr in procs.items():
            if not pr: continue
            try:
                kids = [pr] + pr.children(recursive=True)
                out.setdefault(port, []).append((sum(k.cpu_percent(None) for k in kids), sum(k.memory_info().rss for k in kids) / 1048576))
            except psutil.Error:
                pass
        r = subprocess.run(["psql", "-h", "localhost", "-U", "amw", "-d", "amw_load", "-Atc", "select count(*) from pg_stat_activity where datname='amw_load'"], capture_output=True, text=True, env={**os.environ, "PGPASSWORD": "amw"})
        out.setdefault("pg", []).append(int(r.stdout.strip() or 0))


async def vu(kind, i, level, api, web, deadline, st, tokens):
    h = {"Authorization": f"Bearer {tokens[i % len(tokens)]}"}
    async with httpx.AsyncClient(base_url=api, headers=h, timeout=60, limits=httpx.Limits(max_connections=4)) as c, httpx.AsyncClient(base_url=web, timeout=60) as w:
        n = 0
        async def hit(cl, method, url, **kw):
            t = time.perf_counter()
            try:
                r = await cl.request(method, url, **kw)
                ms = (time.perf_counter() - t) * 1000
                st.add(ms, r.status_code < 400, r.status_code, len(r.content))
                return r
            except Exception:  # noqa: BLE001
                st.add((time.perf_counter() - t) * 1000, False, "exc")
        while time.monotonic() < deadline:
            n += 1
            if kind == "home":
                await hit(w, "GET", "/")
            elif kind == "catalog":
                await hit(c, "GET", f"/api/products?limit=24&offset={random.randint(0, 100) * 24}")
            elif kind == "search":
                await hit(c, "GET", f"/api/products?q={random.choice(['planner', 'guide', 'perf', 'product'])}")
            elif kind == "detail":
                await hit(c, "GET", f"/api/products/perf-{random.randint(0, N_CATALOG - 1)}")
            elif kind == "checkout":
                pid = N_CATALOG + 6 + next(_buy_counter)
                if pid > N_CATALOG + N_BUY: break
                await hit(c, "POST", "/api/cart", json={"product_id": pid})
                r = await hit(c, "POST", "/api/checkout", json={"currency": "INR"}, headers={"Idempotency-Key": f"{level}-{i}-{n}-{time.time()}"})
                if r is not None and r.status_code == 201:
                    await hit(c, "POST", f"/api/payments/sandbox/{r.json()['payment']['provider_order_id']}/success")
            elif kind == "download":
                try:
                    if n == 1:
                        fid = N_CATALOG + N_BUY + 1 + (i % 5)
                        await c.post("/api/cart", json={"product_id": fid}); r = await c.post("/api/checkout", json={"currency": "INR"})
                        if r.status_code == 201: await c.post(f"/api/payments/sandbox/{r.json()['payment']['provider_order_id']}/success")
                    lib = (await c.get("/api/library")).json()
                except Exception:  # noqa: BLE001 - setup hiccup under load is itself a measured error
                    st.add(0, False, "setup_exc"); await asyncio.sleep(0.5); continue
                if not lib: break
                e = next((x for x in lib if x["files"]), None)
                if not e: break
                f = e["files"][0]
                r = await hit(c, "POST", f"/api/library/{e['entitlement_id']}/files/{f['id']}/link")
                if r is not None and r.status_code == 200:
                    await hit(c, "GET", r.json()["url"])
            elif kind == "mixed":
                await hit(w, "GET", "/"); await hit(c, "GET", "/api/products?limit=24"); await hit(c, "GET", "/api/products?q=planner")
                await hit(c, "GET", f"/api/products/perf-{random.randint(0, N_CATALOG - 1)}")


async def run_level(kind, level, seconds, api, web, tokens, ports):
    st, res, stop = Stats(), {}, asyncio.Event()
    psutil.Process().cpu_percent(None)
    samp = asyncio.create_task(sampler(ports, stop, res))
    t0 = time.monotonic(); deadline = t0 + seconds
    await asyncio.gather(*[vu(kind, i, level, api, web, deadline, st, tokens) for i in range(level)])
    el = time.monotonic() - t0; stop.set(); await samp
    gen_cpu = round(psutil.Process().cpu_percent(None))
    row = {"scenario": kind, "load_generator_cpu_pct": gen_cpu, "users": level, "requests": len(st.lat), "rps": round(len(st.lat) / el, 1), "p50_ms": round(statistics.median(st.lat), 1) if st.lat else None,
           "p95_ms": round(pct(st.lat, .95), 1), "p99_ms": round(pct(st.lat, .99), 1), "error_rate_pct": round(100 * st.errors / max(1, len(st.lat)), 2),
           "statuses": st.by_status, "mb_per_s": round(st.bytes / 1048576 / el, 1)}
    for port, series in res.items():
        if port == "pg":
            row["pg_connections_max"] = max(series) if series else None
        elif series:
            row[f"port{port}_cpu_pct_max"] = round(max(s[0] for s in series)); row[f"port{port}_rss_mb_max"] = round(max(s[1] for s in series))
    return row


def tokens_for(n):
    from app import models as m
    from app.db import SessionLocal
    from app.security import make_token
    with SessionLocal() as db:
        return [make_token(u.id, u.token_version, False, 600) for u in db.query(m.User).order_by(m.User.id).limit(n)]


async def main(a):
    toks = tokens_for(N_USERS)
    ports = [int(x) for x in a.ports.split(",")]
    kinds = ["home", "catalog", "search", "detail", "checkout", "download", "mixed"] if a.scenarios == "all" else a.scenarios.split(",")
    rows = []
    for kind in kinds:
        for lv in [int(x) for x in a.levels.split(",")]:
            row = await run_level(kind, lv, a.seconds, a.api, a.web, toks, ports)
            rows.append(row); print(json.dumps(row), flush=True)
    json.dump({"label": a.label, "env": {"cpus": psutil.cpu_count(), "ram_gb": round(psutil.virtual_memory().total / 2**30, 1)}, "rows": rows}, open(a.out, "w"), indent=1)

if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("cmd", choices=["prepare", "run"]); ap.add_argument("--api", default="http://127.0.0.1:8000"); ap.add_argument("--web", default="http://127.0.0.1:3000")
    ap.add_argument("--levels", default="10,25,50,100"); ap.add_argument("--seconds", type=int, default=12); ap.add_argument("--scenarios", default="all"); ap.add_argument("--ports", default="8000,3000")
    ap.add_argument("--label", default="run"); ap.add_argument("--out", default="/tmp/load_result.json")
    a = ap.parse_args()
    prepare() if a.cmd == "prepare" else asyncio.run(main(a))
