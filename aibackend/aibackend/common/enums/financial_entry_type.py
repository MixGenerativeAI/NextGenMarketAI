"""This class defines an enumeration for financial entry types."""
from enum import Enum


class FinancialEntryType(str, Enum):
    """Enum for financial entry types."""

    INCOME = "Income"
    EXPENSE = "Expense"
