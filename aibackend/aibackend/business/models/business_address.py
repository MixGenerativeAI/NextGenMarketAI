"""This module defines the BusinessAddress model, which extends the BaseAddress model."""
from typing import TYPE_CHECKING
from uuid import UUID

from fastapi_babel import lazy_gettext as _
from sqlmodel import Field, Relationship

from aibackend.common.models import BaseAddress
from aibackend.common.utils import ModelPrefixRegistry

if TYPE_CHECKING:
    from .business_details import BusinessDetails


class BusinessAddress(BaseAddress, table=True):
    """This class represents a business address associated with a business user."""

    __tablename__ = ModelPrefixRegistry.resolve(__name__, "business_address")
    __table_args__ = {"comment": "Business address associated with a business user."}

    business_details_id: UUID = Field(
        foreign_key=ModelPrefixRegistry.resolve(__name__, "business_details") + ".id",
        nullable=False,
        description=_("Business details ID associated with a user."),
    )
    business_details: "BusinessDetails" = Relationship(
        back_populates="business_address"
    )
