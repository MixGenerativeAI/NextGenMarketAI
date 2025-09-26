"""This module defines the response data type for business detail."""
from pydantic.dataclasses import dataclass

from aibackend.common.response_data_type import BaseResponseType


@dataclass(kw_only=True)
class BusinessDetailResponseType(BaseResponseType):

    business_name: str
