"""Defines a business/expense subcategory service."""
from ..repositories import SubcategoryRepository
from .base_service import BaseService


class SubcategoryService(BaseService):
    """Defines a business/expense subcategory service."""

    def __init__(self):
        """
        Initialize business/expense subcategory service.

        The SubcategoryService is initialized with the SubcategoryRepository
        which provides the actual database operations.
        """
        super().__init__(SubcategoryRepository())
