"""Define transaction type."""
from enum import Enum


class TransactionType(str, Enum):
    """Define transaction type."""

    INCOME = "INCOME"
    EXPENSE = "EXPENSE"
