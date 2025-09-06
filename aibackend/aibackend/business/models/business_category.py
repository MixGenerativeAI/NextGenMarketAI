"""This module defines the business category model."""
from typing import TYPE_CHECKING, List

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
    from .business_subcategory import BusinessSubCategory


class BusinessCategory(BaseModel, SoftDeleteModel, TimestampModel, table=True):
    """Define business category table."""

    __tablename__ = ModelPrefixRegistry.resolve(__name__, "business_category")
    __table_args__ = {"comment": "Business category for the business/business details."}

    category_name: str = Field(
        max_length=BaseCharLengths.CHAR_LEN_20,
        nullable=False,
        description=_("Business category name."),
    )
    description: str = Field(
        nullable=True,
        description=_("Business category description."),
    )
    business_sub_category: List["BusinessSubCategory"] = Relationship(
        back_populates="business_category"
    )
