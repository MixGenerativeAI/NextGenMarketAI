"""Defines the AppUser model representing an administrator or system user."""
from common.models import BaseModel
from common.utils import ModelPrefixRegistry


class AppUser(BaseModel, table=True):
    """Represents an administrator or system user responsible for managing application data."""

    __tablename__ = ModelPrefixRegistry.resolve(__name__, "appuser")
    __table_args__ = {
        "comment": "Administrator/System User to manage application data."
    }
