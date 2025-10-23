"""This module defines the `UserServices` class."""
from .user_address_service import UserAddressService
from .user_service import UserService


class UserServices:
    """Define `UserServices` service."""

    def __init__(self):
        """Initialize the `UserServices`."""
        self.user_service = UserService()
        self.user_address_service = UserAddressService()
