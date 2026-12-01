from alembic import context

from app import models  # noqa: F401
from app.config import settings
from app.db import Base, engine

target_metadata = Base.metadata


def include_object(obj, name, type_, reflected, compare_to):
    # expression GIN index is managed by raw SQL in migration 0003 (not declarable in metadata portably)
    return not (type_ == "index" and name == "ix_products_fts")


def run_migrations_online():
    with engine.connect() as conn:
        context.configure(connection=conn, target_metadata=target_metadata, compare_type=True, include_object=include_object)
        with context.begin_transaction():
            context.run_migrations()


def run_migrations_offline():
    context.configure(url=settings.database_url, target_metadata=target_metadata, literal_binds=True)
    with context.begin_transaction():
        context.run_migrations()


if context.is_offline_mode():
    run_migrations_offline()
else:
    run_migrations_online()
