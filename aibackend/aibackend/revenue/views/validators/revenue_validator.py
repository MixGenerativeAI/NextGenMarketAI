"""This module provides the RevenueValidator class for validating revenue report input data."""
from aibackend.common.views.validators import BaseValidator

from ..input_data_type import RevenueInputType


class RevenueValidator(BaseValidator):
    """Validator class for revenue report input data."""

    @classmethod
    def validate(cls, data: RevenueInputType) -> RevenueInputType:
        """
        Validate revenue report input data.

        This method validates the input data for the revenue report view. It calls the parent class's validate method
        to validate the input data.

        :param data: The input data to be validated
        :return: The validated input data
        """
        super().validate(data)
        return data
