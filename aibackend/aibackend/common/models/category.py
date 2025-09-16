"""This module defines the business/expense category model."""
from tortoise.fields import CharField, TextField
from tortoise.models import Model

from . import BaseCharLengths
from .base_model import BaseModel
from .soft_delete_model import SoftDeleteModel
from .timestamp_model import TimestampModel


class Category(BaseModel, SoftDeleteModel, TimestampModel, Model):
    """Define business/expense category table."""

    category_name: str = CharField(
        max_length=BaseCharLengths.CHAR_LEN_20,
        nullable=False,
        unique=True,
        description="Business/Expense category name.",
    )
    description: str = TextField(
        nullable=True,
        description="Business/Expense category description.",
    )

    class Meta:
        table = "common_category"
        table_description = "Category for the business/expense details."
