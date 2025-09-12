"""Database configuration and initialization module."""
from typing import Dict

from tortoise import Tortoise

from aibackend.common.enums import LoggingLevelEnum
from aibackend.common.logger import BaseLogger
from aibackend.settings.base import INSTALLED_APPS


class DatabaseInitializer:
    """Initialize the database connection and schemas with Tortoise ORM."""

    def __init__(self, db_url: str) -> None:
        """
        Initialize the database connection and configuration for Tortoise ORM.

        Parameters
        ----------
        db_url : str, optional
            The PostgreSQL database URL to connect to.
        """
        self.logger = BaseLogger(instance=self)
        self.db_url = db_url
        self.apps = INSTALLED_APPS

    def generate_tortoise_orm_dict(self) -> Dict:
        """
        Generate a dictionary configuration for Tortoise ORM.

        This configuration includes the database connection URL and installed
        apps for the database. The configuration is used to initialize Tortoise
        ORM and generate schemas.

        Returns
        -------
        Dict
            A dictionary configuration for Tortoise ORM.
        """
        models_list = [f"{app}.models" for app in self.apps]
        models_list.append("aerich.models")

        return {
            "connections": {"default": self.db_url},
            "apps": {
                "models": {  # 👈 one unified app (matches your working config)
                    "models": models_list,
                    "default_connection": "default",
                },
            },
        }

    # TODO
    """
           "connections": {
                "default": {
                    "engine": "tortoise.backends.asyncpg",
                    "credentials": {
                        "database": "nextgen",
                        "host": "localhost",
                        "password": "root",
                        "port": 5432,
                        "user": "postgres",
                    },
                }
            }
            """

    async def init(self) -> None:
        """
        Initialize Tortoise ORM and generate schemas.

        The configuration is generated using the `_generate_tortoise_orm_dict` method.
        """
        self.logger.log_function(
            log_text="Generating Tortoise ORM database configurations",
            logger_type=LoggingLevelEnum.DEBUG,
            is_entry=True,
            arguments={"database": self.db_url},
        )
        await Tortoise.init(config=self.generate_tortoise_orm_dict())
        await Tortoise.generate_schemas()

    async def close(self) -> None:
        """Close Tortoise ORM connections."""
        await Tortoise.close_connections()
