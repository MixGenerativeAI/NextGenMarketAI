"""This class defines an enumeration for duration types."""
from enum import Enum


class DurationType(str, Enum):
    """Enum for duration types."""

    DAY = "Day"
    WEEK = "Week"
    MONTH = "Month"
    YEAR = "Year"
    QUARTER = "Quarter"
