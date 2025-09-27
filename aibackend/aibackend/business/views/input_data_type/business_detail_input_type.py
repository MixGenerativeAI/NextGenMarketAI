"""Input data type for business detail."""
from pydantic import BaseModel


class BusinessDetailInputType(BaseModel):
    """Input data type for business detail."""

    business_name: str
