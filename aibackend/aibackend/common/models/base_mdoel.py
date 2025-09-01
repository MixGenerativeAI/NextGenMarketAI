"""Define the structure and behavior of a base model using SQLModel."""

from typing import Optional

from fastapi_babel import lazy_gettext as _
from sqlmodel import Field, SQLModel


class BaseModel(SQLModel):
    """
    Define the structure and behavior of a base model using SQLModel.

    This class serves as a foundational model with properties and configurations that can be inherited by other
    models. It facilitates database interactions and includes an identifier for each instance.

    :ivar id: Unique Identifier for the instance.
    :type id: int, optional
    """

    id: Optional[int] = Field(
        default=None,
        primary_key=True,
        description=_("Unique Identifier for the instance."),
    )
