"""This module define BusinessFinanceLog."""
from typing import TYPE_CHECKING
from uuid import UUID

from fastapi_babel import lazy_gettext as _
from sqlmodel import Field, Relationship

from aibackend.common.utils import ModelPrefixRegistry
from aibackend.revenue.models import BaseFinanceLogModel

if TYPE_CHECKING:
    from .business_details import BusinessDetails


class BusinessFinanceLog(BaseFinanceLogModel, table=True):
    """Define BusinessFinanceLog model."""

    __tablename__ = ModelPrefixRegistry.resolve(__name__, "business_finance_log")
    __table_args__ = {"comment": "Business Finance Log."}

    business_details_id: UUID = Field(
        foreign_key=ModelPrefixRegistry.resolve(__name__, "business_details") + ".id",
        nullable=False,
        description=_("Business ID associated with this finance log."),
    )
    business_details: "BusinessDetails" = Relationship(
        back_populates="business_finance_log"
    )
