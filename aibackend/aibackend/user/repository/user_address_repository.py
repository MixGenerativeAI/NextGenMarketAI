"""This module defines the `UserAddressRepository` class."""
from aibackend.common.repositories import BaseRepository
from aibackend.user.models import UserAddress


class UserAddressRepository(BaseRepository):
    """UserAddress repository class."""

    def __init__(self):
        """
        Initialize the UserAddressRepository with the UserAddress model.

        This constructor simply calls the parent class's constructor with the UserAddress model as an argument.
        """
        super().__init__(UserAddress)
