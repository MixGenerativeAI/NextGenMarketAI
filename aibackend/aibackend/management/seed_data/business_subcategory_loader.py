"""Module for loading business subcategory data from a CSV file."""
from pathlib import Path

from aibackend.business.services import (
    BusinessCategoryService,
    BusinessSubcategoryService,
)
from aibackend.management.seed_data.base_loader import BaseLoader


class BusinessSubcategoryLoader(BaseLoader):
    """Processor for loading business subcategory data from a CSV file."""

    CSV_PATH = Path("aibackend/storage/intial_dataset/business_subcategory.csv")

    async def process_row(self, row: dict) -> None:
        """
        Process a single row from the CSV file.

        This method processes a single row from the CSV file and inserts the data
        into the database. It takes a dictionary containing the data from a
        single row in the CSV file and creates a new business subcategory instance
        using the BusinessSubcategoryService.

        :param row: A dictionary containing the data from a single row in the CSV file.
        :raises NotImplementedError: If not implemented by the subclass.
        """
        business_category_instance = await (
            await BusinessCategoryService().get_all(
                filters={"category_name": row["business_category"]}
            )
        ).first()
        data = {
            "category_name": row["category_name"],
            "business_category": business_category_instance,
        }
        await BusinessSubcategoryService().update_or_create(
            data=data,
            defaults={
                "description": row["description"],
            },
        )
