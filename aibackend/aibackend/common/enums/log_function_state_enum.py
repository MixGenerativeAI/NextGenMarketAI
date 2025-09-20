"""This module defines an enumeration for log function states."""

from enum import Enum


class LogFunctionStateEnum(str, Enum):
    """
    Define an enumeration for log function states.

    This class represents different states of function execution that can be logged.
    It inherits from the `str` and `Enum` classes, allowing comparisons and usage
    in scenarios where strings are expected. The values of the enumeration correspond
    to the different states a function can be in during its lifecycle.

    """

    ENTRY = "entry"
    EXIT = "exit"
    IN_PROCESSING = "in_processing"
    ERROR = "error"
