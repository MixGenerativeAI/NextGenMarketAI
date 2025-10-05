"""This module defines the DateRangeInputType input."""
from datetime import date
from typing import Optional

from pydantic import BaseModel


class DateRangeInputType(BaseModel):
    start_date: Optional[date] = None
    end_date: Optional[date] = None
