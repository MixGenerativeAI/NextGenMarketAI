"""Repository module for managing BusinessFinanceLog database operations."""
from aibackend.business.models import BusinessFinanceLog
from aibackend.common.repositories import BaseRepository


class BusinessFinanceLogRepository(BaseRepository):
    """Repository class for managing BusinessFinanceLog database operations."""

    def __init__(self) -> None:
        """
        Initialize the BusinessFinanceLogRepository with the BusinessFinanceLog model.

        This constructor calls the parent class's constructor with the BusinessFinanceLog model as an argument.
        """
        super().__init__(BusinessFinanceLog)
