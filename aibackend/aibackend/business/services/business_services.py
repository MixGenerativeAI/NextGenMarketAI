"""This module contains the BusinessServices class which is used to create new business finance log."""
from decimal import Decimal
from typing import TYPE_CHECKING, Any, Dict, List, Optional, Tuple, Union

from aibackend.revenue.enums import TransactionType

from .business_address_service import BusinessAddressService
from .business_details_service import BusinessDetailsService
from .business_finance_log_service import BusinessFinanceLogService

if TYPE_CHECKING:
    from aibackend.revenue.views.input_data_type import (
        NetProfitInputType,
        RevenueInputType,
    )

    from ..models import BusinessDetails, BusinessFinanceLog
    from ..views.input_data_type import BusinessDetailInputType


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

    async def get_business_finance_log_instances(
        self,
        filters: Dict,
        input_data: Union["RevenueInputType", "NetProfitInputType"],
        only_fields: List[str] = ["amount"],
    ):
        only_fields.append("amount")
        filters.update(
            {
                "created_at__range": [input_data.start_date, input_data.end_date],
                "transaction_type": TransactionType.INCOME,
            }
        )
        business_finance_log_instances = await (
            await self.business_finance_log_service.get_all(
                filters=filters,
                only_fields=only_fields,
            )
        )
        return business_finance_log_instances

    async def get_revenue_metrics(
        self, input_data: "RevenueInputType"
    ) -> "BusinessFinanceLog":
        """
        Get all business finance log instances for a given city and date range.

        This method retrieves all business finance log instances for a given city and date range.
        It takes a RevenueInputType instance as input and returns a list of BusinessFinanceLog instances.

        :param input_data: The input data for the revenue report.
        :return: A list of BusinessFinanceLog instances.
        """
        business_finance_log_instances = await self.get_business_finance_log_instances(
            filters={
                "business_details__business_business_addresss__city": input_data.city,
            },
            only_fields=[
                "business_details__business_name",
                "business_details__business_business_addresss__city",
            ],
            input_data=input_data,
        )
        return business_finance_log_instances

    @staticmethod
    def analyze_revenue_spectrum(
        revenues: "BusinessFinanceLog",
    ) -> Optional[Tuple["BusinessFinanceLog" | Any, "BusinessFinanceLog" | Any]]:
        """
        Analyze the revenue spectrum and return the best and worst revenue instances.

        This method takes a list of BusinessFinanceLog instances and analyzes the revenue spectrum.
        It returns the best and worst revenue instances based on the amount of each instance.

        :param revenues: A list of BusinessFinanceLog instances.
        :return: A tuple containing the best and worst revenue instances.
        """
        if not revenues:
            return None
        leading_business = max(revenues, key=lambda r: r.get("amount") or Decimal("0"))
        trailing_business = min(revenues, key=lambda r: r.get("amount") or Decimal("0"))
        return leading_business, trailing_business

    async def get_business_details(
        self, input_data: "BusinessDetailInputType"
    ) -> "BusinessDetails":
        """
        Get business details based on the given input data.

        This method takes a BusinessDetailInputType instance and returns a BusinessDetails instance
        based on the business name.

        :param input_data: The input data for the business detail.
        :return: A BusinessDetails instance containing business details.
        """
        queryset = await self.business_details_service.get_all(
            filters={"business_name": input_data.business_name},
            fetch_related=["category", "sub_category", "user"],
        )
        instance = await queryset.first()
        if not instance:
            raise ValueError(f"Business with name {input_data.business_name} not found")
        return await instance

    async def _compute_total_by_type(
        self, input_data: "NetProfitInputType", transaction_type: TransactionType
    ) -> Decimal:
        """
        Compute the total amount of a given transaction type for a business.

        This method takes a NetProfitInputType instance and a TransactionType as arguments.
        It returns the total amount of the given transaction type for the business, which is calculated
        as the sum of the amounts of all BusinessFinanceLog instances for the given transaction type
        and date range.
        """
        business_finance_log_instances = await self.get_business_finance_log_instances(
            filters={"business_details__business_name": input_data.business_name},
            input_data=input_data,
        )
        return sum(amount for amount in business_finance_log_instances)

    async def get_net_profit(
        self, input_data: "NetProfitInputType", revenue: Decimal
    ) -> Decimal:
        """
        Compute the net profit of a business based on the given input data and revenue.

        This method takes a NetProfitInputType instance and a Decimal revenue value as arguments.
        It returns the net profit of the business, which is calculated as the difference between the revenue and total expense.
        """
        total_expense = await self._compute_total_by_type(
            input_data, TransactionType.EXPENSE
        )
        return revenue - total_expense

    async def get_profit_margin(self, input_data: "NetProfitInputType") -> Decimal:
        """
        Compute the profit margin of a business based on the given input data.

        This method takes a NetProfitInputType instance and returns the profit margin of the business.
        The profit margin is calculated as (net_profit / total_revenue) * 100.
        """
        total_revenue = await self._compute_total_by_type(
            input_data, TransactionType.INCOME
        )
        if total_revenue == 0:
            return Decimal("0.00")
        net_profit = await self.get_net_profit(input_data, total_revenue)
        return (net_profit / total_revenue) * 100
