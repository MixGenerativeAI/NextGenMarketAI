"""This module defines the BusinessDetails model, which represents business details associated with a user if the user type is Business."""
from typing import Optional

from tortoise.fields import CharField, ForeignKeyField
from tortoise.models import Model

from aibackend.common.models import (
    BaseCharLengths,
    BaseModel,
    SoftDeleteModel,
    TimestampModel,
)


class BusinessDetails(BaseModel, SoftDeleteModel, TimestampModel, Model):
    """This class represents business details associated with a user if the user type is Business."""

    business_name: str = CharField(
        max_length=BaseCharLengths.CHAR_LEN_50,
        nullable=False,
        description="Business name.",
    )
    user = ForeignKeyField(
        "user.User",
        nullable=False,
        description="User ID who owns this business.",
    )
    business_category = ForeignKeyField(
        "business.BusinessCategory",
        nullable=False,
        description="Business category associated with this business.",
    )
    business_sub_category = ForeignKeyField(
        "business.BusinessSubCategory",
        nullable=False,
        description="Business associated with this subcategory.",
    )
    business_url: Optional[str] = CharField(
        max_length=BaseCharLengths.CHAR_LEN_75,
        nullable=True,
        description="Business website URL.",
    )

    class Meta:
        """Meta class definition."""

        table = "business_business_details"
        table_description = (
            "Business details associated with a user if user type is Business."
        )
