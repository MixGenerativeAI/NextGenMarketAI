"""Provide health-related functionalities for a service."""
from typing import Dict

from aibackend.common.response_data_type import BaseResponseType


class HealthView:
    """
    Provide health status of the service.

    This class contains methods to check and validate the health of the service. It is designed to
    return a structured response indicating whether the service is operational.

    """

    async def health(self) -> Dict:
        """
        Check the health of the service.

        This method verifies the current health status of the service by returning a success message.

        :return: A dictionary containing the health status of the service.
        """
        return BaseResponseType(success=True, message="Service is healthy.").to_dict()
