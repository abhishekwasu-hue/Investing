# Performance report (measured 2026-12-01)
**Read this first.** These are controlled, same-host tests on a sandbox machine — a development container, **not** the Hostinger VPS and not production traffic. Client and server shared the same 4 vCPUs. The numbers show relative behaviour, bottlenecks and a conservative starting configuration; they are **not** a capacity guarantee. Idle memory figures elsewhere (e.g. 0.2 GB in the production package) are not capacity either.
## Environment and method
| Item | Value |
|---|---|
| Machine | 4 vCPU, 16 GB RAM, Linux container (Firecracker VM), NVMe-class disk; PostgreSQL 16.15 on the same host |
| Software | FastAPI/uvicorn (workers as stated), Next.js 16 `next start` (1 process), local-disk private storage, in-process rate limiting disabled for the test (limits raised) |
| Data | throw-away DB `amw_load`: 3,000 catalogue products, 20,000 single-purchase products, 5 × 2 MB PDF products, 120 users (synthetic; `scripts/load_test.py prepare`) |
| Load generator | `scripts/load_test.py` (asyncio + httpx), **closed loop with zero think time** — each simulated user fires the next request immediately, which is far harsher than human browsing |
| Levels | 10 / 25 / 50 / 100 simulated users, 10–12 s per level per scenario |
| Scenarios | `home` (Next.js SSR page, which calls the API), `catalog` (24-item list), `search` (full-text), `detail` (product page API), `checkout` (add to cart → order → sandbox payment → fulfilment incl. ledger/invoice/entitlements/emails), `download` (create link + stream a 2 MB PDF), `mixed` (home + list + search + detail) |
| Recorded | req/s, p50/p95/p99, error rate (HTTP ≥ 400 or exception), CPU % and RSS of the server processes (psutil), PostgreSQL connection count (`pg_stat_activity`) |
| Raw data | `research/load_results_raw.json`; script and exact parameters are in the repository. Generator CPU was not reliably recorded (reported as 0), so a share of the catalogue/search plateau (~65 req/s) may be generator-bound — treat those two rows as a lower bound |
## Results
### A. Before → after the query/pool fixes (1 uvicorn worker, 1 Next.js process)
| Scenario | Users | BEFORE req/s | BEFORE p50 ms | BEFORE p95 ms | BEFORE err | AFTER req/s | AFTER p50 ms | AFTER p95 ms | AFTER err |
|---|---|---|---|---|---|---|---|---|---|
| home | 10 | 12.8 | 747 | 958 | 0.0% | 30.9 | 300 | 491 | 0.0% |
| home | 25 | 12.0 | 1901 | 2418 | 0.0% | 33.0 | 700 | 1082 | 0.0% |
| home | 50 | 11.3 | 3829 | 4719 | 0.0% | 31.8 | 1393 | 1742 | 0.0% |
| home | 100 | 10.9 | 7491 | 8563 | 0.0% | 28.6 | 2770 | 3553 | 0.0% |
| catalog | 10 | 13.6 | 706 | 851 | 0.0% | 66.3 | 143 | 233 | 0.0% |
| catalog | 25 | 12.9 | 1785 | 2800 | 0.0% | 64.6 | 372 | 547 | 0.0% |
| catalog | 50 | 12.2 | 3446 | 5488 | 0.0% | 62.2 | 704 | 1139 | 0.0% |
| catalog | 100 | 11.4 | 7042 | 8334 | 0.0% | 51.3 | 1578 | 2385 | 0.0% |
| search | 10 | 13.1 | 743 | 864 | 0.0% | 67.4 | 140 | 229 | 0.0% |
| search | 25 | 13.0 | 1868 | 2314 | 0.0% | 65.9 | 359 | 561 | 0.0% |
| search | 50 | 12.4 | 3542 | 5376 | 0.0% | 59.1 | 743 | 1321 | 0.0% |
| search | 100 | 12.3 | 6800 | 7923 | 0.0% | 56.0 | 1481 | 2305 | 0.0% |
| detail | 10 | 38.1 | 252 | 310 | 0.0% | 73.2 | 132 | 172 | 0.0% |
| detail | 25 | 38.2 | 617 | 978 | 0.0% | 72.9 | 323 | 448 | 0.0% |
| detail | 50 | 37.1 | 1216 | 1896 | 0.0% | 67.8 | 648 | 1064 | 0.0% |
| detail | 100 | 33.2 | 2459 | 3164 | 0.0% | 60.0 | 1357 | 2053 | 0.0% |
| checkout | 10 | 56.4 | 144 | 319 | 0.0% | 59.4 | 140 | 303 | 0.0% |
| checkout | 25 | 74.4 | 270 | 653 | 24.84% | 58.9 | 334 | 752 | 0.0% |
| checkout | 50 | 3.1 | 804 | 60002 | 45.08% | 7.0 | 830 | 20669 | 10.06% |
| checkout | 100 | 1.6 | 60034 | 62037 | 100.0% | 7.6 | 10869 | 20958 | 36.09% |

