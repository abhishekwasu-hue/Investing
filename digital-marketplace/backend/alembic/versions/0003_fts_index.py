"""full-text search GIN index on products

Revision ID: 0003
Revises: 0002
"""
from alembic import op

revision = "0003"
down_revision = "0002"
branch_labels = None
depends_on = None

EXPR = "to_tsvector('simple', coalesce(title,'') || ' ' || coalesce(description,'') || ' ' || coalesce(author,''))"


def upgrade():
    op.execute(f"CREATE INDEX IF NOT EXISTS ix_products_fts ON products USING gin ({EXPR})")


def downgrade():
    op.execute("DROP INDEX IF EXISTS ix_products_fts")
