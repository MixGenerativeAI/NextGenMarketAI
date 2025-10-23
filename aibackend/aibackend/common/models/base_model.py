"""Define the structure and behavior of a base model using SQLModel."""
from uuid import uuid4

from tortoise.fields import UUIDField


class BaseModel:
    """
    Represent the base model for database entities.

    This class provides a common foundation for creating uniquely identifiable database models with a UUID
    as the primary key. It is designed to be extended by other models to inherit functionality. The class
    ensures each model instance has a unique identifier.

    :ivar id: The unique identifier for the model instance.
    """

    id = UUIDField(
        pk=True, default=uuid4, description="Unique ID associated with this instance."
    )

    class Meta:
        abstract = True
