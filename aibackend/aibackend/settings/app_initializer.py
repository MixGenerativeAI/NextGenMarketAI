"""Class-based FastAPI application initializer."""
from typing import Any

from fastapi import FastAPI

from aibackend.common.enums import LogFunctionStateEnum, LoggingLevelEnum
from aibackend.common.logger import BaseLogger
from aibackend.common.routers.base_api_router import base_api_router
from aibackend.settings.database.database_initializer import DatabaseInitializer
from aibackend.settings.env_config import EnvResolver


class AppInitializer(FastAPI):
    """Encapsulates FastAPI application creation and lifecycle management."""

    def __init__(self, *args: Any, **kwargs: Any) -> None:
        """
        Initialize the FastAPI application instance.

        This constructor initializes the base FastAPI application class and performs the following operations:

        1. Resolve the environment configuration using `EnvResolver`.
        2. Configure the application routes using `AppInitializer._configure_routes`.
        3. Configure the application events using `AppInitializer._configure_events`.
        4. Initialize the logger using `BaseLogger`.

        :param args: Positional arguments are passed to the parent class initializer.
        :param kwargs: Keyword arguments are passed to the parent class initializer.
        :return: None
        """
        super().__init__(*args, **kwargs)
        self.env = EnvResolver.get_config()
        self._configure_routes()
        self._configure_events()
        self.logger = BaseLogger(instance=self)

    def _configure_routes(self) -> None:
        """Register application routes."""
        self.include_router(base_api_router)

    def _configure_events(self) -> None:
        """Register startup and shutdown events."""

        @self.on_event("startup")
        async def startup_event() -> None:
            """Initialize Tortoise ORM and generate database schemas on application startup."""
            self.logger.log_function(
                log_text="Starting Tortoise ORM database initialization",
                logger_type=LoggingLevelEnum.DEBUG,
                state=LogFunctionStateEnum.ENTRY,
            )
            db_initializer = DatabaseInitializer(self.env.database_url)
            await db_initializer.init()

        @self.on_event("shutdown")
        async def shutdown_event() -> None:
            """Close Tortoise ORM connections on application shutdown."""
            self.logger.log_function(
                log_text="Shutting down Tortoise ORM connections",
                logger_type=LoggingLevelEnum.DEBUG,
                state=LogFunctionStateEnum.EXIT,
            )
            db_initializer = DatabaseInitializer(self.env.database_url)
            await db_initializer.close()
