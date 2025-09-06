"""This module defines the business sub-category model."""
from typing import TYPE_CHECKING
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
    from .business_category import BusinessCategory


class BusinessSubCategory(BaseModel, SoftDeleteModel, TimestampModel, table=True):
    """Define business category table."""

    __tablename__ = ModelPrefixRegistry.resolve(__name__, "business_sub_category")
    __table_args__ = {
        "comment": "Business sub-category for the business/business details."
    }

    category_name: str = Field(
        max_length=BaseCharLengths.CHAR_LEN_20,
        nullable=False,
        description=_("Business sub-category name."),
    )
    description: str = Field(
        nullable=True,
        description=_("Business sub-category description."),
    )
    business_category_id: UUID = Field(
        foreign_key=ModelPrefixRegistry.resolve(__name__, "business_category") + ".id",
        nullable=False,
        description=_("Business sub-category ID."),
    )
    business_category: "BusinessCategory" = Relationship(
        back_populates="business_sub_category"
    )
