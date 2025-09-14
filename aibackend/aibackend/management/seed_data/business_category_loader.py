"""This module defines the `BusinessCategoryLoader` class for loading business category seed data."""
from pathlib import Path

from aibackend.business.services import BusinessCategoryService
from aibackend.management.seed_data.base_loader import BaseLoader


class BusinessCategoryLoader(BaseLoader):
    """Loader for business category seed data."""

    CSV_PATH = Path("aibackend/storage/intial_dataset/business_category.csv")

    async def process_row(self, row: dict) -> None:
        """
        Process a single row from the CSV file.

        This method processes a single row from the CSV file and inserts the data
        into the database. It takes a dictionary containing the data from a
        single row in the CSV file and creates a new business category instance
        using the BusinessCategoryService.

        :param row: A dictionary containing the data from a single row in the CSV file.
        :raises NotImplementedError: If not implemented by the subclass.
        """
        data = {
            "category_name": row["category_name"],
        }
        await BusinessCategoryService().update_or_create(
            data=data, defaults={"description": row["description"]}
        )
