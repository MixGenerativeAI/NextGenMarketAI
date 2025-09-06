"""This module define UserFinanceLog."""
from uuid import UUID

from revenue.models import BaseFinanceLogModel
from tortoise.fields import ForeignKeyField
from tortoise.models import Model


class UserFinanceLog(BaseFinanceLogModel, Model):
    """Define UserFinanceLog model."""

    user_id: UUID = ForeignKeyField(
        "user.User",
        nullable=False,
        description="User ID associated with this finance log.",
    )

    class Meta:
        table = "user_user_finance_log"
        table_description = "User Finance Log of individual user."
