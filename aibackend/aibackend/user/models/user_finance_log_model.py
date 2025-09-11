"""This module define UserFinanceLog."""
from uuid import UUID

from tortoise.fields import ForeignKeyField
from tortoise.models import Model

from aibackend.revenue.models import BaseFinanceLogModel


class UserFinanceLog(BaseFinanceLogModel, Model):
    """Define UserFinanceLog model."""

    user_id: UUID = ForeignKeyField(
        "models.User",
        nullable=False,
        description="User ID associated with this finance log.",
    )

    class Meta:
        table = "user_user_finance_log"
        table_description = "User Finance Log of individual user."
