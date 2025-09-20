from dataclasses import dataclass
from typing import TYPE_CHECKING, Optional

if TYPE_CHECKING:
    from datetime import date


@dataclass
class RevenueInputType:
    city: str
    start_date: Optional["date"] = None
    end_date: Optional["date"] = None
