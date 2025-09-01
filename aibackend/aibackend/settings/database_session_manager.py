"""Facilitate managing the lifecycle of database sessions."""

from typing import TYPE_CHECKING, Any, Optional

from .database import SessionLocal

if TYPE_CHECKING:
    from sqlalchemy.orm import Session


class DatabaseSessionManager:
    """Manage database session lifecycle."""

    def __init__(self) -> None:
        """
        Initialize the class instance.

        The constructor initializes the instance of the class. It creates an uninitialized '_session'
        which is intended for internal use only.

        Attributes
            session : Optional["Session"]
                Represents the session object which can be initialized or remain as None.
        """
        self._session: Optional["Session"] = None

    def __enter__(self) -> "Session":
        """
        Enter the runtime context related to this object.

        Open a new database session and return it. This method is typically used with the `with` statement
        to ensure the session is properly opened and managed.

        :return: Returns a new database session.
        """
        self._session = SessionLocal()
        return self._session

    def __exit__(self, exc_type: Any, exc_val: Any, exc_tb: Any) -> None:
        """
        Handle the cleanup process when exiting a context managed session.

        Upon normal exit, it commits the active session. In case of an exception, the session rolls back instead.
        Finally, it ensures that the session is properly closed regardless of the outcome.

        :param
            exc_type: The exception type, if an exception occurred. If no exception, this is None.
            exc_val: The exception value, if an exception occurred. If no exception, this is None.
            exc_tb: The traceback object, if an exception occurred. If no exception, this is None.
        """
        try:
            if exc_type is None:
                self._session.commit()
            else:
                self._session.rollback()
        finally:
            self._session.close()

    @property
    def session(self) -> "Session":
        """
        Provide a session instance.

        This property provides a new instance of the `Session` class by calling `SessionLocal()`. It ensures
        that a session is readily available for use.

        :return: A new instance of the `Session` object created by `SessionLocal`.
        """
        return SessionLocal()
