"""This module contains the resolver for net profit."""
from typing import TYPE_CHECKING

from aibackend.common.views.resolver import BaseResolver

from ..input_data_type import NetProfitInputType
from ..response_data_type import NetProfitResponseType

if TYPE_CHECKING:
    from aibackend.business.services import BusinessServices


class NetProfitResolver(BaseResolver):
    """Resolver for net profit."""

    def __init__(self, business_services: "BusinessServices") -> None:
        """
        Initialize the NetProfitResolver instance.

        This constructor takes a BusinessServices instance as an argument and assigns it to
        the instance variable self.business_services.

        :param business_services: A BusinessServices instance.
        :type business_services: BusinessServices
        """
        super().__init__()
        self.business_services = business_services

    async def resolve(
        self, input_data: "NetProfitInputType"
    ) -> "NetProfitResponseType":
        """
        Resolve net profit.

        This method resolves the net profit, given the input data.

        :param input_data: The input data for the net profit.
        :return: A NetProfitResponseType instance containing the net profit.
        """
        net_profit = await self.business_services.get_profit_margin(input_data)
        return NetProfitResponseType(net_profit=net_profit, success=True)
