"""Defines the AppUser model representing an administrator or system user."""
from common.models import BaseUser
from common.utils import ModelPrefixRegistry
from fastapi_babel import lazy_gettext as _
from sqlmodel import Field


class AppUser(BaseUser, table=True):
    """Represents an administrator or system user responsible for managing application data."""

    __tablename__ = ModelPrefixRegistry.resolve(__name__, "appuser")
    __table_args__ = {
        "comment": "Administrator/System User to manage application data."
    }

    is_superuser: bool = Field(
        default=False, description=_("The user is a application superuser.")
    )
