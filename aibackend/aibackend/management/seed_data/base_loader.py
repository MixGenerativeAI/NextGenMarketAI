"""This module defines the `BaseLoader` class for loading seed data into the database from a CSV file."""
import csv
from pathlib import Path
from typing import Dict

from aibackend.common.enums import LogFunctionStateEnum, LoggingLevelEnum
from aibackend.common.logger import BaseLogger
from aibackend.settings.database import DatabaseInitializer
from aibackend.settings.env_config import EnvResolver


class BaseLoader:
    """Base class for loading seed data into the database from a CSV file."""

    CSV_PATH: Path = None

    def __init__(self) -> None:
        """
        Initialize the BaseLoader class.

        Checks if the subclass has defined the CSV_PATH attribute. If not, raises a ValueError.

        :raises ValueError: If the subclass has not defined the CSV_PATH attribute.
        """
        if not self.CSV_PATH:
            raise ValueError(f"{self.__class__.__name__} must define CSV_PATH.")
        self.env = EnvResolver.get_config()
        self.db_initializer = DatabaseInitializer(self.env.database_url)
        self.logger = BaseLogger(instance=self)

    async def run(self) -> None:
        """
        Populate data from a CSV file into the database.

        This method populates data from a CSV file into the database. It
        first initializes the database connection using
        `DatabaseInitializer.init()`, then reads the CSV file row by row,
        processing each row using the `process_row()` method. Finally,
        it closes the database connection using `DatabaseInitializer.close()`.

        :raises NotImplementedError: If `process_row()` is not implemented by the subclass.
        """
        self.logger.log_function(
            log_text=f"Populating Data for {self.__class__.__name__}",
            logger_type=LoggingLevelEnum.DEBUG,
            state=LogFunctionStateEnum.ENTRY,
        )
        await self.db_initializer.init()
        async for row in self._read_csv():
            await self.process_row(row)
        self.logger.log_function(
            log_text=f"Populated Data for {self.__class__.__name__}",
            logger_type=LoggingLevelEnum.DEBUG,
            state=LogFunctionStateEnum.EXIT,
        )
        await self.db_initializer.close()

    async def process_row(self, row: dict) -> NotImplementedError:
        """
        Process a single row from the CSV file.

        This method processes a single row from the CSV file and inserts the data
        into the database. Subclasses must implement this method.

        :param row: A dictionary containing the data from a single row in the CSV file.
        :raises NotImplementedError: If not implemented by the subclass.
        """
        raise NotImplementedError("Subclasses must implement process_row()")

    async def _read_csv(self) -> Dict:
        """
        Read a CSV file asynchronously and yields each row as a dictionary.

        This method opens a CSV file at the path defined by `CSV_PATH` and
        reads it asynchronously using the `csv` module. It yields each row
        from the CSV file as a dictionary.

        :yield: dict: A dictionary containing the data from a single row in the CSV file.
        """
        with open(self.CSV_PATH, newline="", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            for row in reader:
                yield row
