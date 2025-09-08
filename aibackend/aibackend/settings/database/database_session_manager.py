"""Facilitate managing the lifecycle of database sessions."""
from typing import TYPE_CHECKING

from .database import DatabaseInitializer

if TYPE_CHECKING:
    from sqlalchemy.orm import Session


class DatabaseSessionManager:
    """Manage the lifecycle of database sessions."""

    def __init__(self) -> None:
        """
        Initialize the database session manager with a database initializer.

        This constructor initializes the database session manager, setting up the database initializer and
        session factory. The database initializer is responsible for configuring the database engine and session
        factory, while the session factory is used to create new database sessions.

        :return: None
        """
        self.database_initializer = DatabaseInitializer()

    def get_session(self) -> "Session":
        """
        Retrieve a new database session.

        This method provides a way to get a new database session instance. The session is created using the
        session factory configured in the database initializer.

        :return: A new database session instance.
        """
        return self.database_initializer.session_factory()
