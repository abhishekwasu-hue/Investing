"""live version of a product (what buyers download while a newer version is under review)

Revision ID: 0007
Revises: 0006
"""
from alembic import op
import sqlalchemy as sa


revision = '0007'
down_revision = '0006'
branch_labels = None
depends_on = None


def upgrade():
    op.add_column('products', sa.Column('live_version', sa.String(length=40), nullable=True))
    # everything that has ever been published: buyers keep receiving the version they receive today
    op.execute("update products set live_version = current_version where published_at is not null or status = 'published'")


def downgrade():
    op.drop_column('products', 'live_version')
