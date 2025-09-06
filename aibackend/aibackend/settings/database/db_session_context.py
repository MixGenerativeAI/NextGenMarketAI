"""Manage database sessions and transactions with context management."""
from typing import TYPE_CHECKING

from aibackend.common.enums import LoggingLevelEnum
from aibackend.common.logger import BaseLogger

from .database_session_manager import DatabaseSessionManager

if TYPE_CHECKING:
    from sqlalchemy.orm import Session


class DBSessionContext:
    """
    Provide context management for database session.

    This class manages a database session, allowing for the handling of database transactions within a
    context manager. It ensures that the sessions are properly committed or rolled back upon
    completion or in case of exceptions, respectively.
    """

    def __init__(self):
        """
        Initialize the object and set up necessary dependencies.

        This constructor initializes the database session and logger for the object, enabling interaction with the
        database and logging of operations.

        Attributes
        ----------
        db : Session
            Database session instance provided by `DatabaseSessionManager`.
        logger : BaseLogger
            Logger instance configured for the object.
        """
        self.database_manager = DatabaseSessionManager()
        self.db: "Session" = self.database_manager.get_session()
        self.logger = BaseLogger(instance=self)

    def __enter__(self) -> "Session":
        """
        Establish a context management protocol for the session.

        This method allows the object to be used in a `with` statement, providing the database session for the
        duration of the block.

        :return: The database session managed by the context.
        """
        return self.db

    def handle_commit(self, instance: object) -> None:
        """
        Handle the database commit operation for the given instance.

        Attempts to commit the database operations and refresh the given instance, ensuring its state is updated.
        Rolls back the transaction if an exception occurs during the commit process.

        :param instance: The database objects instance to commit and refresh.
        :return: None
        """
        self.logger.log_function(
            log_text="Executing commit operation",
            logger_type=LoggingLevelEnum.DEBUG,
            is_entry=True,
        )
        try:
            self.db.commit()
            self.db.flush()
            self.db.expire(instance)
            self.db.refresh(instance)
            self.db.invalidate()
            self.logger.log_function(
                log_text="database operation",
                logger_type=LoggingLevelEnum.DEBUG,
                is_entry=False,
            )
        except Exception:
            self.db.rollback()
            raise
