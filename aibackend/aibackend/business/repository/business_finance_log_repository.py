"""Repository module for managing BusinessFinanceLog database operations."""
from typing import Any, Dict, Optional

from tortoise.exceptions import ValidationError

from aibackend.business.models import BusinessFinanceLog
from aibackend.common.repositories import BaseRepository
from aibackend.revenue.enums import TransactionType


class BusinessFinanceLogRepository(BaseRepository):
    """Repository class for managing BusinessFinanceLog database operations."""

    def __init__(self) -> None:
        """
        Initialize the BusinessFinanceLogRepository with the BusinessFinanceLog model.

        This constructor calls the parent class's constructor with the BusinessFinanceLog model as an argument.
        """
        super().__init__(BusinessFinanceLog)

    async def update_or_create(
        self,
        data: Dict[str, Any],
        defaults: Optional[Dict[str, Any]] = None,
    ) -> None:
        """
        Update or creates a BusinessFinanceLog object with the given data.

        Raise a ValidationError if the transaction_type is EXPENSE and expense_category_type is None.
        """
        if (
            defaults.get("transaction_type") == TransactionType.EXPENSE
            and data.get("expense_category_type") is None
        ):
            raise ValidationError(
                "expense_category_type cannot be None when transaction_type is EXPENSE."
            )
        await super().update_or_create(data=data, defaults=defaults)
