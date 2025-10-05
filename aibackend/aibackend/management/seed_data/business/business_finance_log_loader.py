"""Module for loading business finance log data from a CSV file into the database."""
from datetime import datetime
from pathlib import Path

from aibackend.business.services import (
    BusinessDetailsService,
    BusinessFinanceLogService,
)
from aibackend.common.services import SubcategoryService
from aibackend.management.seed_data.base_loader import BaseLoader


class BusinessFinanceLogLoader(BaseLoader):
    """Loader class for business finance log data from a CSV file."""

    CSV_PATH = Path("aibackend/storage/intial_dataset/business_finance_log.csv")

    def __init__(self):
        """
        Initialize the BusinessFinanceLogLoader instance.

        This constructor calls the parent class's constructor, then initializes
        the BusinessDetailsService and BusinessFinanceLogService instances which are used
        to create new business finance log instances.
        """
        super().__init__()
        self.business_details_service = BusinessDetailsService()
        self.business_finance_log_service = BusinessFinanceLogService()
        self.subcategory_service = SubcategoryService()

    async def process_row(self, row: dict) -> None:
        """
        Process a single row from the CSV file.

        This method processes a single row from the CSV file and inserts the data
        into the database. It takes a dictionary containing the data from a
        single row in the CSV file and creates a new business finance log instance
        using the BusinessDetailsService and BusinessFinanceLogService.

        :param row: A dictionary containing the data from a single row in the CSV file.
        :raises NotImplementedError: If not implemented by the subclass.
        """
        business_details_instance = await (
            await self.business_details_service.get_all(
                filters={"business_name": row["business_details"]}
            )
        ).first()

        subcategory_instance = await (
            await self.subcategory_service.get_all(
                filters={"category_name": row["sub_category"]}
            )
        ).first()
        data: dict = {
            "business_details": business_details_instance,
            "created_at": datetime.strptime(row["created_at"], "%Y-%m-%d"),
            "expense_category_type": await subcategory_instance
            if subcategory_instance
            else None,
        }
        default_data: dict = {
            "transaction_type": row["transaction_type"],
            "amount": row["amount"],
        }
        await self.business_finance_log_service.update_or_create(
            data=data, defaults=default_data
        )
