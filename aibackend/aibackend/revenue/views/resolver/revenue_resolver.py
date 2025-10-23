"""This module contains the resolver for revenue report."""
from typing import TYPE_CHECKING, List, Optional, Tuple

from aibackend.common.views.resolver import BaseResolver

from ..input_data_type import RevenueInputType
from ..response_data_type import RevenueItem, RevenueResponseType

if TYPE_CHECKING:
    from aibackend.business.models import BusinessFinanceLog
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

    def _get_leading_and_trailing_business(
        self,
        business_finance_log_instances: "BusinessFinanceLog",
        revenues: List["RevenueItem"],
    ) -> Optional[Tuple[Optional["RevenueItem"], Optional["RevenueItem"]]]:
        """
        Get the leading and trailing businesses for the given revenue items.

        This method takes a list of BusinessFinanceLog instances and a list of RevenueItem instances
        as arguments. It first calls the analyze_revenue_spectrum method of the BusinessServices
        instance to get the leading and trailing business finance log instances. Then, it iterates
        over the revenue items and gets the leading and trailing revenue items based on the
        amount of each instance. Finally, it returns a tuple containing the leading and trailing
        revenue items.

        :param business_finance_log_instances: A list of BusinessFinanceLog instances.
        :param revenues: A list of RevenueItem instances.
        :return: A tuple containing the leading and trailing revenue items.
        """
        if not revenues:
            return None
        leading_dict, trailing_dict = self.business_services.analyze_revenue_spectrum(
            business_finance_log_instances
        )

        leading_business = (
            next((r for r in revenues if r.amount == leading_dict.get("amount")), None)
            if leading_dict
            else None
        )

        trailing_business = (
            next((r for r in revenues if r.amount == trailing_dict.get("amount")), None)
            if trailing_dict
            else None
        )

        return leading_business, trailing_business

    async def resolve(self, input_data: "RevenueInputType") -> "RevenueResponseType":
        """
        Resolve revenue report.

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
        if business_finance_log_instances:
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
            ) = self._get_leading_and_trailing_business(
                business_finance_log_instances, revenues
            )
            return RevenueResponseType(
                success=True,
                revenues=revenues,
                leading_business=leading_business,
                trailing_business=trailing_business,
            )
        else:
            return RevenueResponseType(
                success=True,
                message="No revenue report found.",
            )
