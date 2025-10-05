"""This module define BusinessFinanceLog."""
from tortoise.fields import ForeignKeyField
from tortoise.models import Model

from aibackend.revenue.models import BaseFinanceLogModel


class BusinessFinanceLog(BaseFinanceLogModel, Model):
    """Define BusinessFinanceLog model."""

    business_details = ForeignKeyField(
        "models.BusinessDetails",
        nullable=False,
        description="Business ID associated with this finance log.",
    )

    expense_category_type = ForeignKeyField(
        "models.SubCategory",
        null=True,
        description="Expense category type, if transaction type is Expense.",
    )

    class Meta:
        table = "business_business_finance_log"
        table_description = "Business Finance Log."
