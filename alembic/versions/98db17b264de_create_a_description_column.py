"""create a description column

Revision ID: 98db17b264de
Revises: 083c4d0c8447
Create Date: 2025-10-26 00:45:42.863198

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '98db17b264de'
down_revision: Union[str, Sequence[str], None] = '083c4d0c8447'
branch_labels: Union[str, Sequence[str], None] = ('create a description column in items',)
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    op.add_column('items', sa.Column('description', sa.String(), nullable=False))
    pass


def downgrade() -> None:
    """Downgrade schema."""
    op.drop_column('items', 'description')
    pass
