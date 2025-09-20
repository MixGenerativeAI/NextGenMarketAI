"""This module provides the RevenueView class, which handles the revenue report view."""
from typing import Any, Dict

from aibackend.business.services import BusinessServices
from aibackend.common.views import BaseApiView

from .input_data_type import RevenueInputType
from .response_data_type import RevenueResponseType
from .validators import RevenueValidator


class RevenueView(BaseApiView):
    """This class handles the revenue report view."""

    input_type = RevenueInputType
    validator_class = RevenueValidator
    description = ["Fetch revenue report"]
    business_services = BusinessServices()

    async def process_view(self) -> Dict[str, Any]:
        """
        Process revenue report view.

        This method processes the revenue report view, returning a dictionary containing the company name and success status.

        :return: A dictionary containing the company name and success status.
        :rtype: Dict[str, Any]
        """
        await self.business_services.get_revenue_metrics(self.input_data)

        return RevenueResponseType(
            company_name="Revenue",
            success=True,
        ).to_dict()
