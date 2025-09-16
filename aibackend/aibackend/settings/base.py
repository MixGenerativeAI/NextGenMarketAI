"""This module defines the base settings for the AI backend application."""
from typing import List

INSTALLED_APPS: List[str] = [
    "aibackend.common",
    "aibackend.administrator",
    "aibackend.user",
    "aibackend.business",
]
