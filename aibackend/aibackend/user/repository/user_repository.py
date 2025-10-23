"""This module defines `UserRepository` class."""
from aibackend.common.repositories import BaseRepository
from aibackend.user.models import User


class UserRepository(BaseRepository):
    """Define `UserRepository` model."""

    def __init__(self):
        """
        Initialize the `UserRepository`.

        The `UserRepository` is initialized with the `User` model which provides the actual database operations.
        """
        super().__init__(User)
