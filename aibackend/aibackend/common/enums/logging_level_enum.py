"""This module defines an enumeration for logging levels."""

from enum import Enum


class LoggingLevelEnum(str, Enum):
    """
    Define an enumeration for logging levels.

    This class represents different logging levels often used in logging frameworks. It inherits from the
    `str` and `Enum` classes, allowing comparisons and usage in scenarios where strings are expected.
    The values of the enumeration correspond to commonly used logging levels.

    """

    DEBUG = "DEBUG"
    INFO = "INFO"
    WARNING = "WARNING"
    ERROR = "ERROR"
    CRITICAL = "CRITICAL"
