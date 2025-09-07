"""This module defines the BusinessAddress model, which extends the BaseAddress model."""
from tortoise.fields import ForeignKeyField
from tortoise.models import Model

from aibackend.common.models import BaseAddress


class BusinessAddress(BaseAddress, Model):
    """This class represents a business address associated with a business user."""

    business_details = ForeignKeyField(
        "business.BusinessDetails",
        nullable=False,
        description="Business details ID associated with a user.",
    )

    class Meta:
        table = "business_business_address"
        table_description = "Business address associated with a business user."
