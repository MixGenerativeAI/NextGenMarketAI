"""Validator for business detail input data."""
from aibackend.common.views.validators import BaseValidator

from ..input_data_type import BusinessDetailInputType


class BusinessDetailValidator(BaseValidator):
    """Validator class for business detail input data."""

    @classmethod
    def validate(cls, data: BusinessDetailInputType) -> BusinessDetailInputType:
        """
        Validate business detail input data.

        This method validates the input data for the business detail view. It calls the parent class's validate method
        to validate the input data.

        :param data: The input data to be validated
        :return: The validated input data
        """
        super().validate(data)
        return data
