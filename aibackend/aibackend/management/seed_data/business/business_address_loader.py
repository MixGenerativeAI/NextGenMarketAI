"""Module for loading business address data from a CSV file into the database."""
from pathlib import Path

from aibackend.business.services import BusinessAddressService, BusinessDetailsService
from aibackend.management.seed_data.base_loader import BaseLoader


class BusinessAddressLoader(BaseLoader):
    """Module for loading business address data from a CSV file into the database."""

    CSV_PATH = Path("aibackend/storage/intial_dataset/business_address.csv")

    def __init__(self):
        """
        Initialize business address loader.

        This constructor calls the parent class's constructor, then initializes
        the BusinessAddressService and BusinessDetailsService instances which are used
        to create new business address instances.
        """
        super().__init__()
        self.business_address_service = BusinessAddressService()
        self.business_details_service = BusinessDetailsService()

    async def process_row(self, row: dict) -> None:
        """
        Process a single row from the CSV file.

        This method processes a single row from the CSV file and inserts the data
        into the database. It takes a dictionary containing the data from a
        single row in the CSV file and creates a new business address instance
        using the BusinessAddressService and BusinessDetailsService.

        :param row: A dictionary containing the data from a single row in the CSV file.
        :raises NotImplementedError: If not implemented by the subclass.
        """
        business_details_instance = await (
            await self.business_details_service.get_all(
                filters={"business_name": row["business_details"]}
            )
        ).first()
        data: dict = {
            "business_details": business_details_instance,
        }
        default_data: dict = {
            "state": row["state"],
            "city": row["city"],
            "country": row["country"],
            "street_address": row["street_address"],
            "address_type": row["address_type"],
        }
        await self.business_address_service.update_or_create(
            data=data, defaults=default_data
        )
