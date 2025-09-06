"""This module define BaseFinanceLog."""
from decimal import Decimal

from fastapi_babel import lazy_gettext as _
from sqlmodel import Field

from aibackend.common.models import BaseModel, SoftDeleteModel, TimestampModel
from aibackend.revenue.enums import DurationType, TransactionType


class BaseFinanceLogModel(BaseModel, SoftDeleteModel, TimestampModel):
    """Define BaseFinanceLogModel."""

    duration_type: DurationType = Field(
        default=DurationType.MONTH,
        description=_("Duration of transaction duration."),
    )
    transaction_type: TransactionType = Field(
        default=TransactionType.INCOME,
        description=_("Transaction type of person/business."),
    )
    amount: Decimal = Field(
        nullable=False,
        description=_("Amount of money paid/spend in the transaction."),
    )
