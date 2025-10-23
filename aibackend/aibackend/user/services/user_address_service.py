"""This module defines the `UserAddressService` class."""
from aibackend.common.services import BaseService
from aibackend.user.repository import UserAddressRepository


class UserAddressService(BaseService):
    """Service class for managing user addresses."""

    def __init__(self):
        """
        Initialize the UserAddressService with the UserAddressRepository.

        The UserAddressService is initialized with the UserAddressRepository
        which provides the actual database operations.
        """
        super().__init__(UserAddressRepository())
