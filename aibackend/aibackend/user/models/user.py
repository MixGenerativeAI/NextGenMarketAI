"""This module contains the User model for the application."""
from typing import TYPE_CHECKING, List

from fastapi_babel import lazy_gettext as _
from sqlmodel import Field, Relationship

from aibackend.common.models import BaseCharLengths, BaseUser
from aibackend.common.utils import ModelPrefixRegistry
from aibackend.user.enums import Gender, UserType

if TYPE_CHECKING:
    from business.models import BusinessDetails

    from .user_address import UserAddress
    from .user_finance_log_model import UserFinanceLog


class User(BaseUser, table=True):
    """Model for a user in the application."""

    __tablename__ = ModelPrefixRegistry.resolve(__name__, "user")
    __table_args__ = {"comment": "Real time user/customer."}

    username: str = Field(
        max_length=BaseCharLengths.CHAR_LEN_20, description=_("Username of user.")
    )

    gender: Gender = Field(
        default=Gender.MALE,
        description=_("The gender of the user. Choices: Male, Female, Other"),
    )

    phone: str = Field(
        max_length=BaseCharLengths.CHAR_LEN_50,
        description=_("The phone number of the user."),
    )

    user_type: UserType = Field(
        default=UserType.CONSUMER,
        description=_("The type of the user."),
    )
    user_address: List["UserAddress"] = Relationship(back_populates="user")
    business_details: List["BusinessDetails"] = Relationship(back_populates="user")
    user_finance_log: List["UserFinanceLog"] = Relationship(back_populates="user")
