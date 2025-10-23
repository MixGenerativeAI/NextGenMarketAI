"""Provide a base service class that delegates attribute access to a repository object."""
from typing import TYPE_CHECKING, Any

from aibackend.common.logger import BaseLogger

if TYPE_CHECKING:
    from common.repositories import BaseRepository


class BaseService:
    """
    Provide a base service class that delegates attribute access to a repository object.

    This class serves as a base for services that rely on a repository for data retrieval and manipulation.
    It facilitates seamless attribute delegation to the provided repository, simplifying service implementation.

    :ivar repository: The repository instance is used for delegating attribute access.
    """

    def __init__(self, repository: "BaseRepository") -> None:
        """
        Initialize the object with the provided repository.

        The constructor assigns the given repository instance to be used for data manipulation and interactions
        within the class. This ensures that all database-related operations are managed through a consistent
        repository interface.

        :param repository: The repository instance to manage data operations.
        """
        self.repository = repository
        self.logger = BaseLogger(instance=self)

    def __getattr__(self, name: str) -> Any:
        """
        Delegate the attribute access to the underlying repository.

        This method allows the current object to delegate the retrieval of attributes not explicitly defined
        within itself to the `repository` attribute. If the requested attribute is not found in the current
        object, this method checks and retrieves it from the `repository` instance.

        :param name: The name of the attribute to retrieve.
        :return: The value of the named attribute in the `repository`.
        """
        return getattr(self.repository, name)
