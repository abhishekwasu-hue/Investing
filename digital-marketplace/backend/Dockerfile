FROM python:3.13-slim
ENV PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1
RUN apt-get update && apt-get install -y --no-install-recommends postgresql-client curl && rm -rf /var/lib/apt/lists/* && useradd -m app
WORKDIR /srv
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt && pip install --no-cache-dir -U "setuptools>=78.1.1" "msgpack>=1.2.3"   # base-image packages flagged by Trivy
COPY . .
RUN mkdir -p /data/private_storage && chown -R app:app /data   # a fresh named volume inherits this ownership, so the non-root API can write uploads
USER app
EXPOSE 8000
HEALTHCHECK CMD curl -fs http://localhost:8000/healthz || exit 1
CMD ["sh", "-c", "alembic upgrade head && python -c \"from app.db import SessionLocal; from app.seed import *; d=SessionLocal(); seed_core(d); seed_categories(d)\" && uvicorn app.main:app --host 0.0.0.0 --port 8000 --proxy-headers --workers ${AMW_WORKERS:-2}"]
