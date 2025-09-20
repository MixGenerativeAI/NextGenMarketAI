from fastapi.responses import JSONResponse

from aibackend.common.views import BaseApiView

from .input_data_type import RevenueInputType
from .validators import RevenueValidator


class RevenueView(BaseApiView):
    input_type = RevenueInputType
    validator_class = RevenueValidator
    description = ["Fetch revenue report"]

    def __init__(self, input_data: RevenueInputType):
        self.input_data = self.run_validation(input_data)

    def process_view(self):
        return JSONResponse(
            content={
                "success": True,
                "city": self.input_type.city,
                "period": f"{self.input_type.start_date} to {self.input_type.end_date}"
                if self.input_type.start_date and self.input_type.end_date
                else "All Time",
            }
        )
