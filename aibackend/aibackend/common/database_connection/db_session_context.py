"""Manage database sessions and transactions with context management."""
from typing import TYPE_CHECKING

from common.enums import LogFunctionStateEnum, LoggingLevelEnum
from common.logger import BaseLogger
from settings import DatabaseSessionManager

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
        self.db: "Session" = DatabaseSessionManager().session
        self.logger = BaseLogger(instance=self)

    def __enter__(self) -> "Session":
        """
        Establish a context management protocol for the session.

        This method allows the object to be used in a `with` statement, providing the database session for the
        duration of the block.

        :return: The database session managed by the context.
        """
        return self.db

    def handle_commit(self) -> None:
        """
        Handle commit operation to the database.

        This method attempts to perform a commit operation on the database. If the commit fails, it rolls back
        the operation to maintain database integrity.

        :raises Exception: If an error occurs during the commit operation.
        """
        self.logger.log_function(
            log_text="Executing commit operation",
            logger_type=LoggingLevelEnum.DEBUG,
            state=LogFunctionStateEnum.ENTRY,
        )
        try:
            self.db.commit()
        except Exception:
            self.db.rollback()
            raise
