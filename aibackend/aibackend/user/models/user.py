"""This module contains the User model for the application."""

from common.models import BaseCharLengths, BaseUser
from tortoise.fields import CharEnumField, CharField, IntField
from tortoise.models import Model
from user.enums import Gender, UserType


class User(BaseUser, Model):
    """Model for a user in the application."""

    username: str = CharField(
        max_length=BaseCharLengths.CHAR_LEN_20, description="Username of user."
    )

    gender: Gender = CharEnumField(
        Gender,
        default=Gender.MALE,
        description="The gender of the user. Choices: Male, Female, Other",
    )

    phone: str = IntField(
        description="The phone number of the user.",
    )

    user_type: UserType = CharEnumField(
        UserType,
        default=UserType.CONSUMER,
        description="The type of the user.",
    )

    class Meta:
        table = "user"  # TODO: This need to check as this is not working
        table_description = "Real time user/customer."
