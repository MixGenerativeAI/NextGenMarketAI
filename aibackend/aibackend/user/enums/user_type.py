"""This class defines an enumeration for user types."""
from enum import Enum


class UserType(str, Enum):
    """Enum for user types."""

    CONSUMER = "Consumer"
    BUSINESS = "Business"
