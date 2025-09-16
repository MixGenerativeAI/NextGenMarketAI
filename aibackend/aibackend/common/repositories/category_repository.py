"""Defines a category repository."""
from aibackend.common.models import Category

from .base_repository import BaseRepository


class CategoryRepository(BaseRepository):
    """Defines a category repository."""

    def __init__(self):
        """Initialize category repository."""
        super().__init__(Category)
