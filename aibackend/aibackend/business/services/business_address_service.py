"""Service class for managing business addresses."""
from aibackend.business.repository import BusinessAddressRepository
from aibackend.common.services import BaseService


class BusinessAddressService(BaseService):
    """Service class for managing business addresses."""

    def __init__(self):
        """
        Initialize the BusinessAddressService with the BusinessAddressRepository.

        This constructor simply calls the parent class's constructor with the BusinessAddressRepository
        which provides the actual database operations.
        """
        super().__init__(BusinessAddressRepository())
