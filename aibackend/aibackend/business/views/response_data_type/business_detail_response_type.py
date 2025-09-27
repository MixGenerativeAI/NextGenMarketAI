"""This module defines the response data type for business detail."""
from datetime import datetime
from typing import Optional

from pydantic.dataclasses import dataclass

from aibackend.common.response_data_type import BaseResponseType


@dataclass(kw_only=True)
class BusinessDetailResponseType(BaseResponseType):
    """Response data type for business detail."""

    business_name: str
    user: str
    category: str
    sub_category: str
    business_url: str
    established_at: datetime
    rating: Optional[float]
