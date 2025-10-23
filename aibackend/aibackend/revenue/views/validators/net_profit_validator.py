"""This module provides the NetProfitValidator class for validating input data."""
from aibackend.common.views.validators import BaseValidator

from ..input_data_type import NetProfitInputType


class NetProfitValidator(BaseValidator):
    """Validator class for input data."""

    @classmethod
    def validate(cls, data: NetProfitInputType) -> NetProfitInputType:
        """
        Validate input data against specified rules.

        This method takes a pydantic BaseModel as input and validates each field against specified rules.
        It checks for the presence of dangerous patterns and ensures required fields are present.

        Args:
            data (NetProfitInputType): The input data to be validated.

        Returns:
            NetProfitInputType: The validated input data.
        """
        super().validate(data)
        return data
