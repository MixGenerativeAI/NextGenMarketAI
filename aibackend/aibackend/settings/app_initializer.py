"""Class-based FastAPI application initializer."""
from fastapi import FastAPI

from aibackend.common.routers.base_api_router import base_api_router
from aibackend.settings.database.database_initializer import DatabaseInitializer


class AppInitializer:
    """Encapsulates FastAPI application creation and lifecycle management."""

    def __init__(self) -> None:
        """
        Initialize the FastAPI application.

        This constructor initializes the FastAPI application and
        all its dependencies, such as the database initializer.
        It also configures the application's routes and lifecycle
        events.
        """
        self.app = FastAPI()
        self._configure_routes()
        self._configure_events()

    def _configure_routes(self) -> None:
        """Register application routes."""
        self.app.include_router(base_api_router)

    def _configure_events(self) -> None:
        """Register startup and shutdown events."""

        @self.app.on_event("startup")
        async def startup_event() -> None:
            """Initialize Tortoise ORM and generate database schemas on application startup."""
            db_initializer = DatabaseInitializer()
            await db_initializer.init()

        @self.app.on_event("shutdown")
        async def shutdown_event() -> None:
            """Close Tortoise ORM connections on application shutdown."""
            db_initializer = DatabaseInitializer()
            await db_initializer.close()

    def get_app(self) -> FastAPI:
        """Return the configured FastAPI app instance."""
        return self.app
