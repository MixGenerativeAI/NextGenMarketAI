from fastapi import APIRouter, Depends

from ..views.input_data_type import RevenueInputType
from ..views.revenue_api_view import RevenueView

revenue_router = APIRouter(prefix="/get_revenue", tags=["Revenue"])


@revenue_router.get("", tags=["Revenue"])
def get_revenue(input_data: RevenueInputType = Depends()):
    view = RevenueView(input_data)
    return view.process_view()
