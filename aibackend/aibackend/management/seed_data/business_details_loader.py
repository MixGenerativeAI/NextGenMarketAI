"""This module defines the `BusinessDetailsLoader` class for loading."""
from pathlib import Path

from aibackend.business.services import (
    BusinessDetailsService,
    BusinessSubcategoryService,
)
from aibackend.management.seed_data.base_loader import BaseLoader
from aibackend.user.services import UserService


class BusinessDetailsLoader(BaseLoader):
    """This class defines the `BusinessDetailsLoader` class for loading business details."""

    CSV_PATH = Path("aibackend/storage/intial_dataset/business_details.csv")

    def __init__(self):
        """
        Initialize the BusinessDetailsLoader instance.

        This constructor calls the parent class's constructor, then initializes
        the BusinessSubcategoryService and UserService instances which are used
        to create new business details instances.
        """
        super().__init__()
        self.business_subcategory_service = BusinessSubcategoryService()
        self.user_service = UserService()

    async def process_row(self, row: dict) -> None:
        """
        Process a single row from the CSV file.

        This method processes a single row from the CSV file and inserts the data
        into the database. It takes a dictionary containing the data from a
        single row in the CSV file and creates a new business details instance
        using the BusinessDetailsService.

        :param row: A dictionary containing the data from a single row in the CSV file.
        :raises NotImplementedError: If not implemented by the subclass.
        """
        business_subcategory_instance = await (
            await self.business_subcategory_service.get_all(
                filters={"category_name": row["business_sub_category"]}
            )
        ).first()
        user_instance = await (
            await self.user_service.get_all(filters={"email": row["user"]})
        ).first()
        data: dict = {
            "business_sub_category": business_subcategory_instance,
            "business_category": await business_subcategory_instance.business_category,
            "user": user_instance,
        }
        default_data: dict = {
            "business_name": row["business_name"],
            "business_url": row["business_url"],
        }
        await BusinessDetailsService().update_or_create(
            data=data, defaults=default_data
        )
