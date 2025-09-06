"""Defines the AppUser model representing an administrator or system user."""
from common.models import BaseUser
from tortoise.fields import BooleanField


class AppUser(BaseUser):
    """Represents an administrator or system user responsible for managing application data."""

    is_superuser: bool = BooleanField(
        default=False, description="The user is a application superuser."
    )

    class Meta:
        table_description = "Administrator/System User to manage application data."
