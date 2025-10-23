"""This module defines the AppUserService for managing `AppUser` instances."""
from aibackend.administrator.repository import AppUserRepository
from aibackend.common.services import BaseService


class AppUserService(BaseService):
    """This service handles operations related to `AppUser` instances."""

    def __init__(self):
        """
        Initialize the AppUserService with the AppUserRepository.

        The AppUserService is used to create, read, update and delete AppUser instances.
        It is initialized with the AppUserRepository which provides the actual database operations.
        """
        super().__init__(AppUserRepository())
