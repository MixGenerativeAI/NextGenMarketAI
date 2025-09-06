"""This module define `BusinessDetailsService`."""
from business.repository import BusinessDetailsRepository
from common.services import BaseService


class BusinessDetailsService(BaseService):
    """Defines a business details service."""

    def __init__(self):
        """Initialize business details service."""
        super().__init__(BusinessDetailsRepository)
