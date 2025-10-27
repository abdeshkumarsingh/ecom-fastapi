"""create items table

Revision ID: 083c4d0c8447
Revises: 
Create Date: 2025-10-25 19:53:42.276554

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '083c4d0c8447'
down_revision: Union[str, Sequence[str], None] = None
branch_labels: Union[str, Sequence[str], None] = ('first branch label',)
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    op.create_table('items', sa.Column('id', sa.Integer(), nullable=False, primary_key=True), 
                    sa.Column('name', sa.String(), nullable=False),)
    pass


def downgrade() -> None:
    """Downgrade schema."""
    op.drop_table('items')
    pass
