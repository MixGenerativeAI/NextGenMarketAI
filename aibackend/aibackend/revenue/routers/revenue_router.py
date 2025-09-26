"""This module defines the API router for revenue-related endpoints."""
from fastapi import APIRouter

from ..views.input_data_type import RevenueInputType
from ..views.response_data_type import RevenueResponseType
from ..views.revenue_api_view import RevenueView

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
