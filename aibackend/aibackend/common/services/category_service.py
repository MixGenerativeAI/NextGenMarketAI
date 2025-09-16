"""Defines a business/expense category service."""
from ..repositories import CategoryRepository
from .base_service import BaseService


class CategoryService(BaseService):
    """Defines a business/expense category service."""

    def __init__(self):
        """Initialize business/expense category service."""
        super().__init__(CategoryRepository())
