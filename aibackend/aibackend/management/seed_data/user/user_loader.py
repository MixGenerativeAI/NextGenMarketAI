"""Module for loading user data from a CSV file into the database."""
from pathlib import Path

from aibackend.management.seed_data.base_loader import BaseLoader
from aibackend.user.services import UserServices


class UserLoader(BaseLoader):
    """Processor for loading user data from a CSV file."""

    CSV_PATH = Path("aibackend/storage/intial_dataset/user.csv")

    def __init__(self):
        """Initialize user loader."""
        super().__init__()
        self.user_services = UserServices()

    async def process_row(self, row: dict) -> None:
        """
        Process a single row from the CSV file.

        This method processes a single row from the CSV file and inserts the data
        into the database. It takes a dictionary containing the data from a
        single row in the CSV file and creates a new user instance using the
        UserService.

        :param row: A dictionary containing the data from a single row in the CSV file.
        :raises NotImplementedError: If not implemented by the subclass.
        """
        data: dict = {"email": row["email"]}
        defaults: dict = {
            "gender": row["gender"],
            "phone": row["phone"],
            "username": row["username"],
            "user_type": row["user_type"],
            "password": row["password"],
        }
        await self.user_services.user_service.update_or_create(
            data=data, defaults=defaults
        )
