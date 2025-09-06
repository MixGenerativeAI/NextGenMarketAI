"""Defines a business category service."""
from aibackend.business.repository import BusinessCategoryRepository
from aibackend.common.services import BaseService


class BusinessCategoryService(BaseService):
    """Defines a business category service."""

    def __init__(self):
        """Initialize business category service."""
        super().__init__(BusinessCategoryRepository())
