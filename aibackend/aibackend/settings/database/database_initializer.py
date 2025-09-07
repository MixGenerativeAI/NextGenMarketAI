"""Database configuration and initialization module."""
from typing import Dict

from tortoise import Tortoise

from aibackend.common.utils import ModelModuleResolver
from aibackend.settings.base import INSTALLED_APPS


class DatabaseInitializer:
    """Initialize the database connection and schemas with Tortoise ORM."""

    def __init__(
        self, db_url: str = "postgres://postgres:root@localhost:5432/nextgen"
    ) -> None:
        """
        Initialize the database connection and configuration for Tortoise ORM.

        Parameters
        ----------
        db_url : str, optional
            The PostgreSQL database URL to connect to. Defaults to
            "postgres://postgres:root@localhost:5432/nextgen".
        """
        self.db_url = db_url
        self.apps = INSTALLED_APPS

    def _generate_tortoise_orm_dict(self) -> Dict:
        return {
            "connections": {"default": self.db_url},
            "apps": {
                app.split(".")[-1]: {  # use last part as app name, e.g. "user"
                    "models": ModelModuleResolver.modules_for_app(app),
                    "default_connection": "default",
                }
                for app in self.apps
            },
        }

    async def init(self) -> None:
        """
        Initialize Tortoise ORM and generate schemas.

        The configuration is generated using the `_generate_tortoise_orm_dict` method.
        """
        await Tortoise.init(config=self._generate_tortoise_orm_dict())
        await Tortoise.generate_schemas()

    async def close(self) -> None:
        """Close Tortoise ORM connections."""
        await Tortoise.close_connections()
