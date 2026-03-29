"""primeira

Revision ID: 8b1fbf94150b
Revises: 
Create Date: 2026-03-20 23:23:11.851454

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '8b1fbf94150b'
down_revision: Union[str, Sequence[str], None] = None
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.create_table(
        'pessoa',
        sa.Column('id', sa.Integer, primary_key=True),
        sa.Column('name', sa.String(length=50), nullable=False)
    )


def downgrade() -> None:
    op.drop_table(
        'pessoa'
    )
