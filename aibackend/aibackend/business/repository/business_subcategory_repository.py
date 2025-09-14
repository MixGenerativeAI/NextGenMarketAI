"""Defines a business subcategory repositorty."""
from aibackend.business.models import BusinessSubCategory
from aibackend.common.repositories import BaseRepository


class BusinessSubcategoryRepository(BaseRepository):
    """This class handles database operations for BusinessSubCategory entities."""

    def __init__(self):
        """
        Initialize the BusinessSubcategoryRepository with the BusinessSubcategory model.

        This constructor simply calls the parent class's constructor with the BusinessSubcategory model as an argument.
        """
        super().__init__(BusinessSubCategory)
