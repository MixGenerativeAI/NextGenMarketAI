from pydantic import BaseModel


class BusinessDetailInputType(BaseModel):
    business_name: str
