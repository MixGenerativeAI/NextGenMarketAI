"""This module defines the API router for business-related endpoints."""
from fastapi import APIRouter

from ..views import BusinessDetailView
from ..views.input_data_type import BusinessDetailInputType
from ..views.response_data_type import BusinessDetailResponseType

business_router = APIRouter(prefix="/business", tags=["BusinessDetail"])

# 11258017088
@business_router.post(
    "/business_detail", tags=["Revenue"], response_model=BusinessDetailResponseType
)
async def get_business_detail(
    input_data: BusinessDetailInputType,
) -> BusinessDetailResponseType:
    """
    Get the business detail based on the given input data.

    This endpoint processes the given input data and returns the business details.

    :param input_data: The input data to be processed
    :return: The business detail response
    :rtype: Dict[str, Any]
    """
    view = BusinessDetailView.from_input(input_data)
    return await view.process_request()
