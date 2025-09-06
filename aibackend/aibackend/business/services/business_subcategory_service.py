"""Defines a business subcategory service."""
from business.repository import BusinessSubcategoryRepository
from common.services import BaseService


class BusinessSubcategoryService(BaseService):
    """Defines a business subcategory service."""

    def __init__(self):
        """
        Initialize business subcategory service.

        The BusinessSubcategoryService is initialized with the BusinessSubcategoryRepository
        which provides the actual database operations.
        """
        super().__init__(BusinessSubcategoryRepository)
