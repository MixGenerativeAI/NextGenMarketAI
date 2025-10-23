"""Module for loading user address data from a CSV file into the database."""
from pathlib import Path

from aibackend.management.seed_data.base_loader import BaseLoader
from aibackend.user.services import UserServices


class UserAddressLoader(BaseLoader):
    """Processor for loading user address data from a CSV file."""

    CSV_PATH = Path("aibackend/storage/intial_dataset/user_address.csv")

    def __init__(self):
        """Initialize user address loader."""
        super().__init__()
        self.user_services = UserServices()

    async def process_row(self, row: dict) -> None:
        """
        Process a single row from the CSV file.

        This method processes a single row from the CSV file and inserts the data
        into the database. It takes a dictionary containing the data from a
        single row in the CSV file and creates a new user address instance
        using the UserService and UserAddressService.

        :param row: A dictionary containing the data from a single row in the CSV file.
        :raises NotImplementedError: If not implemented by the subclass.
        """
        user_instance = await (
            await self.user_services.user_service.get_all(
                filters={"email": row["email"]}
            )
        ).first()
        data: dict = {"user": user_instance}
        user_address_data: dict = {
            "city": row["city"],
            "state": row["state"],
            "country": row["country"],
            "street_address": row["street_address"],
            "address_type": row["address_type"],
        }
        await self.user_services.user_address_service.update_or_create(
            data=data, defaults=user_address_data
        )
