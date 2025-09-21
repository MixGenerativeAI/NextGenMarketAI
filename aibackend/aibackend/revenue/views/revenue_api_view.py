"""This module provides the RevenueView class, which handles the revenue report view."""
from typing import TYPE_CHECKING

from aibackend.business.services import BusinessServices
from aibackend.common.views import BaseApiView

from .input_data_type import RevenueInputType
from .resolver import RevenueResolver
from .validators import RevenueValidator

if TYPE_CHECKING:
    from .response_data_type import RevenueResponseType


class RevenueView(BaseApiView):
    """This class handles the revenue report view."""

    input_type = RevenueInputType
    validator_class = RevenueValidator
    description = ["Fetch revenue report"]

    async def process_view(self) -> "RevenueResponseType":
        """
        Process revenue report view.

        This method processes the revenue report view, returning a dictionary containing the company name and success status.

        :return: A dictionary containing the company name and success status.
        :rtype: Dict[str, Any]
        """
        response = await RevenueResolver(business_services=BusinessServices()).execute(
            self.input_data
        )
        return response
