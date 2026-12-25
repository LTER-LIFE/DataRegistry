"""create research site tables

Revision ID: 5f19729f3d72
Revises: 251acb193b99
Create Date: 2026-12-25 17:30:59.242337

"""
from collections.abc import Sequence

import sqlalchemy as sa

from alembic import op

# revision identifiers, used by Alembic.
revision: str = '5f19729f3d72'
down_revision: str | None = '251acb193b99'
branch_labels: str | Sequence[str] | None = None
depends_on: str | Sequence[str] | None = None


def upgrade() -> None:
    op.create_table(
        "ResearchSite",
        sa.Column("id", sa.Integer(), nullable=False),
        sa.Column("submitted_at", sa.DateTime(), nullable=False),
        sa.Column("modified_at", sa.DateTime(), nullable=False),
        sa.Column("name", sa.String(length=255), nullable=False),
        sa.Column("description", sa.Text(), nullable=False),
        sa.Column("scientific_purpose", sa.Text(), nullable=False),
        sa.Column("funding", sa.Text(), nullable=True),
        sa.Column("established_at", sa.DateTime(), nullable=False),
        sa.Column("closed_at", sa.DateTime(), nullable=True),
        sa.Column("land_owner", sa.String(length=255), nullable=False),
        sa.Column("management", sa.Text(), nullable=True),
        sa.Column("accessibility", sa.Text(), nullable=True),
        sa.Column("operation", sa.Text(), nullable=True),
        sa.Column("study_design", sa.Text(), nullable=True),
        sa.Column("has_permanent_power_supply", sa.Boolean(), nullable=True),
        sa.Column("shelter", sa.Text(), nullable=True),
        sa.Column("equipment", sa.Text(), nullable=True),
        sa.PrimaryKeyConstraint("id"),
    )

    op.create_table(
        "ResearchSiteNetwork",
        sa.Column("id", sa.Integer(), nullable=False),
        sa.Column("name", sa.String(length=255), nullable=False),
        sa.Column("research_site_id", sa.Integer(), nullable=False),
        sa.ForeignKeyConstraint(["research_site_id"],["ResearchSite.id"]),
        sa.PrimaryKeyConstraint("id"),
    )


def downgrade() -> None:
    op.drop_table("ResearchSiteNetwork")
    op.drop_table("ResearchSite")
