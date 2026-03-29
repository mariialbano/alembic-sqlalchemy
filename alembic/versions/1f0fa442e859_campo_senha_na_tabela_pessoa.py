"""campo senha na tabela pessoa

Revision ID: 1f0fa442e859
Revises: 8b1fbf94150b
Create Date: 2026-03-22 22:57:06.761128

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '1f0fa442e859'
down_revision: Union[str, Sequence[str], None] = '8b1fbf94150b'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    op.add_column('pessoa', sa.Column('senha', sa.String(length=50), nullable=False))


def downgrade() -> None:
    """Downgrade schema."""
    op.drop_column('pessoa', 'senha')
