"""
Represent a data model with additional JSON data support.

This module defines the JSONDataModel class, which extends AbstractBase to include support for flexible JSON
data storage. The `json_data` field is constructed using JSONB type for efficient storage and querying on
supported databases, making it suitable for scenarios requiring non-standardized or dynamic schemas.
"""
from typing import Any, Dict, Optional

from fastapi_babel import lazy_gettext as _
from sqlalchemy.dialects.postgresql import JSONB
from sqlmodel import Field

from .abstract_base import AbstractBase


class JSONDataModel(AbstractBase):
    """
    Represent a data model with additional JSON data support.

    This class provides a field to store and manage additional JSON data, allowing for flexible schema support.
    The field leverages JSONB data type for efficient storage and querying in supported databases.

    :ivar json_data: Additional JSON data for flexible schema support.
    """

    json_data: Optional[Dict[str, Any]] = Field(
        sa_column=Field(
            sa_column_kwargs={"nullable": True, "default": dict},
            sa_column=JSONB,
        ),
        default_factory=dict,
        description=_("Additional JSON data for flexible schema support."),
    )
