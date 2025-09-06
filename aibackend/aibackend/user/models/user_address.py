"""This module defines the UserAddress model, which represents an address associated with a user."""
from uuid import UUID

from common.models import BaseAddress
from tortoise.fields import ForeignKeyField
from tortoise.models import Model


class UserAddress(BaseAddress, Model):
    """This class represents an address associated with a user."""

    user_id: UUID = ForeignKeyField(
        "user.User",
        nullable=False,
        description="User ID associated with this address.",
    )

    class Meta:
        table = "user_user_address"
        table_description = "Address associated with a user."
