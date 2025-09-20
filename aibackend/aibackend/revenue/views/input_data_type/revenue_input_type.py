from dataclasses import dataclass
from datetime import date
from typing import Optional

from pydantic import BaseModel


class RevenueInputType(BaseModel):
    city: str
    start_date: Optional[date] = None
    end_date: Optional[date] = None
