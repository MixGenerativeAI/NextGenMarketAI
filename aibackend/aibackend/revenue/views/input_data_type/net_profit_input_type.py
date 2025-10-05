"""This module defines the NetProfitInputType input."""
from typing import Optional

from .date_input_type import DateInputType


class NetProfitInputType(DateInputType):
    business_name: Optional[str]
