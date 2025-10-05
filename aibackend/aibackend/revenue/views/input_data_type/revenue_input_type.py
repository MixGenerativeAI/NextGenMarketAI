"""This module defines the RevenueInputType data model for revenue report input."""
from typing import Optional

from .date_input_type import DateInputType


class RevenueInputType(DateInputType):
    """Input data type for revenue report."""

    city: str
    category: Optional[str] = None
