"""This class defines gender enumeration for users."""
from enum import Enum


class Gender(str, Enum):
    """This class define enum for user gender."""

    MALE = "Male"
    FEMALE = "Female"
    OTHER = "Other"
