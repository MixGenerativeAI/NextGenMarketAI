"""This module defines the base user model with common attributes and behaviors."""
from tortoise.fields import BooleanField, CharField

from .base_char_lengths import BaseCharLengths
from .base_model import BaseModel
from .soft_delete_model import SoftDeleteModel
from .timestamp_model import TimestampModel


class BaseUser(BaseModel, TimestampModel, SoftDeleteModel):
    """
    Base model for users.

    This model defines the common attributes and behaviors for users in the application.
    """

    email: str = CharField(
        unique=True,
        nullable=False,
        max_length=BaseCharLengths.CHAR_LEN_50,
        description="The email address of the user.",
    )
    password: str = CharField(
        max_length=BaseCharLengths.CHAR_LEN_32,
        nullable=False,
        description="The password of the user.",
    )
    is_active: bool = BooleanField(default=True, description="The user is active.")

    class Meta:
        abstract = True
