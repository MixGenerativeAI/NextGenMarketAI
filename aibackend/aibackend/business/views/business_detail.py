"""View for fetching business details."""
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
        """
        Process the business detail view.

        This method processes the business detail view, executing the resolver
        with the given input data.

        :return: A BusinessDetailResponseType instance containing business details.
        :rtype: BusinessDetailResponseType
        """
        response = await BusinessDetailResolver(
            business_services=BusinessServices()
        ).execute(self.input_data)
        return response