### B. Final code — read paths (home = Next.js SSR page incl. its API calls)
| Scenario | Users | 2 workers: req/s | p50 ms | p95 ms | err | 4 workers: req/s | p50 ms | p95 ms | err |
|---|---|---|---|---|---|---|---|---|---|
| home | 10 | 141.5 | 61 | 91 | 0.0% | 145.7 | 60 | 115 | 0.0% |
| home | 25 | 151.2 | 143 | 216 | 0.0% | 157.1 | 140 | 199 | 0.0% |
| home | 50 | 137.7 | 265 | 981 | 0.0% | 141.9 | 275 | 1084 | 0.0% |
| home | 100 | 105.5 | 556 | 2835 | 0.0% | 113.8 | 526 | 2606 | 0.0% |
| catalog | 10 | 66.2 | 141 | 208 | 0.0% | 68.5 | 140 | 197 | 0.0% |
| catalog | 25 | 68.1 | 333 | 560 | 0.0% | 69.3 | 323 | 581 | 0.0% |
| catalog | 50 | 64.0 | 635 | 1348 | 0.0% | 62.4 | 673 | 1374 | 0.0% |
| catalog | 100 | 59.3 | 1386 | 2416 | 0.0% | 65.1 | 1283 | 2587 | 0.0% |
| search | 10 | 61.6 | 152 | 218 | 0.0% | 66.9 | 144 | 188 | 0.0% |
| search | 25 | 62.9 | 373 | 599 | 0.0% | 71.2 | 324 | 534 | 0.0% |
| search | 50 | 65.4 | 641 | 1243 | 0.0% | 65.4 | 655 | 1290 | 0.0% |
| search | 100 | 53.6 | 1475 | 2954 | 0.0% | 58.0 | 1414 | 2769 | 0.0% |
| detail | 10 | 117.9 | 76 | 121 | 0.0% | 134.2 | 70 | 92 | 0.0% |
| detail | 25 | 113.3 | 204 | 299 | 0.0% | 177.6 | 126 | 220 | 0.0% |
| detail | 50 | 104.5 | 412 | 641 | 0.0% | 154.2 | 263 | 469 | 0.0% |
| detail | 100 | 92.2 | 805 | 1892 | 0.0% | 120.4 | 228 | 2198 | 0.0% |

### C. Final code — secure download of a 2 MB PDF (link + file) and mixed browsing
| Scenario | Users | 2 workers: req/s | p50 ms | p95 ms | err | 4 workers: req/s | p50 ms | p95 ms | err |
|---|---|---|---|---|---|---|---|---|---|
| download | 10 | 49.0 | 108 | 262 | 0.0% | 83.3 | 68 | 127 | 0.0% |
| download | 25 | 82.6 | 180 | 391 | 0.0% | 109.1 | 140 | 306 | 0.0% |
| download | 50 | 63.5 | 413 | 1034 | 0.0% | 61.6 | 436 | 1084 | 0.0% |
| download | 100 | 46.3 | 980 | 1881 | 0.0% | 78.2 | 562 | 1444 | 0.0% |
| mixed | 10 | 81.3 | 132 | 209 | 0.0% | 83.7 | 124 | 206 | 0.0% |
| mixed | 25 | 108.7 | 211 | 418 | 0.0% | 114.7 | 200 | 409 | 0.0% |
| mixed | 50 | 101.4 | 389 | 1002 | 0.0% | 106.5 | 406 | 888 | 0.0% |
| mixed | 100 | 82.8 | 1218 | 2390 | 0.0% | 82.0 | 784 | 2539 | 0.0% |

### D. Final code — checkout (cart → order → sandbox payment → fulfilment)
| Users | 2 workers: req/s | p50 | p95 | err | 4 workers: req/s | p50 | p95 | err |
|---|---|---|---|---|---|---|---|---|
| 10 | 101.1 | 88 | 165 | 0.0% | 122.7 | 73 | 122 | 0.0% |
| 25 | 114.7 | 185 | 388 | 0.0% | 170.0 | 130 | 259 | 0.0% |
| 50 | 86.4 | 428 | 1315 | 0.0% | 151.3 | 160 | 790 | 0.0% |
| 100 | 18.5 | 264 | 20209 | 15.72% | 130.5 | 557 | 1490 | 0.0% |

