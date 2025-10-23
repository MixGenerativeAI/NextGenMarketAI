"""Defines a subcategory repository."""
from aibackend.common.models import SubCategory

from .base_repository import BaseRepository


class SubcategoryRepository(BaseRepository):
    """This class handles database operations for SubCategory entities."""

    def __init__(self):
        """
        Initialize the SubcategoryRepository with the SubCategory model.

        This constructor simply calls the parent class's constructor with the SubCategory model as an argument.
        """
        super().__init__(SubCategory)
