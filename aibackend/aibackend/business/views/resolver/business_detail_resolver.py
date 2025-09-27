"""This module contains the resolver for revenue report."""
from typing import TYPE_CHECKING

from aibackend.common.views.resolver import BaseResolver

from ..input_data_type import BusinessDetailInputType
from ..response_data_type import BusinessDetailResponseType

if TYPE_CHECKING:
    from aibackend.business.services import BusinessServices


class BusinessDetailResolver(BaseResolver):
    """Resolver for business detail."""

    def __init__(self, business_services: "BusinessServices") -> None:
        """
        Initialize the BusinessDetailResolver instance.

        This constructor takes a BusinessServices instance as an argument and
        assigns it to the instance variable self.business_services.

        :param business_services: A BusinessServices instance.
        :type business_services: BusinessServices
        """
        super().__init__()
        self.business_services = business_services

    async def resolve(
        self, input_data: "BusinessDetailInputType"
    ) -> "BusinessDetailResponseType":
        """
        Resolve business detail.

        This method resolves the business detail, given the input data.

        :param input_data: The input data for the business detail.
        :return: A BusinessDetailResponseType instance containing business details.
        """
        business_instance = await self.business_services.get_business_details(
            input_data
        )
        return BusinessDetailResponseType(
            business_name=business_instance.business_name,
            success=True,
            category=business_instance.category.category_name,
            sub_category=business_instance.sub_category.category_name,
            business_url=business_instance.business_url,
            established_at=business_instance.established_at,
            user=business_instance.user.username,
            rating=business_instance.rating,
        )
