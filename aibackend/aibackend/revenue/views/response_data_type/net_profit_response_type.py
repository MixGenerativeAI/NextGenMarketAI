"""This module defines the response data type for net profit."""

from decimal import Decimal

from pydantic.dataclasses import dataclass

from aibackend.common.response_data_type import BaseResponseType


@dataclass
class NetProfitResponseType(BaseResponseType):
    """Response data type for net profit."""

    net_profit: Decimal
