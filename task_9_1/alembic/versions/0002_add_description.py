"""add description column to products

Revision ID: 0002_add_description
Revises: 0001_create_products
Create Date: 2025-01-01 00:01:00.000000

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


revision: str = "0002_add_description"
down_revision: Union[str, None] = "0001_create_products"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    # SQLite не поддерживает добавление NOT NULL колонки без значения по умолчанию
    # для уже существующих строк. Поэтому: добавляем со server_default,
    # затем (опционально) убираем дефолт.
    with op.batch_alter_table("products") as batch_op:
        batch_op.add_column(
            sa.Column(
                "description",
                sa.String(),
                nullable=False,
                server_default="",
            )
        )

    # Снимаем server_default, оставляя ограничение NOT NULL.
    with op.batch_alter_table("products") as batch_op:
        batch_op.alter_column(
            "description", server_default=None, existing_nullable=False
        )


def downgrade() -> None:
    with op.batch_alter_table("products") as batch_op:
        batch_op.drop_column("description")
