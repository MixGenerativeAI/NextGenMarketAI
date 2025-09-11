"""This module defines the UserAddress model, which represents an address associated with a user."""
from uuid import UUID

from tortoise.fields import ForeignKeyField
from tortoise.models import Model

from aibackend.common.models import BaseAddress


class UserAddress(BaseAddress, Model):
    """This class represents an address associated with a user."""

    user_id: UUID = ForeignKeyField(
        "models.User",
        nullable=False,
        description="User ID associated with this address.",
    )

    class Meta:
        table = "user_user_address"
        table_description = "Address associated with a user."
