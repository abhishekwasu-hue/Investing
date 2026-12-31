import logging

from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy import text

from .config import settings

settings.validate_for_runtime()  # hardened environments refuse insecure defaults
from .db import SessionLocal
from .routers import account, admin, ai, auth, catalog, factory, seller

app = FastAPI(title=settings.brand_name, docs_url=None if settings.hardened else "/docs", redoc_url=None, openapi_url=None if settings.hardened else "/openapi.json")
app.add_middleware(CORSMiddleware, allow_origins=[o for o in settings.cors_origins.split(",") if o], allow_credentials=True,
                   allow_methods=["GET", "POST", "PUT", "PATCH", "DELETE"], allow_headers=["Authorization", "Content-Type", "X-CSRF-Token", "Idempotency-Key"])


@app.middleware("http")
async def security_headers(request: Request, call_next):
    resp = await call_next(request)
    resp.headers.setdefault("X-Content-Type-Options", "nosniff")
    resp.headers.setdefault("X-Frame-Options", "DENY")
    resp.headers.setdefault("Referrer-Policy", "strict-origin-when-cross-origin")
    if request.url.path.startswith("/api/") and "cache-control" not in resp.headers:
        resp.headers["Cache-Control"] = "no-store"  # authenticated/dynamic API data must not be cached by browsers or proxies
    return resp


from fastapi.exceptions import RequestValidationError  # noqa: E402
from fastapi.responses import JSONResponse  # noqa: E402


from sqlalchemy.exc import TimeoutError as PoolTimeout  # noqa: E402


@app.exception_handler(PoolTimeout)
async def pool_busy(request: Request, exc: PoolTimeout):
    """Database pool exhausted: tell the client to retry shortly instead of returning an opaque 500."""
    return JSONResponse(status_code=503, content={"detail": "The service is busy. Please retry in a moment."}, headers={"Retry-After": "2"})


from sqlalchemy.exc import DataError, IntegrityError  # noqa: E402


@app.exception_handler(DataError)
async def bad_data(request: Request, exc: DataError):
    """The database refused a value (NUL byte, text longer than its column, number out of range): a client error, not a server fault."""
    return JSONResponse(status_code=422, content={"detail": "A submitted value is too long, out of range or contains invalid characters."})


@app.exception_handler(IntegrityError)
async def conflict(request: Request, exc: IntegrityError):
    """A uniqueness/reference rule was violated (duplicate code, unknown id, concurrent identical request)."""
    logging.getLogger("amw").warning("integrity conflict on %s %s: %s", request.method, request.url.path, type(exc.orig).__name__)
    return JSONResponse(status_code=409, content={"detail": "This conflicts with existing data. Reload and try again."})


@app.exception_handler(RequestValidationError)
async def validation_handler(request: Request, exc: RequestValidationError):
    """Return field paths and messages only — never echo submitted values (they may be passwords or tokens)."""
    return JSONResponse(status_code=422, content={"detail": [{"loc": e.get("loc"), "msg": e.get("msg"), "type": e.get("type")} for e in exc.errors()]})


for r in (auth.router, catalog.router, account.router, seller.router, admin.router, ai.router, factory.router):
    app.include_router(r)


@app.get("/healthz")
def healthz():
    with SessionLocal() as db:
        db.execute(text("select 1"))
    return {"status": "ok"}
