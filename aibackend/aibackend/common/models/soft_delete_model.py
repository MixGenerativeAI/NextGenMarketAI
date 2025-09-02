"""Provide functionality for a model with soft delete capabilities."""
import datetime
from typing import Optional

from fastapi_babel import lazy_gettext as _
from sqlmodel import Field

from .abstract_base_model import AbstractBaseModel


class SoftDeleteModel(AbstractBaseModel):
    """
    Represent a model with soft delete functionality.

    This class provides attributes and functionality to support soft deletion of objects. Objects can be marked
    as deleted without being removed from the database. The `is_deleted` flag indicates whether the object
    is deleted, and `deleted_at` holds the timestamp when the object was deleted.

    :ivar is_deleted: Flag representing whether the object is marked as deleted.
    :ivar deleted_at: Timestamp indicating when the object was deleted.
    """

    is_deleted: bool = Field(
        default=False,
        description=_("Flag representing whether the object is deleted."),
        nullable=False,
    )
    deleted_at: Optional[datetime.datetime] = Field(
        default=None,
        description=_("Timestamp when the object was deleted."),
        nullable=True,
    )
