"""Data class for representing a revenue item."""
from decimal import Decimal
from typing import Any, Optional

from pydantic.dataclasses import dataclass


@dataclass
class RevenueItem:
    """Data class representing a revenue item."""

    company_name: Optional[Any] = None
    profit_margin: Optional[Any] = None
    location: Optional[Any] = None
    rating: Optional[Decimal] = None
    amount: Optional[Decimal] = None
