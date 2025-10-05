"""This module defines the NetProfitInputType input."""
from typing import Optional

from .date_range_input_type import DateRangeInputType


class NetProfitInputType(DateRangeInputType):
    business_name: Optional[str]
