"""Manage database sessions and transactions with context management."""

from typing import TYPE_CHECKING

from aibackend.common.enums import LoggingLevelEnum
from aibackend.common.logger import BaseLogger
from aibackend.settings.database.database_initializer import DatabaseInitializer

if TYPE_CHECKING:
    from types import TracebackType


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
        self.database_manager = DatabaseInitializer()
        self.logger = BaseLogger(instance=self)

    async def __aenter__(self):
        """
        Async context entry for DB operations.

        Ensures the database is initialized and ready.
        """
        await self.database_manager.init()
        return self

    async def __aexit__(
        self, exc_type: type, exc: BaseException, tb: "TracebackType"
    ) -> None:
        """
        Async context exit for DB operations.

        Ensures database connections are closed cleanly.

        Parameters
        ----------
        exc_type : type
            The type of exception thrown inside the context.
        exc : BaseException
            The exception instance thrown inside the context.
        tb : TracebackType
            The traceback of the exception thrown inside the context.

        Returns
        -------
        None
        """
        await self.database_manager.close()

    async def handle_commit(self, instance: object) -> None:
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
            await instance.save()  # 👈 saves directly
            self.logger.log_function(
                log_text="database operation",
                logger_type=LoggingLevelEnum.DEBUG,
                is_entry=False,
            )
        except Exception as e:
            self.logger.log_function(
                log_text=f"Database save failed: {e}",
                logger_type=LoggingLevelEnum.ERROR,
                is_entry=False,
            )
            raise
