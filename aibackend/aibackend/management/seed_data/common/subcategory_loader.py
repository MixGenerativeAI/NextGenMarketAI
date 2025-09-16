"""Module for loading business/expense subcategory data from a CSV file."""
from pathlib import Path

from aibackend.common.services import CategoryService, SubcategoryService
from aibackend.management.seed_data.base_loader import BaseLoader


class SubcategoryLoader(BaseLoader):
    """Processor for loading business/expense subcategory data from a CSV file."""

    CSV_PATH = Path("aibackend/storage/intial_dataset/subcategory.csv")

    async def process_row(self, row: dict) -> None:
        """
        Process a single row from the CSV file.

        This method processes a single row from the CSV file and inserts the data
        into the database. It takes a dictionary containing the data from a
        single row in the CSV file and creates a new subcategory instance
        using the SubcategoryService.

        :param row: A dictionary containing the data from a single row in the CSV file.
        :raises NotImplementedError: If not implemented by the subclass.
        """
        category_instance = await (
            await CategoryService().get_all(filters={"category_name": row["category"]})
        ).first()
        data = {
            "category_name": row["category_name"],
            "category": category_instance,
        }
        await SubcategoryService().update_or_create(
            data=data,
            defaults={
                "description": row["description"],
            },
        )
