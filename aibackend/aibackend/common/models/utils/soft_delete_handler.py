"""Provide soft deletion and rollback handling for entities."""
from datetime import datetime
from typing import Dict


class SoftDeleteHandler:
    """
    Handle soft deletion and rollback functionality for entities.

    This class provides methods to generate payloads for soft deletion and rollback operations. It is designed to
    facilitate tracking of entity states related to soft deletion by generating dictionaries containing relevant
    information about deletion status and associated timestamps.

    """

    def get_delete_payload(self) -> Dict[str, bool | datetime]:
        """
        Generate a payload for deleting an entity.

        This method creates a dictionary payload containing information about an entity's deletion status and
        timestamp.

        :return: A dictionary with deletion status and timestamp.
        """
        return {"is_deleted": True, "deleted_at": datetime.datetime.utcnow()}

    def get_rollback_payload(self) -> Dict[str, bool | None]:
        """
        Generate a rollback payload dictionary for an operation.

        This method returns a dictionary containing default values for rollback operation attributes.
        The dictionary includes keys that indicate whether an entry is deleted and its deletion timestamp.

        :return: A dictionary with default values for rollback operation attributes.
        """
        return {"is_deleted": False, "deleted_at": None}
