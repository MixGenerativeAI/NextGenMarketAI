"""This module defines the response data type for revenue report."""
from typing import List

from pydantic.dataclasses import dataclass
from pydantic.fields import Field

from aibackend.common.response_data_type import BaseResponseType

from .revenue_item import RevenueItem


@dataclass
class RevenueResponseType(BaseResponseType):
    """Response data type for revenue report."""

    revenue: List[RevenueItem] = Field(default_factory=list)
