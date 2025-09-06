"""This module defines the BusinessDetails model, which represents business details associated with a user if the user type is Business."""
from typing import TYPE_CHECKING, List, Optional
from uuid import UUID

from fastapi_babel import lazy_gettext as _
from sqlmodel import Field, Relationship

from aibackend.common.models import (
    BaseCharLengths,
    BaseModel,
    SoftDeleteModel,
    TimestampModel,
)
from aibackend.common.utils import ModelPrefixRegistry

if TYPE_CHECKING:
    from user.models import User

    from .business_address import BusinessAddress
    from .business_finance_log import BusinessFinanceLog


class BusinessDetails(BaseModel, SoftDeleteModel, TimestampModel, table=True):
    """This class represents business details associated with a user if the user type is Business."""

    __tablename__ = ModelPrefixRegistry.resolve(__name__, "business_details")
    __table_args__ = {
        "comment": "Business details associated with a user if user type is Business."
    }

    business_name: str = Field(
        max_length=BaseCharLengths.CHAR_LEN_50,
        nullable=False,
        description=_("Business name."),
    )
    user_id: UUID = Field(
        foreign_key=ModelPrefixRegistry.resolve("aibackend.user.models.user", "user")
        + ".id",
        nullable=False,
        description=_("User ID who owns this business."),
    )
    user: "User" = Relationship(back_populates="business_details")
    business_address: List["BusinessAddress"] = Relationship(
        back_populates="business_details"
    )
    business_finance_log: List["BusinessFinanceLog"] = Relationship(
        back_populates="business_details"
    )
    business_category: UUID = Field(
        foreign_key=ModelPrefixRegistry.resolve(__name__, "business_category") + ".id",
        nullable=False,
        description=_("Business category associated with this business."),
    )
    business_sub_category: UUID = Field(
        foreign_key=ModelPrefixRegistry.resolve(__name__, "business_sub_category")
        + ".id",
        nullable=False,
        description=_("Business associated with this subcategory."),
    )
    business_url: Optional[str] = Field(
        max_length=BaseCharLengths.CHAR_LEN_75,
        nullable=True,
        description=_("Business website URL."),
    )
