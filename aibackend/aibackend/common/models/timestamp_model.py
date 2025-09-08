"""Provide timestamping functionality for models."""
import datetime
from typing import Optional

from fastapi_babel import lazy_gettext as _
from sqlmodel import Field

from .abstract_base_model import AbstractBaseModel


class TimestampModel(AbstractBaseModel):
    """
    Handle timestamping for models with creation and update timestamps.

    This class is used as a base model to automatically include `created_at` and `updated_at` timestamp fields.
    The `created_at` field holds the timestamp when the record was created, and the `updated_at` field keeps
    track of the last update timestamp. It ensures consistent time-tracking across models by leveraging default
    and optional field specifications.

    :ivar created_at: Timestamp when the record was created. Required and non-nullable.
    :ivar updated_at: Timestamp when the record was last updated. Nullable by default.
    """

    created_at: datetime.datetime = Field(
        default_factory=datetime.datetime.utcnow,
        nullable=False,
        description=_("Timestamp when the record was created."),
    )
    updated_at: Optional[datetime.datetime] = Field(
        default=None,
        description=_("Timestamp when the record was last updated."),
    )
