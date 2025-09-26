from typing import TYPE_CHECKING

from aibackend.business.services import BusinessServices
from aibackend.common.views import BaseApiView

from .input_data_type import BusinessDetailInputType
from .resolver import BusinessDetailResolver
from .validators import BusinessDetailValidator

if TYPE_CHECKING:
    from .response_data_type import BusinessDetailResponseType


class BusinessDetailView(BaseApiView):
    """This class handles the revenue report view."""

    input_type = BusinessDetailInputType
    validator_class = BusinessDetailValidator
    description = ["Fetch business details."]

    async def process_view(self) -> "BusinessDetailResponseType":
        response = await BusinessDetailResolver(
            business_services=BusinessServices()
        ).execute(self.input_data)
        return response
