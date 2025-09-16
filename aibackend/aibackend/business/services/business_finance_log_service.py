"""Service module for managing business finance log operations."""
from aibackend.business.repository import BusinessFinanceLogRepository
from aibackend.common.services import BaseService


class BusinessFinanceLogService(BaseService):
    """Service class for managing business finance log operations."""

    def __init__(self) -> None:
        """
        Initialize the BusinessFinanceLogService with the BusinessFinanceLogRepository.

        This constructor simply calls the parent class's constructor with the BusinessFinanceLogRepository
        which provides the actual database operations.
        """
        super().__init__(BusinessFinanceLogRepository())
