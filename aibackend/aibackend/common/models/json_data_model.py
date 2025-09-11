"""
Represent a data model with additional JSON data support.

This module defines the JSONDataModel class, which extends AbstractBase to include support for flexible JSON
data storage. The `json_data` field is constructed using JSONB type for efficient storage and querying on
supported databases, making it suitable for scenarios requiring non-standardized or dynamic schemas.
"""
from typing import Any, Dict, Optional

from tortoise.fields import JSONField


class JSONDataModel:
    """
    Represent a data model with additional JSON data support.

    This class provides a field to store and manage additional JSON data, allowing for flexible schema support.
    The field leverages JSONB data type for efficient storage and querying in supported databases.

    :ivar json_data: Additional JSON data for flexible schema support.
    """

    json_data: Optional[Dict[str, Any]] = JSONField(
        default_factory=dict,
        description="Additional JSON data for data support.",
    )

    class Meta:
        abstract = True
