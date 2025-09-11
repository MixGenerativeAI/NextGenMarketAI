"""Provide functionality for a model with soft delete capabilities."""
import datetime
from typing import Optional

from tortoise.fields import BooleanField, DatetimeField


class SoftDeleteModel:
    """
    Represent a model with soft delete functionality.

    This class provides attributes and functionality to support soft deletion of objects. Objects can be marked
    as deleted without being removed from the database. The `is_deleted` flag indicates whether the object
    is deleted, and `deleted_at` holds the timestamp when the object was deleted.

    :ivar is_deleted: Flag representing whether the object is marked as deleted.
    :ivar deleted_at: Timestamp indicating when the object was deleted.
    """

    is_deleted: bool = BooleanField(
        default=False,
        description="Flag representing whether the object is deleted.",
    )
    deleted_at: Optional[datetime.datetime] = DatetimeField(
        description="Timestamp when the object was deleted.",
        auto_now_add=True,
    )

    class Meta:
        abstract = True
