"""This module defines the business/expense sub-category model."""
from tortoise.fields import CharField, ForeignKeyField, TextField
from tortoise.models import Model

from . import BaseCharLengths
from .base_model import BaseModel
from .soft_delete_model import SoftDeleteModel
from .timestamp_model import TimestampModel


class SubCategory(BaseModel, SoftDeleteModel, TimestampModel, Model):
    """Define business/expense sub-category table."""

    category_name: str = CharField(
        max_length=BaseCharLengths.CHAR_LEN_50,
        nullable=False,
        description="Business/Expense sub-category name.",
    )
    description: str = TextField(
        nullable=True,
        description="Business/Expense sub-category description.",
    )
    category = ForeignKeyField(
        "models.Category",
        nullable=False,
        description="Business/Expense category ID.",
    )

    class Meta:
        table = "common_sub_category"
        table_description = (
            "Business/expense sub-category for the business/expense details."
        )
