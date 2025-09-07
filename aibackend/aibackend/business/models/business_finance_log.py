"""This module define BusinessFinanceLog."""
from tortoise.fields import ForeignKeyField
from tortoise.models import Model

from aibackend.revenue.models import BaseFinanceLogModel


class BusinessFinanceLog(BaseFinanceLogModel, Model):
    """Define BusinessFinanceLog model."""

    business_details_id = ForeignKeyField(
        "business.BusinessDetails",
        nullable=False,
        description="Business ID associated with this finance log.",
    )

    class Meta:
        table = "business_business_finance_log"
        table_description = "Business Finance Log."
