"""This module defines the `BusinessDetailsRepository` class."""
from aibackend.business.models import BusinessDetails
from aibackend.common.repositories import BaseRepository


class BusinessDetailsRepository(BaseRepository):
    """Define `BusinessDetailsRepository` model."""

    def __init__(self):
        """
        Initialize the `BusinessDetailsRepository` with the `BusinessDetails` model.

        This constructor simply calls the parent class's constructor with the `BusinessDetails` model as an argument.
        """
        super().__init__(BusinessDetails)
