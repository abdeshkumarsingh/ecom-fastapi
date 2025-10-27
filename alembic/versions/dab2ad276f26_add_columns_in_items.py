"""add columns in items

Revision ID: dab2ad276f26
Revises: fc500a219ac4
Create Date: 2025-10-26 01:17:41.814699

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'dab2ad276f26'
down_revision: Union[str, Sequence[str], None] = 'fc500a219ac4'
branch_labels: Union[str, Sequence[str], None] = ('added 2 col in items',)
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    op.add_column('items', sa.Column('price', sa.Float(), nullable=False, server_default='0'))
    op.add_column('items', sa.Column('published', sa.Boolean(), nullable=False, server_default='FALSE'))
    pass


def downgrade() -> None:
    """Downgrade schema."""
    op.drop_column('items', 'price')
    op.drop_column('items', 'published')
    pass
