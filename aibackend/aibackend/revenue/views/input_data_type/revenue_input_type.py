"""This module defines the RevenueInputType data model for revenue report input."""
from typing import Optional

from .date_range_input_type import DateRangeInputType


class RevenueInputType(DateRangeInputType):
    """Input data type for revenue report."""

    city: str
    category: Optional[str] = None
