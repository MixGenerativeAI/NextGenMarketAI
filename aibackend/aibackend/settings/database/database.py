"""Database configuration and initialization module."""
import os

from sqlalchemy.orm import sessionmaker
from sqlmodel import create_engine

from aibackend.common.models.queryset import BaseSessionQuerySet

DATABASE_URL: str = "postgresql+psycopg2://postgres:root@localhost:5432/nextgen"  # TODO: This would be dynamic [env config]


class DatabaseInitializer:
    """Initialize the database connection and session factory."""

    def __init__(
        self,
    ):
        """
        Initialize the database initializer.

        This constructor creates a database engine and session maker for the given database URL.
        The database URL is taken from the environment variable "DATABASE_URL", or defaults to
        a local SQLite database if not present.

        Attributes
        ----------
        db_url : str
            The database URL to use for connecting to the database.
        engine : Engine
            The database engine instance.
        session_factory : sessionmaker
            A session maker bound to the database engine.
        """
        self.db_url = os.getenv("DATABASE_URL", DATABASE_URL)
        self.engine = create_engine(self.db_url, echo=False)
        self.session_factory = sessionmaker(
            autocommit=False,
            autoflush=False,
            bind=self.engine,
            class_=BaseSessionQuerySet,
        )
