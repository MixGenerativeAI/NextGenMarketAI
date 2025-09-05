"""This module defines the BaseAddress model, which serves as a foundational address model for other address models to extend."""
from fastapi_babel import lazy_gettext as _
from sqlmodel import Field

from ..enums import AddressType
from .base_char_lengths import BaseCharLengths
from .base_model import BaseModel
from .soft_delete_model import SoftDeleteModel
from .timestamp_model import TimestampModel


class BaseAddress(BaseModel, SoftDeleteModel, TimestampModel, table=False):
    """This class represents a base address model that can be extended by other address models."""

    city: str = Field(
        max_length=BaseCharLengths.CHAR_LEN_20, description=_("city"), nullable=False
    )
    state: str = Field(
        max_length=BaseCharLengths.CHAR_LEN_32, description=_("state"), nullable=False
    )
    country: str = Field(
        max_length=BaseCharLengths.CHAR_LEN_20, description=_("country"), nullable=False
    )
    street_address: str = Field(description=_("street address"), nullable=True)
    address_type: AddressType = Field(
        default=AddressType.HOME,
        description=_("Address of the user."),
    )
