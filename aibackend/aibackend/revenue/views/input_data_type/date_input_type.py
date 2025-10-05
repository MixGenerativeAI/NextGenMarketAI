"""This module defines the DateRangeInputType input."""
from datetime import date
from typing import Optional

from pydantic import BaseModel


class DateInputType(BaseModel):
    """Input data type for date range."""

    start_date: Optional[date] = None
    end_date: Optional[date] = None
