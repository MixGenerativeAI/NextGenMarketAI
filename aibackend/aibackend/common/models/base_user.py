"""This module defines the base user model with common attributes and behaviors."""
from fastapi_babel import lazy_gettext as _
from pydantic import EmailStr
from sqlmodel import Field

from .abstract_base_model import AbstractBaseModel
from .base_char_lengths import BaseCharLengths
from .base_model import BaseModel
from .soft_delete_model import SoftDeleteModel
from .timestamp_model import TimestampModel


class BaseUser(BaseModel, TimestampModel, SoftDeleteModel, AbstractBaseModel):
    """
    Base model for users.

    This model defines the common attributes and behaviors for users in the application.
    """

    email: EmailStr = Field(
        unique=True,
        nullable=False,
        max_length=BaseCharLengths.CHAR_LEN_50,
        description=_("The email address of the user."),
    )
    password: str = Field(nullable=False, description=_("The password of the user."))
    is_active: bool = Field(default=True, description=_("The user is active."))
