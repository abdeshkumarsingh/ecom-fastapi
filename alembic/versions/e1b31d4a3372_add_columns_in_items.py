"""add columns in items

Revision ID: e1b31d4a3372
Revises: dab2ad276f26
Create Date: 2025-10-26 01:47:08.370768

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'e1b31d4a3372'
down_revision: Union[str, Sequence[str], None] = 'dab2ad276f26'
branch_labels: Union[str, Sequence[str], None] = ('added remaing col in items',)
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    
    pass


def downgrade() -> None:
    """Downgrade schema."""
    pass
