"""Repository class for managing BusinessAddress entities in the database."""
from aibackend.business.models import BusinessAddress
from aibackend.common.repositories import BaseRepository


class BusinessAddressRepository(BaseRepository):
    """BusinessAddress repository class."""

    def __init__(self):
        """
        Initialize the BusinessAddressRepository with the BusinessAddress model.

        This constructor simply calls the parent class's constructor with the BusinessAddress model as an argument.
        """
        super().__init__(BusinessAddress)
