"""This module defines the `BusinessDetailsLoader` class for loading."""
from datetime import datetime
from pathlib import Path

from aibackend.business.services import BusinessServices
from aibackend.common.services import CommonServices
from aibackend.management.seed_data.base_loader import BaseLoader
from aibackend.user.services import UserServices


class BusinessDetailsLoader(BaseLoader):
    """This class defines the `BusinessDetailsLoader` class for loading business details."""

    CSV_PATH = Path("aibackend/storage/intial_dataset/business_details.csv")

    def __init__(self):
        """
        Initialize the BusinessDetailsLoader instance.

        This constructor calls the parent class's constructor, then initializes
        the CommonServices and UserService instances which are used
        to create new business details instances.
        """
        super().__init__()
        self.common_services = CommonServices()
        self.business_service = BusinessServices()
        self.user_services = UserServices()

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
        subcategory_instance = await (
            await self.common_services.subcategory_service.get_all(
                filters={"category_name": row["sub_category"]}
            )
        ).first()
        user_instance = await (
            await self.user_services.user_service.get_all(
                filters={"email": row["user"]}
            )
        ).first()
        data: dict = {
            "sub_category": subcategory_instance,
            "category": await subcategory_instance.category,
            "user": user_instance,
        }
        default_data: dict = {
            "business_name": row["business_name"],
            "business_url": row["business_url"],
            "established_at": datetime.strptime(
                row["established_at"], "%Y-%m-%d %H:%M:%S"
            ),
        }
        await self.business_service.business_details_service.update_or_create(
            data=data, defaults=default_data
        )
