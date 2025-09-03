"""Extend Session to add customized query and delete functionality."""
import datetime
from typing import Any, Dict, Optional

from sqlalchemy.exc import NoResultFound
from sqlalchemy.orm import Session


class BaseSessionQuerySet(Session):
    """
    Provide specialized behaviors for querying and deleting session objects.

    This class extends the base functionality to include custom handling for deleted objects by tracking their
    deletion status. It ensures soft deletes are correctly applied and filtered, while also overriding certain
    query methods to account for the delete status of objects.
    """

    def delete(self, instance: Any) -> None:
        """
        Mark an instance as deleted.

        This method sets the `is_deleted` flag of the provided instance to True and assigns the current UTC
        datetime to its `deleted_at` attribute. The instance is then added to the session, and the session is
        flushed and expired for the instance.

        :param instance: The instance to be marked as deleted.
        """
        instance.is_deleted = True
        instance.deleted_at = datetime.datetime.utcnow()
        self.add(instance)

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
