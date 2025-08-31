"""
Manage database session context efficiently.

This module defines a class for managing database session contexts. It provides a context manager
for handling database interaction sessions carefully and effectively, ensuring resources are properly
managed and disposed of. It simplifies the interaction with database sessions while enforcing cleanup.

Classes:
    - DBSessionContext: A context manager for database sessions.

Dependencies:
    - sqlalchemy.orm.Session: Required for database session interaction.
"""
from sqlalchemy.orm import Session


class DBSessionContext:
    """
    Manage database session context efficiently.

    This class provides a context manager for handling database sessions, ensuring proper usage and cleanup.
    The session is passed during initialization and can be used throughout the lifetime of this context.

    :ivar db: Database session object used for interacting with the database.
    :type db: Session
    """
    def __init__(self, db: Session):
        """
        Initialize the instance with a database session.

        This constructor sets the database session for the instance, which will be used
        for interactions with the database.

        :param db: Database session used for interacting with the database.
        :type db: Session
        """
        self.db = db

    def __enter__(self):
        return self.db

    def handle_commit(self, exc_type):
        if exc_type:
            self.db.rollback()
        else:
            try:
                self.db.commit()
            except Exception:
                self.db.rollback()
                raise
            finally:
                self.db.close()
        return False
