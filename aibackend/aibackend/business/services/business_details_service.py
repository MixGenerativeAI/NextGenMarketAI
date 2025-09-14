"""This module define `BusinessDetailsService`."""
from aibackend.business.repository import BusinessDetailsRepository
from aibackend.common.services import BaseService


class BusinessDetailsService(BaseService):
    """Defines a business details service."""

    def __init__(self):
        """Initialize business details service."""
        super().__init__(BusinessDetailsRepository())
