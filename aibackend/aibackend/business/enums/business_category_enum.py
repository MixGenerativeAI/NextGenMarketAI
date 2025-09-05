"""Module defining the BusinessCategoryEnum for categorizing businesses."""
from enum import Enum


class BusinessCategoryEnum(str, Enum):
    """Enum representing different business categories."""

    FOOD = "Food"
    TECHNOLOGY = "Technology"
    HEALTH = "Health"
    RETAIL = "Retail"
