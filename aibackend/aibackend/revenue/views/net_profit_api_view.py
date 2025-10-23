"""This module provides the NetProfitView class, which handles the net profit view."""
from typing import TYPE_CHECKING

from aibackend.business.services import BusinessServices
from aibackend.common.views import BaseApiView

from .input_data_type import NetProfitInputType
from .resolver import NetProfitResolver
from .validators import NetProfitValidator

if TYPE_CHECKING:
    from .response_data_type import NetProfitResponseType


class NetProfitView(BaseApiView):
    """This class handles the net profit view."""

    input_type = NetProfitInputType
    validator_class = NetProfitValidator
    description = ["Get net profit report"]

    async def process_view(self) -> "NetProfitResponseType":
        """
        Process the net profit view.

        This method processes the net profit view, returning a NetProfitResponseType instance containing the net profit.

        :return: A NetProfitResponseType instance containing the net profit.
        :rtype: NetProfitResponseType
        """
        response = await NetProfitResolver(
            business_services=BusinessServices()
        ).execute(self.input_data)
        return response
