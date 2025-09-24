"""This module defines the BusinessDetails model, which represents business details associated with a user if the user type is Business."""
from typing import TYPE_CHECKING, Optional

from tortoise.fields import CharField, DatetimeField, FloatField, ForeignKeyField
from tortoise.models import Model

from aibackend.common.models import (
    BaseCharLengths,
    BaseModel,
    SoftDeleteModel,
    TimestampModel,
)

if TYPE_CHECKING:
    from datetime import datetime


class BusinessDetails(BaseModel, SoftDeleteModel, TimestampModel, Model):
    """This class represents business details associated with a user if the user type is Business."""

    business_name: str = CharField(
        max_length=BaseCharLengths.CHAR_LEN_50,
        nullable=False,
        description="Business name.",
    )
    user = ForeignKeyField(
        "models.User",
        nullable=False,
        description="User ID who owns this business.",
    )
    category = ForeignKeyField(
        "models.Category",
        nullable=False,
        description="Business category associated with this business.",
    )
    sub_category = ForeignKeyField(
        "models.SubCategory",
        nullable=False,
        description="Business associated with this subcategory.",
    )
    business_url: Optional[str] = CharField(
        max_length=BaseCharLengths.CHAR_LEN_75,
        nullable=True,
        description="Business website URL.",
    )

    established_at: "datetime" = DatetimeField(
        null=False,
        description="The date the business was established.",
    )

    rating: float = FloatField(
        null=True,
        description="The rating of the business.",
    )

    class Meta:
        """Meta class definition."""

        table = "business_business_details"
        table_description = (
            "Business details associated with a user(owner) if user type is Business."
        )
