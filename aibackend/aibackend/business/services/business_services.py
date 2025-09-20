"""This module contains the BusinessServices class which is used to create new business finance log."""
from typing import TYPE_CHECKING

from .business_address_service import BusinessAddressService
from .business_details_service import BusinessDetailsService
from .business_finance_log_service import BusinessFinanceLogService

if TYPE_CHECKING:
    from aibackend.revenue.views.input_data_type import RevenueInputType

    from ..models import BusinessFinanceLog


class BusinessServices:
    """This class is used to create new business finance log, address and details instances."""

    def __init__(self):
        """
        Initialize BusinessServices instance.

        This constructor initializes the BusinessDetailsService, BusinessAddressService
        and BusinessFinanceLogService instances which are used to create new business
        finance log, address and details instances.
        """
        self.business_details_service = BusinessDetailsService()
        self.business_address_service = BusinessAddressService()
        self.business_finance_log_service = BusinessFinanceLogService()

    async def get_revenue_metrics(
        self, input_data: "RevenueInputType"
    ) -> "BusinessFinanceLog":
        only_fields = [
            "amount",
            "business_details__business_name",
            "business_details__business_business_addresss__city",
        ]
        business_finance_log_instances = await (
            await self.business_finance_log_service.get_all(
                filters={
                    "business_details__business_business_addresss__city": input_data.city,
                    "start_date": input_data.start_date,
                    "end_date": input_data.end_date,
                },
                only_fields=only_fields,
            )
        )
        print(business_finance_log_instances)
        return business_finance_log_instances
