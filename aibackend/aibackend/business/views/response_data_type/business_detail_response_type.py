"""This module defines the response data type for business detail."""
from datetime import datetime
from typing import Optional

from pydantic.dataclasses import dataclass

from aibackend.common.response_data_type import BaseResponseType


@dataclass(kw_only=True)
class BusinessDetailResponseType(BaseResponseType):
    """Response data type for business detail."""

    business_name: Optional[str]
    user: Optional[str]
    category: Optional[str]
    sub_category: Optional[str]
    business_url: Optional[str]
    established_at: Optional[datetime]
    rating: Optional[float]
