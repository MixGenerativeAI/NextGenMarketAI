"""This module defines the `BaseResponseType` class."""
from dataclasses import asdict, field
from datetime import datetime
from typing import Any, Dict, Optional

from pydantic.dataclasses import dataclass

from aibackend.settings.env_config import EnvResolver


@dataclass
class BaseResponseType:
    """
    Represent a standard API response.

    This class is designed to encapsulate the common structure of an API response, including success status,
    message, optional data, errors, version information, and a timestamp. It provides a method to easily convert
    its instance into a dictionary for serialization or logging purposes.

    :ivar success: Indicates the success status of the API response.
    :ivar message: Provides a descriptive message about the API response.
    :ivar errors: Holds optional error details in a dictionary format.
    :ivar timestamp: Captures the time the response was created, in ISO 8601 format.
    :ivar version: API version information from environment configuration.
    :ivar beta_version: Current API status and support information from environment.
    """

    success: bool
    message: Optional[Any] = None
    errors: Optional[str] = None
    timestamp: str = field(default_factory=lambda: datetime.utcnow().isoformat())
    version: str = field(default_factory=lambda: EnvResolver.get_config().api_version)
    beta_version: str = "BETA version: This is experimental. Data is simulated and features may change without notice. For support, contact our development team."

    def to_dict(self) -> Dict[str, Any]:
        """
        Convert the instance to a dictionary.

        This method uses the `asdict` function from `dataclasses` to transform the instance into a dictionary,
        making it easier to serialize or inspect the object's attributes.

        :return: A dictionary representation of the instance's attributes.
        """
        return asdict(self)
