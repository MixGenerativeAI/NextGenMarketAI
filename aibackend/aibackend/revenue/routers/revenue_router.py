"""This module defines the API router for revenue-related endpoints."""
from fastapi import APIRouter

from ..views import NetProfitView, RevenueView
from ..views.input_data_type import NetProfitInputType, RevenueInputType
from ..views.response_data_type import NetProfitResponseType, RevenueResponseType

revenue_router = APIRouter(prefix="/revenue", tags=["Revenue"])


@revenue_router.post(
    "/get_revenue", tags=["Revenue"], response_model=RevenueResponseType
)
async def get_revenue(input_data: RevenueInputType) -> RevenueResponseType:
    """
    Get the revenue report based on the given input data.

    This endpoint processes the given input data and returns the revenue report.

    :param input_data: The input data to be processed
    :return: The revenue report
    :rtype: Dict[str, Any]
    """
    view = RevenueView.from_input(input_data)
    return await view.process_request()


@revenue_router.post(
    "/get_net_profit", tags=["NetProfit"], response_model=NetProfitResponseType
)
async def get_net_profit(input_data: NetProfitInputType) -> NetProfitResponseType:
    """
    Get the net profit based on the given input data.

    This endpoint processes the given input data and returns the net profit.

    :param input_data: The input data to be processed
    :return: The net profit
    """
    view = NetProfitView.from_input(input_data)
    return await view.process_request()
