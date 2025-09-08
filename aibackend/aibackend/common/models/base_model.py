"""Define the structure and behavior of a base model using SQLModel."""
from uuid import UUID, uuid4

from fastapi_babel import lazy_gettext as _
from sqlmodel import Field

from .abstract_base_model import AbstractBaseModel


class BaseModel(AbstractBaseModel):
    """
    Represent the base model for database entities.

    This class provides a common foundation for creating uniquely identifiable database models with a UUID
    as the primary key. It is designed to be extended by other models to inherit functionality. The class
    ensures each model instance has a unique identifier.

    :ivar id: The unique identifier for the model instance.
    """

    id: UUID = Field(
        default_factory=uuid4,
        primary_key=True,
        description=_("ID"),
        index=True,
    )
