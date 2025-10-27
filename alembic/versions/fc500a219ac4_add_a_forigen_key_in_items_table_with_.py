"""add a forigen key in items table with user

Revision ID: fc500a219ac4
Revises: 33ed8d46afd2
Create Date: 2025-10-26 01:11:42.197810

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'fc500a219ac4'
down_revision: Union[str, Sequence[str], None] = '33ed8d46afd2'
branch_labels: Union[str, Sequence[str], None] = ('forigen key added to items table',)
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    op.add_column('items', sa.Column('created_by', sa.Integer(), nullable=False))
    op.create_foreign_key('items_users_fk', source_table='items', referent_table='users', local_cols=['created_by'], remote_cols=['id'], ondelete='CASCADE')
    pass


def downgrade() -> None:
    """Downgrade schema."""
    op.drop_constraint('items_users_fk', table_name='items')
    op.drop_column('items', 'created_by')
    pass
