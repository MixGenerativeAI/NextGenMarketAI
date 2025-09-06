"""Module defining the BusinessSubcategoryEnum for categorizing business subcategories."""
from enum import Enum


class BusinessSubcategoryEnum(str, Enum):
    """Enum representing different business subcategories."""

    # Food
    RESTAURANT = "Restaurant"
    CAFE = "Cafe"
    BAKERY = "Bakery"

    # Retail
    GROCERY = "Grocery"
    CLOTHING = "Clothing"
    ELECTRONICS = "Electronics"

    # TECH
    SOFTWARE = "Software"
    HARDWARE = "Hardware"

    # Health
    HOSPITAL = "Hospital"
    CLINIC = "Clinic"
    PHARMACY = "Pharmacy"
