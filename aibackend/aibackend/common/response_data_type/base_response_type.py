"""This module defines the `BaseResponseType` class."""
from dataclasses import asdict, dataclass, field
from datetime import datetime
from typing import Any, Dict, Optional


@dataclass
class BaseResponseType:
    """
    Represent a standard API response.

    This class is designed to encapsulate the common structure of an API response, including success status,
    message, optional data, errors, and a timestamp. It provides a method to easily convert its instance
    into a dictionary for serialization or logging purposes.

    :ivar success: Indicates the success status of the API response.
    :ivar message: Provides a descriptive message about the API response.
    :ivar data: Contains optional data associated with the API response.
    :ivar errors: Holds optional error details in a dictionary format.
    :ivar timestamp: Captures the time the response was created, in ISO 8601 format.
    """

    success: bool
    message: Optional[Any] = None
    data: Optional[Any] = None
    errors: Optional[Dict[str, Any]] = None
    timestamp: str = field(default_factory=lambda: datetime.utcnow().isoformat())

    def to_dict(self) -> Dict[str, Any]:
        """
        Convert the instance to a dictionary.

        This method uses the `asdict` function from `dataclasses` to transform the instance into a dictionary,
        making it easier to serialize or inspect the object's attributes.

        :return: A dictionary representation of the instance's attributes.
        """
        return asdict(self)
