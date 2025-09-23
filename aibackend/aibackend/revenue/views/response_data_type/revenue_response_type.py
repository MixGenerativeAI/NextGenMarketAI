"""This module defines the response data type for revenue report."""
from typing import List, Optional

from pydantic.dataclasses import dataclass
from pydantic.fields import Field

from aibackend.common.response_data_type import BaseResponseType

from .revenue_item import RevenueItem


@dataclass
class RevenueResponseType(BaseResponseType):
    """Response data type for revenue report."""

    revenues: List[RevenueItem] = Field(default_factory=list)
    leading_business: Optional[RevenueItem] = None
    trailing_business: Optional[RevenueItem] = None
