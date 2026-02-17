"""create customers table with full schema

Revision ID: 5eb520817677
Revises: 4720902b7637
Create Date: 2025-11-13 13:30:00.000000
"""

from alembic import op
import sqlalchemy as sa

# revision identifiers, used by Alembic.
revision = "5eb520817677"
down_revision = "4720902b7637"
branch_labels = None
depends_on = None


def upgrade() -> None:
    op.create_table(
        "customers",
        sa.Column(
            "id", sa.Integer(), primary_key=True, autoincrement=True, unique=True
        ),
        sa.Column(
            "active", sa.Boolean(), nullable=False, server_default=sa.text("TRUE")
        ),
        sa.Column("first_name", sa.String(length=50), nullable=False),
        sa.Column("last_name", sa.String(length=50), nullable=False),
        sa.Column("email", sa.String(length=100), nullable=True, unique=True),
        sa.Column("phone_number", sa.String(length=10), nullable=False, unique=True),
        sa.Column(
            "lifetime_spent",
            sa.REAL(precision=2),
            nullable=False,
            server_default="0.00",
        ),
    )


def downgrade() -> None:
    op.drop_table("customers")