## What the measurements showed (bottlenecks found → fixed)
1. **N+1 queries.** The catalogue list issued **70 SQL queries per request** (categories: 26, home feed: 40). Eager loading + one memoised campaign lookup per request cut this to **4 / 2 / 6** queries. Effect at 10 users (1 worker): catalogue 13.6 → 66 req/s, search 13.1 → 67 req/s, p50 706 → 143 ms (table A).
2. **Database-pool deadlock under checkout load.** Each order sent two e-mails and each e-mail log opened a *second* database connection while the request still held its own; with a pool of 15 and 40 request threads this stalled and returned HTTP 500 after 30 s (50+ users: 45–100 % errors). Fixed by writing e-mail logs from a background pool (request threads never hold a second connection), a larger configurable pool (`AMW_DB_POOL_SIZE`/`AMW_DB_MAX_OVERFLOW`, defaults 8 + 12 per worker), a 5 s pool timeout, and an explicit **HTTP 503 + Retry-After** instead of an opaque 500 when the pool is exhausted. Result with 4 workers: **0 % errors up to 100 users** (table D).
3. **Public home page.** Every home view made three uncached API calls. The public, non-personal reads (featured, categories, homepage text) are now cached for 10–30 s in Next.js: home 12.8 → ~140 req/s at 10 users (table B). Consequence: homepage edits and new categories appear on the home page within ≈ 10–30 s (the category page itself is live).
4. **Single worker saturates one core.** With 1 uvicorn worker CPU sits at ~100 % and p95 climbs; with a 2-worker default the 100-user checkout test still produced 15.7 % 503s, whereas **4 workers on 4 vCPUs produced none**. The container default is `AMW_WORKERS=2`; set it to the number of vCPUs your VPS can spare.
5. **Next.js is a single process.** Home reached ~125 % CPU of one core at 100 users (p95 ≈ 2.6–2.8 s). If home-page traffic becomes the limit, run a second `web` container behind the internal nginx.
6. **Missing/unreachable file on download** returned HTTP 500 in the first download run (my load DB had its files in a different directory). It now answers **503 "temporarily unavailable — your download was not counted"**, logs `file.storage_unavailable`, and does not burn the customer's quota (regression test added).
## Resource consumption observed (server side, during load)
API process tree RSS ≈ 110–140 MB (2–4 workers); Next.js RSS ≈ 160–330 MB; PostgreSQL connections peaked at **77** with 4 workers × (8 pool + 12 overflow) at 100 users — keep `workers × (pool + overflow)` below PostgreSQL `max_connections` (default 100) with headroom for backups/admin. CPU: API ~70–105 % of one core per busy worker at saturation; Next.js up to ~125 %. Download throughput reached ≈ 50–110 MB/s on local disk (2 MB files, 25 users) — storage throughput on a managed object store was **not** measured.
## Recommended starting limits (conservative; re-measure on the real VPS)
- `AMW_WORKERS` = vCPUs available to this stack (≥ 2). Production compose memory ceilings (api 768 MB, web 512 MB, db 1 GB, redis 192 MB, nginx 64 MB) are well above the memory seen here; raise the db limit if the catalogue grows.
- Pool: `AMW_DB_POOL_SIZE=8`, `AMW_DB_MAX_OVERFLOW=12` per worker; stay under `max_connections − 20`.
- Expect, on a machine like this and zero-think-time users: p95 < 1.5 s up to ≈ 50 simulated users for browse/detail/checkout; ≈ 100 users degrades to 2–3 s p95 for search/home but stays error-free with 4 workers. Real users pause between clicks, so real concurrent visitors can be a multiple of simulated zero-think users — but that multiple was **not** measured and no public-traffic capacity is claimed.
- Not tested: sustained soak (hours), spikes, Razorpay latency, managed object storage, TLS termination cost, the shared-VPS neighbours' own load (AMW Trading, BagMitra), cold caches, large catalogues beyond 23,000 products, and the real VPS CPU/disk.
## Reproduce
`python scripts/load_test.py prepare` → start API (`uvicorn app.main:app --workers N`) and `next start` → `python scripts/load_test.py run --levels 10,25,50,100 --seconds 12 --scenarios all --label <name> --out result.json`.
