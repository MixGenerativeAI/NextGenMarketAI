"""This module define BaseFinanceLog."""
from decimal import Decimal

from tortoise.fields import CharEnumField, DecimalField

from aibackend.common.models import (
    BaseCharLengths,
    BaseModel,
    SoftDeleteModel,
    TimestampModel,
)
from aibackend.revenue.enums import TransactionType


class BaseFinanceLogModel(BaseModel, SoftDeleteModel, TimestampModel):
    """Define BaseFinanceLogModel."""

    transaction_type: TransactionType = CharEnumField(
        TransactionType,
        default=TransactionType.INCOME,
        description="Transaction type of person/business.",
    )
    amount: Decimal = DecimalField(
        max_digits=BaseCharLengths.CHAR_LEN_10,
        decimal_places=BaseCharLengths.CHAR_LEN_2,
        nullable=False,
        description="Amount of money paid/spend in the transaction.",
    )
