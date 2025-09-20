"""This module defines the API router for revenue-related endpoints."""
from typing import Any, Dict

from fastapi import APIRouter

from ..views.input_data_type import RevenueInputType
from ..views.revenue_api_view import RevenueView

revenue_router = APIRouter(prefix="/get_revenue", tags=["Revenue"])


@revenue_router.post("", tags=["Revenue"])
async def get_revenue(input_data: RevenueInputType) -> Dict[str, Any]:
    """
    Get the revenue report based on the given input data.

    This endpoint processes the given input data and returns the revenue report.

    :param input_data: The input data to be processed
    :return: The revenue report
    :rtype: Dict[str, Any]
    """
    view = RevenueView.from_input(input_data)
    return await view.process_request()
