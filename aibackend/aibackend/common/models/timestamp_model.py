"""Provide timestamping functionality for models."""
import datetime
from typing import Optional

from tortoise.fields import DatetimeField


class TimestampModel:
    """
    Handle timestamping for models with creation and update timestamps.

    This class is used as a base model to automatically include `created_at` and `updated_at` timestamp fields.
    The `created_at` field holds the timestamp when the record was created, and the `updated_at` field keeps
    track of the last update timestamp. It ensures consistent time-tracking across models by leveraging default
    and optional field specifications.

    :ivar created_at: Timestamp when the record was created. Required and non-nullable.
    :ivar updated_at: Timestamp when the record was last updated. Nullable by default.
    """

    created_at: datetime.datetime = DatetimeField(
        default_factory=datetime.datetime.utcnow,
        nullable=False,
        description="Timestamp when the record was created.",
    )
    updated_at: Optional[datetime.datetime] = DatetimeField(
        default=None,
        description="Timestamp when the record was last updated.",
    )

    class Meta:
        abstract = True
