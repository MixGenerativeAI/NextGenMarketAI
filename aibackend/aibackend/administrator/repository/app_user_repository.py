"""This module defines the AppUserRepository for managing `AppUser` instances."""
from aibackend.administrator.models import AppUser
from aibackend.common.repositories import BaseRepository


class AppUserRepository(BaseRepository):
    """This repository handles operations related to `AppUser` instances."""

    def __init__(self):
        """
        Initialize the AppUserRepository with the AppUser model.

        The AppUserRepository is initialized with the AppUser model which provides the actual database operations.
        """
        super().__init__(AppUser)
