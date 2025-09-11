"""Defines the AppUser model representing an administrator or system user."""
from tortoise.fields import BooleanField
from tortoise.models import Model

from aibackend.common.models import BaseUser


class AppUser(BaseUser, Model):
    """Represents an administrator or system user responsible for managing application data."""

    is_superuser: bool = BooleanField(
        default=False, description="The user is a application superuser."
    )

    class Meta:
        table = "administrator_app_user"
        table_description = "Administrator/System User to manage application data."
