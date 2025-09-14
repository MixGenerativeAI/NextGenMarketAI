"""Defines a business category repository."""
from aibackend.business.models import BusinessCategory
from aibackend.common.repositories import BaseRepository


class BusinessCategoryRepository(BaseRepository):
    """Defines a business category repository."""

    def __init__(self):
        """Initialize business category repository."""
        super().__init__(BusinessCategory)
