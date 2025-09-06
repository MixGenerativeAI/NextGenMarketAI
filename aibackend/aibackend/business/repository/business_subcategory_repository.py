"""Defines a business subcategory service."""
from aibackend.common.services import BaseService


class BusinessSubcategoryRepository(BaseService):
    """Defines a business subcategory service."""

    def __init__(self):
        """Initialize business subcategory service."""
        super().__init__(BusinessSubcategoryRepository)
