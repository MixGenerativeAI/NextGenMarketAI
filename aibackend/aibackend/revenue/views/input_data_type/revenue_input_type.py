"""This module defines the RevenueInputType data model for revenue report input."""
from datetime import date
from typing import Optional

from pydantic import BaseModel


class RevenueInputType(BaseModel):
    """Input data type for revenue report."""

    city: str
    start_date: Optional[date] = None
    end_date: Optional[date] = None
    category: Optional[str] = None
