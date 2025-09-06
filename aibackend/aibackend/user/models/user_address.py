"""This module defines the UserAddress model, which represents an address associated with a user."""
from typing import TYPE_CHECKING
from uuid import UUID

from fastapi_babel import lazy_gettext as _
from sqlmodel import Field, Relationship

from aibackend.common.models import BaseAddress
from aibackend.common.utils import ModelPrefixRegistry

if TYPE_CHECKING:
    from user.models import User


class UserAddress(BaseAddress, table=True):
    """This class represents an address associated with a user."""

    __tablename__ = ModelPrefixRegistry.resolve(__name__, "user_address")
    __table_args__ = {"comment": "Address associated with a user."}

    user_id: UUID = Field(
        foreign_key=ModelPrefixRegistry.resolve(__name__, "user") + ".id",
        nullable=False,
        description=_("User ID associated with this address."),
    )
    user: "User" = Relationship(back_populates="user_address")
