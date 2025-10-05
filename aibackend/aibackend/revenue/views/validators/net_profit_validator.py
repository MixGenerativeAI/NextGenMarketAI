"""This module provides the NetProfitValidator class for validating input data."""
from aibackend.common.views.validators import BaseValidator

from ..input_data_type import NetProfitInputType


class NetProfitValidator(BaseValidator):
    """Validator class for input data."""

    @classmethod
    def validate(cls, data: NetProfitInputType) -> NetProfitInputType:
        super().validate(data)
        return data
