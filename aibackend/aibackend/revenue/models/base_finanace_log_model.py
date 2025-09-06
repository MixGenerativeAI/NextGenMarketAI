"""This module define BaseFinanceLog."""
from decimal import Decimal

from common.models import BaseCharLengths, BaseModel, SoftDeleteModel, TimestampModel
from revenue.enums import DurationType, TransactionType
from tortoise.fields import CharEnumField, DecimalField


class BaseFinanceLogModel(BaseModel, SoftDeleteModel, TimestampModel):
    """Define BaseFinanceLogModel."""

    duration_type: DurationType = CharEnumField(
        DurationType,
        default=DurationType.MONTH,
        description="Duration of transaction duration.",
    )
    transaction_type: TransactionType = CharEnumField(
        TransactionType,
        default=TransactionType.INCOME,
        description="Transaction type of person/business.",
    )
    amount: Decimal = DecimalField(
        max_digits=BaseCharLengths.CHAR_LEN_5,
        decimal_places=BaseCharLengths.CHAR_LEN_5,
        nullable=False,
        description="Amount of money paid/spend in the transaction.",
    )
