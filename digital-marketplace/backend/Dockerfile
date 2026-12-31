# syntax=docker/dockerfile:1
# Multi-stage: dependencies are installed in a build stage; the runtime image carries no pip, setuptools, wheel, compilers or tests.
FROM python:3.13-slim AS build
ENV PIP_DISABLE_PIP_VERSION_CHECK=1 PIP_NO_CACHE_DIR=1
WORKDIR /srv
COPY requirements.txt .
RUN pip install --prefix=/install -r requirements.txt

# Test image (used by the dev compose file and CI only; never deployed): runtime code + tests + pytest
FROM build AS test
ENV PYTHONPATH=/install/lib/python3.13/site-packages PATH=/install/bin:$PATH PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1
RUN pip install pytest
COPY . .
RUN useradd -m app && mkdir -p /data/private_storage && chown -R app:app /data
USER app
EXPOSE 8000
CMD ["sh", "-c", "alembic upgrade head && python -c \"from app.db import SessionLocal; from app.seed import *; d=SessionLocal(); seed_core(d); seed_categories(d)\" && uvicorn app.main:app --host 0.0.0.0 --port 8000 --proxy-headers --forwarded-allow-ips='*' --workers ${AMW_WORKERS:-2}"]

# Runtime image (production and staging). The API is reachable only through the internal nginx, which overwrites X-Forwarded-For itself;
# --forwarded-allow-ips lets uvicorn use that value, so rate limits and audit logs see the real client address (not nginx's).
FROM python:3.13-slim AS runtime
ENV PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1
# 1) apply Debian security updates published since the base image was built; 2) drop pip/setuptools/wheel/ensurepip: pip vendors its own
# copies of urllib3/msgpack/setuptools which scanners flag, and nothing at runtime needs a package manager.
RUN apt-get update && apt-get -y upgrade && rm -rf /var/lib/apt/lists/* \
 && python -m pip uninstall -y pip setuptools wheel >/dev/null 2>&1 || true \
 && rm -rf /usr/local/lib/python3.13/site-packages/pip* /usr/local/lib/python3.13/ensurepip /usr/local/bin/pip* \
 && useradd -m app && mkdir -p /data/private_storage && chown -R app:app /data
WORKDIR /srv
COPY --from=build /install /usr/local
COPY app ./app
COPY alembic ./alembic
COPY alembic.ini ./
USER app
EXPOSE 8000
HEALTHCHECK --interval=15s --timeout=5s --retries=5 CMD ["python", "-c", "import urllib.request;urllib.request.urlopen('http://127.0.0.1:8000/healthz', timeout=4)"]
CMD ["sh", "-c", "alembic upgrade head && python -c \"from app.db import SessionLocal; from app.seed import *; d=SessionLocal(); seed_core(d); seed_categories(d)\" && uvicorn app.main:app --host 0.0.0.0 --port 8000 --proxy-headers --forwarded-allow-ips='*' --workers ${AMW_WORKERS:-2}"]
