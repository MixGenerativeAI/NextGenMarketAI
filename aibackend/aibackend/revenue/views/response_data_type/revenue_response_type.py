"""This module defines the response data type for revenue report."""
from dataclasses import dataclass
from typing import TYPE_CHECKING, Any, Optional

from aibackend.common.response_data_type import BaseResponseType

if TYPE_CHECKING:
    from decimal import Decimal


@dataclass
class RevenueResponseType(BaseResponseType):
    """Response data type for revenue report."""

    company_name: Optional[Any] = None
    revenue: Optional[Any] = None
    profit_margin: Optional[Any] = None
    location: Optional[Any] = None
    rating: Optional["Decimal"] = None
