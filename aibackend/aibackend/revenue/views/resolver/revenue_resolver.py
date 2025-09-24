"""This module contains the resolver for revenue report."""
from typing import TYPE_CHECKING

from aibackend.common.views.resolver import BaseResolver

from ..input_data_type import RevenueInputType
from ..response_data_type import RevenueItem, RevenueResponseType

if TYPE_CHECKING:
    from aibackend.business.services import BusinessServices


class RevenueResolver(BaseResolver):
    """Resolver for revenue report."""

    def __init__(self, business_services: "BusinessServices") -> None:
        """
        Initialize the RevenueResolver instance.

        This constructor takes a BusinessServices instance as an argument and
        assigns it to the instance variable self.business_services.

        :param business_services: A BusinessServices instance.
        :type business_services: BusinessServices
        """
        super().__init__()
        self.business_services = business_services

    async def resolve(self, input_data: "RevenueInputType") -> "RevenueResponseType":
        """
        Resolve revenue report.

        This method resolves the revenue report, given the input data.

        It first calls the get_revenue_metrics method of the BusinessServices instance
        to get a list of BusinessFinanceLog instances. Then, it iterates over the
        instances and creates a list of RevenueItem instances. Finally, it returns
        a RevenueResponseType instance with the list of RevenueItem instances.

        :param input_data: The input data for the revenue report.
        :return: A RevenueResponseType instance containing the list of RevenueItem instances.
        """
        business_finance_log_instances = (
            await self.business_services.get_revenue_metrics(input_data)
        )

        revenues = [
            RevenueItem(
                company_name=instance.get("business_details__business_name"),
                profit_margin=None,
                location=instance.get(
                    "business_details__business_business_addresss__city"
                ),
                rating=None,
                amount=instance.get("amount"),
            )
            for instance in business_finance_log_instances
        ]

        (
            leading_business,
            trailing_business,
        ) = self.business_services.analyze_revenue_spectrum(
            business_finance_log_instances
        )
        leading_business = (
            next(
                (r for r in revenues if r.amount == leading_business.get("amount")),
                None,
            )
            if leading_business
            else None
        )
        trailing_business = (
            next(
                (r for r in revenues if r.amount == trailing_business.get("amount")),
                None,
            )
            if trailing_business
            else None
        )

        return RevenueResponseType(
            success=True,
            revenues=revenues,
            leading_business=leading_business,
            trailing_business=trailing_business,
        )
