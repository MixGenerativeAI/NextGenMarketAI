"""This class defines an enumeration for address types."""
from enum import Enum


class AddressType(str, Enum):
    """Enum for address types."""

    WORK = "Work"
    HOME = "Home"
