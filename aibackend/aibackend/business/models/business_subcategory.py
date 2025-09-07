"""This module defines the business sub-category model."""
from tortoise.fields import CharField, ForeignKeyField, TextField
from tortoise.models import Model

from aibackend.common.models import (
    BaseCharLengths,
    BaseModel,
    SoftDeleteModel,
    TimestampModel,
)


class BusinessSubCategory(BaseModel, SoftDeleteModel, TimestampModel, Model):
    """Define business category table."""

    category_name: str = CharField(
        max_length=BaseCharLengths.CHAR_LEN_20,
        nullable=False,
        description="Business sub-category name.",
    )
    description: str = TextField(
        nullable=True,
        description="Business sub-category description.",
    )
    business_category = ForeignKeyField(
        "business.BusinessCategory",
        nullable=False,
        description="Business sub-category ID.",
    )

    class Meta:
        table = "business_business_sub_category"
        table_description = "Business sub-category for the business/business details."
