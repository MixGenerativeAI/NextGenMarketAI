"""This module defines the BaseAddress model, which serves as a foundational address model for other address models to extend."""
from tortoise.fields import CharEnumField, CharField, TextField

from ..enums import AddressTypeEnum
from .base_char_lengths import BaseCharLengths
from .base_model import BaseModel
from .soft_delete_model import SoftDeleteModel
from .timestamp_model import TimestampModel


class BaseAddress(BaseModel, SoftDeleteModel, TimestampModel):
    """This class represents a base address model that can be extended by other address models."""

    city: str = CharField(
        max_length=BaseCharLengths.CHAR_LEN_20, description="city", nullable=False
    )
    state: str = CharField(
        max_length=BaseCharLengths.CHAR_LEN_32, description="state", nullable=False
    )
    country: str = CharField(
        max_length=BaseCharLengths.CHAR_LEN_20, description="country", nullable=False
    )
    street_address: str = TextField(description="street address", nullable=True)
    address_type: AddressTypeEnum = CharEnumField(
        AddressTypeEnum,
        default=AddressTypeEnum.HOME,
        description="Address of the user.",
    )

    class Meta:
        abstract = True
