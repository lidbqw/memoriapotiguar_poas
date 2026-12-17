"""descricao da alteração

Revision ID: 19b13845806c
Revises: 20261118_0001
Create Date: 2026-12-13 14:03:12.893565
"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


revision: str = '19b13845806c'
down_revision: Union[str, None] = '20261118_0001'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    pass


def downgrade() -> None:
    pass
