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
        super().__init__()
        self.business_services = business_services

    async def resolve(
        self, input_data: "NetProfitInputType"
    ) -> "NetProfitResponseType":
        total_revenue = await self.business_services.compute_revenue_total(input_data)
        return NetProfitResponseType(amount=total_revenue, success=True)
