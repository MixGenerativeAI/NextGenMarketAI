from fastapi.responses import JSONResponse

from aibackend.common.views import BaseApiView

from .input_data_type import RevenueInputType
from .validators import RevenueValidator


class RevenueView(BaseApiView):
    input_type = RevenueInputType
    validator_class = RevenueValidator
    description = ["Fetch revenue report"]

    def process_view(self):
        return JSONResponse(
            content={
                "success": True,
                "city": self.input_data.city,
                "period": f"{self.input_data.start_date} to {self.input_data.end_date}"
                if self.input_data.start_date and self.input_data.end_date
                else "All Time",
            }
        )
