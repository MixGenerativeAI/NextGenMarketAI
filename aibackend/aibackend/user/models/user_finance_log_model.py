"""This module define UserFinanceLog."""
from typing import TYPE_CHECKING
from uuid import UUID

from fastapi_babel import lazy_gettext as _
from sqlmodel import Field, Relationship

from aibackend.common.utils import ModelPrefixRegistry
from aibackend.revenue.models import BaseFinanceLogModel

if TYPE_CHECKING:
    from .user import User


class UserFinanceLog(BaseFinanceLogModel, table=True):
    """Define UserFinanceLog model."""

    __tablename__ = ModelPrefixRegistry.resolve(__name__, "user_finance_log")
    __table_args__ = {"comment": "User Finance Log of individual user."}

    user_id: UUID = Field(
        foreign_key=ModelPrefixRegistry.resolve(__name__, "user") + ".id",
        nullable=False,
        description=_("User ID associated with this finance log."),
    )
    user: "User" = Relationship(back_populates="user_finance_log")
