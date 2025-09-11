"""Defines a business category service."""
from business.repository import BusinessCategoryRepository
from common.services import BaseService


class BusinessCategoryService(BaseService):
    """Defines a business category service."""

    def __init__(self):
        """Initialize business category service."""
        super().__init__(BusinessCategoryRepository())
