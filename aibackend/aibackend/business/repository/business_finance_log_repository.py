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
        Update or create a BusinessFinanceLog instance.

        This function updates an existing BusinessFinanceLog instance or creates a new one based on the provided
        data and default values. It also performs validation checks on the provided data to ensure that either
        the expense_category_type is not provided for INCOME transactions or the expense_category_type is provided
        for EXPENSE transactions.
        """
        transaction_type = defaults.get("transaction_type")
        expense_category = data.get("expense_category_type")

        if transaction_type == TransactionType.INCOME and expense_category:
            raise ValidationError(
                "expense_category_type not required for INCOME transactions."
            )

        if transaction_type == TransactionType.EXPENSE and not expense_category:
            raise ValidationError(
                "expense_category_type is required for EXPENSE transactions."
            )

        await super().update_or_create(data=data, defaults=defaults)
