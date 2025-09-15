"""This module define BusinessFinanceLog."""
import datetime

from tortoise.fields import DatetimeField, ForeignKeyField
from tortoise.models import Model

from aibackend.revenue.models import BaseFinanceLogModel


class BusinessFinanceLog(BaseFinanceLogModel, Model):
    """Define BusinessFinanceLog model."""

    business_details_id = ForeignKeyField(
        "models.BusinessDetails",
        nullable=False,
        description="Business ID associated with this finance log.",
    )

    start_date: datetime.datetime = DatetimeField(
        null=False,
        description="Timestamp when the record was created.",
    )

    end_date: datetime.datetime = DatetimeField(
        null=False,
        description="Timestamp when the record was created.",
    )

    class Meta:
        table = "business_business_finance_log"
        table_description = "Business Finance Log."
