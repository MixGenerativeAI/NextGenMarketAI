"""Extend Session to add customized query and delete functionality."""
from typing import Any, Dict, Optional

from sqlalchemy.exc import NoResultFound
from sqlalchemy.orm import Session

from ..utils import SoftDeleteHandler


class BaseSessionQuerySet(Session):
    """
    Provide specialized behaviors for querying and deleting session objects.

    This class extends the base functionality to include custom handling for deleted objects by tracking their
    deletion status. It ensures soft deletes are correctly applied and filtered, while also overriding certain
    query methods to account for the delete status of objects.
    """

    def __init__(self, *args: Any, **kwargs: Any) -> None:
        """
        Initialize the class and configure the soft delete handler.

        This constructor initializes the class and sets up the soft delete handler for managing deletion
        operations in a controlled manner.

        :param args: Positional arguments are passed to the parent class initializer.
        :param kwargs: Keyword arguments are passed to the parent class initializer.
        """
        super().__init__(*args, **kwargs)
        self._soft_delete_handler = SoftDeleteHandler()

    def delete(self, instance: Any, erase: bool = False) -> None:
        """
        Delete an instance or mark it as deleted.

        :param instance: The instance to delete or mark as deleted.
        :param erase: Flag indicating whether to permanently erase the instance (True) or just mark it as
            deleted (False). Defaults to False.
        :return: None
        """
        if not erase:
            for attr, value in self._soft_delete_handler.get_delete_payload().items():
                setattr(instance, attr, value)
                self.add(instance)
        else:
            super().delete(instance)

    def get(self, entity: object, ident: Any) -> Optional[Any]:
        """
        Retrieve an object by its entity and identifier.

        Search for an object based on the provided entity and identifier. If the object exists and is marked
        as deleted (`is_deleted` attribute set to True), a `NoResultFound` exception will be raised. Otherwise,
        returns the matching object if found.

        :param entity: The entity type of the object being retrieved.
        :param ident: The identifier of the specific object within the entity.
        :return: The object matching the provided entity and identifier, or None if not found.
        :raises NoResultFound: If the object exists but is marked as deleted.
        """
        obj = super().get(entity, ident, populate_existing=True)
        if obj is not None and getattr(obj, "is_deleted", False):
            raise NoResultFound("No row was found when one was required.")
        return obj

    def filter_by(self, entity: object, **kwargs: Dict[str, Any]) -> Any:
        """
        Filter entities based on the provided attributes.

        This method filters entities using the attributes passed via `kwargs`.
        It also ensures that only non-deleted entities are returned by
        enforcing the condition of "is_deleted" set to False.

        :param entity: The database model to be queried.
        :param kwargs: Additional filtering conditions passed as keyword arguments.
        :return: The filtered query result.
        """
        kwargs.update({"is_deleted": False})
        return super().query(entity).filter_by(**kwargs)

    def restore(self, instance: Any) -> None:
        """
        Restore a given instance to its previous state.

        :param instance: The instance to be restored.
        """
        for attr, value in self._soft_delete_handler.get_rollback_payload().items():
            setattr(instance, attr, value)
        self.add(instance)
