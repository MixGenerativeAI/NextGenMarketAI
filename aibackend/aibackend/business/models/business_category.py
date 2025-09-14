"""This module defines the business category model."""
from tortoise.fields import CharField, TextField
from tortoise.models import Model

from aibackend.common.models import (
    BaseCharLengths,
    BaseModel,
    SoftDeleteModel,
    TimestampModel,
)


class BusinessCategory(BaseModel, SoftDeleteModel, TimestampModel, Model):
    """Define business category table."""

    category_name: str = CharField(
        max_length=BaseCharLengths.CHAR_LEN_20,
        nullable=False,
        unique=True,
        description="Business category name.",
    )
    description: str = TextField(
        nullable=True,
        description="Business category description.",
    )

    class Meta:
        table = "business_business_category"
        table_description = "Business category for the business/business details."
