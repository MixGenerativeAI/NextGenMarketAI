"""This module defines the `UserService` class."""
from aibackend.common.services import BaseService
from aibackend.user.repository import UserRepository


class UserService(BaseService):
    """Define `UserService` service."""

    def __init__(self):
        """
        Initialize the `UserService` with the `UserRepository`.

        The `UserService` is initialized with the `UserRepository` which provides the actual database operations.
        """
        super().__init__(UserRepository())
