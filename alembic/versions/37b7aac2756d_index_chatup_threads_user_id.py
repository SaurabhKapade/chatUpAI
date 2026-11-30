"""index_chatup_threads_user_id

Revision ID: 37b7aac2756d
Revises: 9549023c4a52
Create Date: 2026-11-30 12:31:11.854297

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '37b7aac2756d'
down_revision: Union[str, Sequence[str], None] = '9549023c4a52'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    op.create_index(
        "ix_chatup_threads_user_id",
        "chatup_threads",
        ["user_id"],
    )


def downgrade() -> None:
    """Downgrade schema."""
    op.drop_index("ix_chatup_threads_user_id", table_name="chatup_threads")
